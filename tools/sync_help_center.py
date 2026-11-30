"""Mirror the public help-center SDK Hub and SDK Archive articles into this repository.

Usage:
    python tools/sync_help_center.py                     write the mirror into the repository
    python tools/sync_help_center.py --check             exit 1 when a file differs from the help center
    python tools/sync_help_center.py --out DIR           write the mirror into another directory
    python tools/sync_help_center.py --summary FILE      also write a Markdown list of the changes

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

API = "https://support.countly.com/api/v2/help_center/en-us"
USER_AGENT = "countly-sdk-documentation-sync (+https://github.com/Countly/countly-sdk-documentation)"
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


def plan(hub, archive):
    """Map each output path to (article, section name): hub articles by section, archive articles by major version.

    hub holds (article, section folder, section name) and archive holds (article, section name). When two
    articles would share a path, the one with the lower ID keeps it and the other gets its ID appended.
    """
    wanted = []
    for article, folder, section in hub:
        directory = "/".join(p for p in (HUB_ROOT, folder) if p)
        wanted.append((f"{directory}/{slug(article['title'])}", article, section))
    for article, section in archive:
        major = major_of(article["title"]) or "legacy"
        wanted.append((f"{ARCHIVE_ROOT}/{major}/{slug(article['title'])}", article, section))
    wanted.sort(key=lambda w: (w[0], w[1]["id"]))
    tree = {}
    for base, article, section in wanted:
        path = f"{base}.md"
        if path in tree:
            path = f"{base}-{article['id']}.md"
        tree[path] = (article, section)
    return tree


def render(article, section):
    """Return the file text: front matter that names the article, then its body exactly as the help center stores it."""
    front = [
        "---",
        f"title: {json.dumps(article['title'], ensure_ascii=False)}",
        f"id: {article['id']}",
        f"url: {article['html_url']}",
        f"section: {json.dumps(section, ensure_ascii=False)}",
        f"edited_at: {article['edited_at']}",
        "---",
        "",
    ]
    return "\n".join(front) + "\n" + (article.get("body") or "")


def collect(fetch):
    """Fetch every mirrored section and return the planned tree, {path: (article, section name)}."""
    names = {s["id"]: s["name"] for s in pages(f"{API}/sections.json?per_page=100", "sections", fetch)}
    missing = [s for s in list(HUB_SECTIONS) + list(ARCHIVE_SECTIONS) if s not in names]
    if missing:
        raise SyncError(f"the help center has no public section {missing}")
    hub = [(a, folder, names[sid]) for sid, folder in HUB_SECTIONS.items() for a in section_articles(sid, fetch)]
    archive = [(a, names[sid]) for sid in ARCHIVE_SECTIONS for a in section_articles(sid, fetch)]
    return plan(hub, archive)


def current_files(root):
    """Return {relative path: text} of the mirrored files under root."""
    files = {}
    for top in (HUB_ROOT, ARCHIVE_ROOT):
        for directory, _, names in os.walk(os.path.join(root, top)):
            for name in names:
                if name.endswith(".md"):
                    path = os.path.join(directory, name)
                    with open(path, encoding="utf-8", newline="") as fh:
                        files[os.path.relpath(path, root).replace(os.sep, "/")] = fh.read()
    return files


def diff(tree, files):
    """Return the (added, changed, removed) paths between the planned tree and the files on disk."""
    added = sorted(p for p in tree if p not in files)
    changed = sorted(p for p in tree if p in files and files[p] != render(*tree[p]))
    removed = sorted(p for p in files if p not in tree)
    return added, changed, removed


def write(root, tree, added, changed, removed):
    """Write the added and changed files, delete the removed ones, then delete the folders left empty."""
    for path in added + changed:
        target = os.path.join(root, *path.split("/"))
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as fh:
            fh.write(render(*tree[path]))
    for path in removed:
        os.remove(os.path.join(root, *path.split("/")))
    for top in (HUB_ROOT, ARCHIVE_ROOT):
        folders = [d for d, _, _ in os.walk(os.path.join(root, top))]
        for folder in sorted(folders, key=len, reverse=True):
            if not os.listdir(folder):
                os.rmdir(folder)


def summary(tree, added, changed, removed):
    """Return a Markdown list of the changes, with links to the help-center articles."""
    lines = []
    for label, paths in (("Added", added), ("Changed", changed)):
        for path in paths:
            article = tree[path][0]
            lines.append(f"- {label}: [{article['title']}]({article['html_url']}) (`{path}`)")
    lines += [f"- Removed: `{path}`" for path in removed]
    return "\n".join(lines) + ("\n" if lines else "")


def main(argv=None, fetch=fetch_json):
    """Run the sync and return the exit code: 0 done or no difference, 1 differences in --check, 2 stopped."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only compare, exit 1 on a difference")
    parser.add_argument("--out", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    parser.add_argument("--summary", help="write a Markdown list of the changes to this file")
    args = parser.parse_args(argv)
    try:
        tree = collect(fetch)
    except SyncError as error:
        print(f"sync stopped, nothing written: {error}", file=sys.stderr)
        return 2
    files = current_files(args.out)
    if len(tree) < len(files) // 2:
        print(f"sync stopped, nothing written: the help center lists {len(tree)} articles, the mirror holds {len(files)}", file=sys.stderr)
        return 2
    added, changed, removed = diff(tree, files)
    print(f"{len(tree)} articles: {len(added)} added, {len(changed)} changed, {len(removed)} removed")
    if args.summary:
        with open(args.summary, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(summary(tree, added, changed, removed))
    if args.check:
        for path in added + changed + removed:
            print(f"differs: {path}")
        return 1 if added or changed or removed else 0
    write(args.out, tree, added, changed, removed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
