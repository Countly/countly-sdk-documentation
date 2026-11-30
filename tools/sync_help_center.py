"""Mirror the public help-center SDK Hub and SDK Archive articles into this repository.

Each article gets two files: <name>.md, Markdown for people and AI agents, and <name>.html, the article body
exactly as the help center stores it. A Markdown page larger than 30 KB also gets a folder <name>/ with one file
per section and a README.md that lists them. llms.txt lists every page for AI agents, and
tools/article-paths.json keeps the path of each article when its title changes.

Usage:
    python tools/sync_help_center.py                     write the mirror into the repository
    python tools/sync_help_center.py --check             exit 1 when a file differs from the help center
    python tools/sync_help_center.py --out DIR           write the mirror into another directory
    python tools/sync_help_center.py --summary FILE      also write a Markdown list of the changed articles

The help-center API is called without credentials, so only articles that everyone can read are mirrored.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

from html_to_markdown import convert
from split_markdown import HINT_COUNT, PART_LIMIT, divide, point_links_at, size

API = "https://support.countly.com/api/v2/help_center/en-us"
USER_AGENT = "countly-sdk-documentation-sync (+https://github.com/Countly/countly-sdk-documentation)"
RAW_BASE = "https://raw.githubusercontent.com/Countly/countly-sdk-documentation/master/"
HUB_URL = "https://support.countly.com/hc/en-us/sections/360007310512-SDK-Hub"
HUB_ROOT = "sdk-hub"
ARCHIVE_ROOT = "archive"
HUB_SECTIONS = {
    360007310512: "",
    22001183192476: "quick-access",
    19037187745436: "integrating-features",
    22001374296988: "sdk-specs",
    22001380512924: "advanced",
}
ARCHIVE_SECTIONS = (24303417628828, 24304601453340)
HUB_DIRS = ["/".join(p for p in (HUB_ROOT, folder) if p) for folder in HUB_SECTIONS.values()]
EXTENSIONS = (".md", ".html")
INDEX_NAME = "README.md"
LLMS_FILE = "llms.txt"
PATHS_FILE = "tools/article-paths.json"
RETRIES = 3
TIMEOUT_SECONDS = 30


class SyncError(Exception):
    """A request failed or the help center answered with something the mirror must not be built from."""


def fetch_json(url, opener=urllib.request.urlopen, sleep=time.sleep):
    """Return the decoded JSON at url, retrying network errors, HTTP 429 and HTTP 5xx answers up to RETRIES times."""
    last = None
    for attempt in range(RETRIES):
        if attempt:
            sleep(2 ** attempt)
        try:
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with opener(request, timeout=TIMEOUT_SECONDS) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            if error.code != 429 and error.code < 500:
                raise SyncError(f"{url} answered HTTP {error.code}") from error
            last = error
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            last = error
    raise SyncError(f"{url} failed {RETRIES} times: {last}")


def pages(url, key, fetch):
    """Return the items under key from every page of a help-center list, following next_page."""
    items = []
    while url:
        page = fetch(url)
        items.extend(page.get(key, []))
        url = page.get("next_page")
    return items


def section_articles(section_id, fetch):
    """Return the articles of a section that everyone can read."""
    articles = pages(f"{API}/sections/{section_id}/articles.json?per_page=100", "articles", fetch)
    return [a for a in articles if not a.get("draft") and a.get("user_segment_id") is None]


def slug(text):
    """Return a lowercase file name part: C++ becomes cpp, every other run of non-alphanumerics becomes one dash."""
    text = text.lower().replace("++", "pp")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def major_of(title):
    """Return the major version (two digits) in an archived article's title, or None when the title has no version."""
    match = re.search(r"(?<![\d.])(\d{2})\.\d", title)
    return match.group(1) if match else None


def plan(hub, archive, paths=None):
    """Map each article's path without extension to (article, section name): hub articles by section, archive
    articles by major version.

    hub holds (article, section folder, section name) and archive holds (article, section name). paths maps an
    article ID to its path from an earlier sync: an article that is still in the same folder keeps that path, even
    when its title changed. When two articles would share a path, a kept path wins, then the lower ID, and the
    other article gets its ID appended.
    """
    paths = paths or {}
    wanted = [("/".join(p for p in (HUB_ROOT, folder) if p), article, section) for article, folder, section in hub]
    wanted += [(f"{ARCHIVE_ROOT}/{major_of(a['title']) or 'legacy'}", a, section) for a, section in archive]
    placed = []
    for directory, article, section in wanted:
        kept = paths.get(str(article["id"]))
        if kept and kept.rsplit("/", 1)[0] == directory:
            placed.append((False, kept, article, section))
        else:
            placed.append((True, f"{directory}/{slug(article['title'])}", article, section))
    placed.sort(key=lambda p: (p[0], p[1], p[2]["id"]))
    tree = {}
    for _, base, article, section in placed:
        if base in tree:
            base = f"{base}-{article['id']}"
        tree[base] = (article, section)
    return tree


def front_matter(title, article, section, page=None):
    """Return the front matter that names an article: title, ID, help-center URL, section and last edit time, and
    for a part of a page, the path of the article's full page."""
    lines = [
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        f"id: {article['id']}",
        f"url: {article['html_url']}",
        f"section: {json.dumps(section, ensure_ascii=False)}",
        f"edited_at: {article['edited_at']}",
    ]
    if page:
        lines.append(f"page: {page}")
    return "\n".join(lines + ["---", ""]) + "\n"


def markdown_body(article):
    """Return an article's body as Markdown."""
    return convert(article.get("body") or "", article["title"])


def render_markdown(article, section, body=None):
    """Return the Markdown file: front matter that names the article, its title, then its body as Markdown."""
    title = article["title"]
    return front_matter(title, article, section) + f"# {title}\n\n" + (markdown_body(article) if body is None else body)


def render_html(article):
    """Return the HTML file: the article body exactly as the help center stores it."""
    return article.get("body") or ""


def kilobytes(byte_count):
    """Return a size in whole kilobytes, at least 1."""
    return max(1, int(byte_count / 1024 + 0.5))


def add_division(files, folder, trail, article, section, division, depth, page_name, divided, divided_size):
    """Add the part files of one division and its README.md, which lists them, to files.

    folder holds the parts, trail names the titles from the article down to the divided page, depth counts the
    folders between a part and the article's full page page_name, and divided is the divided page's file name
    next to folder, divided_size bytes large. A part that is divided again gets the same in its own folder.
    """
    intro, parts = division
    page = "../" * depth + page_name
    entries = []
    for number, part in enumerate(parts, start=1):
        text = front_matter(" > ".join(trail + [part.title]), article, section, page)
        text += point_links_at(part.text, page).rstrip() + "\n"
        files[f"{folder}/{part.name}.md"] = text
        entry = f"{number}. [{part.heading}]({part.name}.md) ({kilobytes(size(text))} KB"
        if part.division:
            add_division(files, f"{folder}/{part.name}", trail + [part.title], article, section, part.division,
                         depth + 1, page_name, f"{part.name}.md", size(text))
            entry += f", [in {len(part.division[1])} parts]({part.name}/{INDEX_NAME})"
        entry += ")"
        if part.hints:
            more = len(part.hints) - HINT_COUNT
            entry += ": " + ", ".join(part.hints[:HINT_COUNT]) + (f", and {more} more" if more > 0 else "")
        entries.append(entry)
    kind = "page" if depth == 1 else "section"
    text = front_matter(" > ".join(trail), article, section, page) + f"# {trail[-1]}\n\n"
    if intro.strip():
        text += point_links_at(intro, page).strip() + "\n\n"
    text += f"The full {kind} is [{divided}](../{divided}) ({kilobytes(divided_size)} KB). Its {len(parts)} parts:\n\n"
    files[f"{folder}/{INDEX_NAME}"] = text + "\n".join(entries) + "\n"


def part_files(base, article, section, body, page_size, limit=PART_LIMIT):
    """Return {path: text} of the parts of an article's Markdown page larger than limit: base/README.md lists the
    parts and base/<part>.md holds one section each. Returns {} for a smaller page, and for a page in the SDK Hub
    root whose folder would be a section folder."""
    division = divide(body, slug, limit)
    if division is None or base in HUB_DIRS:
        return {}
    files = {}
    name = base.rsplit("/", 1)[1] + ".md"
    add_division(files, base, [article["title"]], article, section, division, 1, name, name, page_size)
    return files


def directory_order(directories):
    """Return the folders of the mirror in reading order: the SDK Hub sections, then the archive from the newest
    major version to the oldest, then the legacy SDKs."""
    archive = [d for d in directories if d.startswith(ARCHIVE_ROOT + "/")]
    legacy = [d for d in archive if not d.rsplit("/", 1)[1].isdigit()]
    majors = sorted((d for d in archive if d not in legacy), key=lambda d: int(d.rsplit("/", 1)[1]), reverse=True)
    return [d for d in HUB_DIRS if d in directories] + majors + sorted(legacy)


def render_llms(tree, files):
    """Return llms.txt: the Markdown page of every article with its size, grouped like the help center, and the
    README.md of each page that has parts."""
    groups = {}
    for base, (article, section) in tree.items():
        groups.setdefault(base.rsplit("/", 1)[0], []).append((article["title"], base, section))
    lines = [
        "# Countly SDK documentation",
        "",
        "> The SDK documentation of the Countly help center (SDK Hub and SDK Archive) as Markdown, copied every day.",
        "",
        f"Read the Markdown (`.md`) files. A page larger than {PART_LIMIT // 1024} KB also has a folder of the same "
        f"name with one file per section and a `{INDEX_NAME}` that lists them. The help center is the source: {HUB_URL}",
    ]
    for directory in directory_order(groups):
        entries = sorted(groups[directory], key=lambda e: (e[0].lower(), e[1]))
        heading = entries[0][2]
        if directory.startswith(ARCHIVE_ROOT + "/"):
            name = directory.rsplit("/", 1)[1]
            heading = f"SDK Archive: {name}.x versions" if name.isdigit() else f"SDK Archive: {name} SDKs"
        lines += ["", f"## {heading}", ""]
        for title, base, _ in entries:
            line = f"- [{title}]({RAW_BASE}{base}.md): {kilobytes(size(files[base + '.md']))} KB"
            if f"{base}/{INDEX_NAME}" in files:
                line += f", parts listed in [{INDEX_NAME}]({RAW_BASE}{base}/{INDEX_NAME})"
            lines.append(line)
    return "\n".join(lines) + "\n"


def render_paths(tree):
    """Return tools/article-paths.json: the ID and the path without extension of each article, in ID order."""
    pairs = sorted((article["id"], base) for base, (article, _) in tree.items())
    return json.dumps({str(article_id): base for article_id, base in pairs}, indent=2) + "\n"


def expected_files(tree):
    """Return {path: text} of every file the mirror holds: both files of each article, the parts of large pages,
    llms.txt and tools/article-paths.json."""
    files = {}
    for base, (article, section) in tree.items():
        body = markdown_body(article)
        page = render_markdown(article, section, body)
        files[f"{base}.md"] = page
        files[f"{base}.html"] = render_html(article)
        files.update(part_files(base, article, section, body, size(page)))
    files[LLMS_FILE] = render_llms(tree, files)
    files[PATHS_FILE] = render_paths(tree)
    return files


def load_paths(root):
    """Return {article ID: path} from tools/article-paths.json under root, or {} when the file does not exist."""
    path = os.path.join(root, *PATHS_FILE.split("/"))
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as fh:
            paths = json.load(fh)
    except (OSError, json.JSONDecodeError) as error:
        raise SyncError(f"{PATHS_FILE} cannot be read: {error}") from error
    if not isinstance(paths, dict) or not all(isinstance(p, str) for p in paths.values()):
        raise SyncError(f"{PATHS_FILE} must map article IDs to paths")
    return paths


def collect(fetch, paths=None):
    """Fetch every mirrored section and return the planned tree, {path without extension: (article, section name)}."""
    names = {s["id"]: s["name"] for s in pages(f"{API}/sections.json?per_page=100", "sections", fetch)}
    missing = [s for s in list(HUB_SECTIONS) + list(ARCHIVE_SECTIONS) if s not in names]
    if missing:
        raise SyncError(f"the help center has no public section {missing}")
    hub = [(a, folder, names[sid]) for sid, folder in HUB_SECTIONS.items() for a in section_articles(sid, fetch)]
    archive = [(a, names[sid]) for sid in ARCHIVE_SECTIONS for a in section_articles(sid, fetch)]
    return plan(hub, archive, paths)


def current_files(root):
    """Return {relative path: text} of the mirrored files under root, llms.txt and tools/article-paths.json included."""
    files = {}
    for top in (HUB_ROOT, ARCHIVE_ROOT):
        for directory, _, names in os.walk(os.path.join(root, top)):
            for name in names:
                if name.endswith(EXTENSIONS):
                    path = os.path.join(directory, name)
                    with open(path, encoding="utf-8", newline="") as fh:
                        files[os.path.relpath(path, root).replace(os.sep, "/")] = fh.read()
    for path in (LLMS_FILE, PATHS_FILE):
        full = os.path.join(root, *path.split("/"))
        if os.path.exists(full):
            with open(full, encoding="utf-8", newline="") as fh:
                files[path] = fh.read()
    return files


def base_of(path):
    """Return a mirrored file's path without its extension."""
    return path.rsplit(".", 1)[0]


def owner(path, tree):
    """Return the path of the article a mirrored file belongs to, its own files or a part in its folder, or None
    for llms.txt, tools/article-paths.json and the files of an article that is gone."""
    base = base_of(path)
    while base:
        if base in tree:
            return base
        base = base.rsplit("/", 1)[0] if "/" in base else ""
    return None


def diff(expected, files):
    """Return the (added, changed, removed) paths between the expected files and the files on disk."""
    added = sorted(p for p in expected if p not in files)
    changed = sorted(p for p in expected if p in files and files[p] != expected[p])
    removed = sorted(p for p in files if p not in expected)
    return added, changed, removed


def write(root, expected, added, changed, removed):
    """Write the added and changed files, delete the removed ones, then delete the folders left empty."""
    for path in added + changed:
        target = os.path.join(root, *path.split("/"))
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as fh:
            fh.write(expected[path])
    for path in removed:
        os.remove(os.path.join(root, *path.split("/")))
    for top in (HUB_ROOT, ARCHIVE_ROOT):
        folders = [d for d, _, _ in os.walk(os.path.join(root, top))]
        for folder in sorted(folders, key=len, reverse=True):
            if not os.listdir(folder):
                os.rmdir(folder)


def summary(tree, added, changed, removed):
    """Return a Markdown list of the added, changed and removed articles, with links to the help center. An article
    is added when its HTML copy is new, and changed when any of its files or parts changed."""
    new = sorted({base_of(p) for p in added if p.endswith(".html")})
    edited = sorted({owner(p, tree) for p in added + changed + removed} - {None} - set(new))
    gone = sorted({base_of(p) for p in removed if p.endswith(".html")} - set(tree))
    lines = []
    for label, bases in (("Added", new), ("Changed", edited)):
        for base in bases:
            article = tree[base][0]
            lines.append(f"- {label}: [{article['title']}]({article['html_url']}) (`{base}.md`)")
    lines += [f"- Removed: `{base}.md`" for base in gone]
    return "\n".join(lines) + ("\n" if lines else "")


def main(argv=None, fetch=fetch_json):
    """Run the sync and return the exit code: 0 done or no difference, 1 differences in --check, 2 stopped."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only compare, exit 1 on a difference")
    parser.add_argument("--out", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    parser.add_argument("--summary", help="write a Markdown list of the changed articles to this file")
    args = parser.parse_args(argv)
    try:
        tree = collect(fetch, load_paths(args.out))
    except SyncError as error:
        print(f"sync stopped, nothing written: {error}", file=sys.stderr)
        return 2
    files = current_files(args.out)
    mirrored = len([p for p in files if p.endswith(".html")])
    if len(tree) < mirrored // 2:
        print(f"sync stopped, nothing written: the help center lists {len(tree)} articles, the mirror holds {mirrored}", file=sys.stderr)
        return 2
    expected = expected_files(tree)
    added, changed, removed = diff(expected, files)
    print(f"{len(tree)} articles, {len(expected)} files: {len(added)} added, {len(changed)} changed, {len(removed)} removed")
    if args.summary:
        with open(args.summary, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(summary(tree, added, changed, removed))
    if args.check:
        for path in added + changed + removed:
            print(f"differs: {path}")
        return 1 if added or changed or removed else 0
    write(args.out, expected, added, changed, removed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
