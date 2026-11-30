"""Tests for sync_help_center.py, run with: python -m unittest discover -s tools"""
import io
import json
import os
import re
import tempfile
import unittest
import urllib.error
from contextlib import redirect_stderr, redirect_stdout

import sync_help_center as sync

API = sync.API


def article(aid, title, section_id, body="<p>body</p>", **extra):
    """Return a help-center article as the API lists it."""
    data = {
        "id": aid,
        "title": title,
        "section_id": section_id,
        "html_url": f"https://support.countly.com/hc/en-us/articles/{aid}",
        "edited_at": "2026-11-30T08:57:18Z",
        "body": body,
        "draft": False,
        "user_segment_id": None,
    }
    data.update(extra)
    return data


class FakeHelpCenter:
    """Answers the sync's requests from a dict of section id -> articles, and records the URLs asked for."""

    def __init__(self, articles_by_section, missing_section=None):
        self.articles = articles_by_section
        self.missing = missing_section
        self.urls = []

    def __call__(self, url):
        self.urls.append(url)
        if url.startswith(f"{API}/sections.json"):
            ids = list(sync.HUB_SECTIONS) + list(sync.ARCHIVE_SECTIONS)
            return {"sections": [{"id": s, "name": f"Section {s}"} for s in ids if s != self.missing], "next_page": None}
        section_id = int(url.split("/sections/")[1].split("/")[0])
        return {"articles": self.articles.get(section_id, []), "next_page": None}


def default_help_center():
    """Return a fake help center with one article in each kind of place the mirror writes to."""
    return {
        360007310512: [article(1, "SDK Hub Introduction", 360007310512)],
        22001374296988: [article(2, "iOS, watchOS, tvOS & macOS", 22001374296988), article(3, "C++", 22001374296988)],
        24303417628828: [article(4, "Android (26.1)", 24303417628828), article(5, "Xamarin.iOS", 24303417628828)],
    }


def big_body(parts=3, words=2400):
    """Return an article body larger than the part limit, with one top-level heading per part."""
    return "".join(f"<h1>Part {n}</h1><p>{'word ' * words}</p>" for n in range(1, parts + 1))


def read(root, path):
    """Return the text of a file under root."""
    with open(os.path.join(root, *path.split("/")), encoding="utf-8", newline="") as fh:
        return fh.read()


def run(argv, fetch):
    """Run main quietly and return (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = sync.main(argv, fetch=fetch)
    return code, out.getvalue(), err.getvalue()


def tree_of(root):
    """Return the sorted relative paths of every file under root."""
    paths = []
    for directory, _, names in os.walk(root):
        paths += [os.path.relpath(os.path.join(directory, n), root).replace(os.sep, "/") for n in names]
    return sorted(paths)


class NamesTest(unittest.TestCase):
    def test_slug(self):
        self.assertEqual(sync.slug("iOS, watchOS, tvOS & macOS"), "ios-watchos-tvos-macos")
        self.assertEqual(sync.slug("C++ (26.1)"), "cpp-26-1")
        self.assertEqual(sync.slug("Web analytics (JavaScript) (25.4.X)"), "web-analytics-javascript-25-4-x")
        self.assertEqual(sync.slug("SDK Hub Introduction"), "sdk-hub-introduction")

    def test_major_of(self):
        self.assertEqual(sync.major_of("Android (26.1)"), "26")
        self.assertEqual(sync.major_of("Unity 23.12"), "23")
        self.assertEqual(sync.major_of("React Native (Bridge) (23.02.X)"), "23")
        self.assertEqual(sync.major_of("NodeJS (24.10.X)"), "24")
        self.assertIsNone(sync.major_of("Xamarin.iOS"))
        self.assertIsNone(sync.major_of("Cocos2d-x"))

    def test_plan_places_articles_and_resolves_collisions(self):
        hub = [(article(10, "Android", 1), "sdk-specs", "SDK Specs"), (article(11, "SDK Hub Introduction", 2), "", "SDK Hub")]
        archive = [
            (article(30, "Web analytics (JavaScript) (25.4.X)", 3), "Legacy SDK Docs"),
            (article(20, "Web analytics (JavaScript) (25.4.X)", 3), "SDK Archive"),
            (article(40, "Cocos2d-x", 3), "SDK Archive"),
        ]
        tree = sync.plan(hub, archive)
        self.assertEqual(sorted(tree), [
            "archive/25/web-analytics-javascript-25-4-x",
            "archive/25/web-analytics-javascript-25-4-x-30",
            "archive/legacy/cocos2d-x",
            "sdk-hub/sdk-hub-introduction",
            "sdk-hub/sdk-specs/android",
        ])
        self.assertEqual(tree["archive/25/web-analytics-javascript-25-4-x"][0]["id"], 20)

    def test_the_html_copy_keeps_the_body_exactly(self):
        body = '<p>Say "hi": a\r\nb</p>\n'
        self.assertEqual(sync.render_html(article(7, "T", 1, body=body)), body)

    def test_the_markdown_copy_names_the_article_then_converts_the_body(self):
        text = sync.render_markdown(article(7, 'The "quoted" title', 1, body="<h1>Setup</h1><p>Text</p>"), "SDK Specs")
        self.assertEqual(text, (
            '---\ntitle: "The \\"quoted\\" title"\nid: 7\nurl: https://support.countly.com/hc/en-us/articles/7\n'
            'section: "SDK Specs"\nedited_at: 2026-11-30T08:57:18Z\n---\n\n# The "quoted" title\n\n## Setup\n\nText\n'))


    def test_a_kept_path_survives_a_new_title_and_wins_over_a_newer_article(self):
        hub = [(article(30, "C++ SDK", 1), "sdk-specs", "SDK Specs"), (article(10, "C++", 1), "sdk-specs", "SDK Specs")]
        tree = sync.plan(hub, [], {"30": "sdk-hub/sdk-specs/cpp"})
        self.assertEqual(tree["sdk-hub/sdk-specs/cpp"][0]["id"], 30)
        self.assertEqual(tree["sdk-hub/sdk-specs/cpp-10"][0]["id"], 10)

    def test_a_kept_path_in_another_folder_is_not_used(self):
        tree = sync.plan([], [(article(4, "Android (26.1)", 3), "SDK Archive")], {"4": "sdk-hub/sdk-specs/android"})
        self.assertEqual(list(tree), ["archive/26/android-26-1"])


class PartsTest(unittest.TestCase):
    BODY = ("Intro with [a link](#b).\n\n## A\n\nText A.\n\n### A1\n\nx\n\n### A2\n\ny\n\n"
            "## B\n\nText B [to A](#a).\n\n```bash\n## not a heading\n```\n")

    def test_parts_list_their_sections_and_point_at_the_full_page(self):
        files = sync.part_files("sdk-hub/sdk-specs/web", article(7, "Web", 1), "SDK Specs", self.BODY, 999, limit=10)
        self.assertEqual(sorted(files), [
            "sdk-hub/sdk-specs/web/README.md", "sdk-hub/sdk-specs/web/a.md", "sdk-hub/sdk-specs/web/a/README.md",
            "sdk-hub/sdk-specs/web/a/a1.md", "sdk-hub/sdk-specs/web/a/a2.md", "sdk-hub/sdk-specs/web/b.md",
        ])
        front = ("---\ntitle: \"{title}\"\nid: 7\nurl: https://support.countly.com/hc/en-us/articles/7\n"
                 "section: \"SDK Specs\"\nedited_at: 2026-11-30T08:57:18Z\npage: {page}\n---\n\n")
        self.assertEqual(files["sdk-hub/sdk-specs/web/README.md"], front.format(title="Web", page="../web.md") + (
            "# Web\n\nIntro with [a link](../web.md#b).\n\nThe full page is [web.md](../web.md) (1 KB). Its 2 parts:\n\n"
            "1. [A](a.md) (1 KB, [in 2 parts](a/README.md)): A1, A2\n2. [B](b.md) (1 KB)\n"))
        self.assertEqual(files["sdk-hub/sdk-specs/web/b.md"], front.format(title="Web > B", page="../web.md") + (
            "## B\n\nText B [to A](../web.md#a).\n\n```bash\n## not a heading\n```\n"))
        self.assertEqual(files["sdk-hub/sdk-specs/web/a/README.md"], front.format(title="Web > A", page="../../web.md") + (
            "# A\n\nText A.\n\nThe full section is [a.md](../a.md) (1 KB). Its 2 parts:\n\n1. [A1](a1.md) (1 KB)\n2. [A2](a2.md) (1 KB)\n"))
        self.assertEqual(files["sdk-hub/sdk-specs/web/a/a1.md"], front.format(title="Web > A > A1", page="../../web.md") + "### A1\n\nx\n")

    def test_long_hint_lists_are_shortened(self):
        body = "## A\n\n" + "".join(f"### H{n}\n\nx\n\n" for n in range(1, 11)) + "## B\n\nb\n"
        files = sync.part_files("sdk-hub/sdk-specs/web", article(7, "Web", 1), "SDK Specs", body, 999, limit=10_000)
        self.assertEqual(files, {})
        files = sync.part_files("sdk-hub/sdk-specs/web", article(7, "Web", 1), "SDK Specs", body, 999, limit=10)
        self.assertIn("): H1, H2, H3, H4, H5, H6, H7, H8, and 2 more\n", files["sdk-hub/sdk-specs/web/README.md"])

    def test_a_page_whose_folder_would_be_a_section_folder_keeps_one_file(self):
        self.assertEqual(sync.part_files("sdk-hub/quick-access", article(8, "Quick Access", 1), "SDK Hub", self.BODY, 999, limit=10), {})


class SectionTest(unittest.TestCase):
    def test_drafts_and_restricted_articles_are_left_out(self):
        fake = FakeHelpCenter({22001374296988: [
            article(1, "Public", 22001374296988),
            article(2, "Draft", 22001374296988, draft=True),
            article(3, "Staff only", 22001374296988, user_segment_id=99),
        ]})
        self.assertEqual([a["title"] for a in sync.section_articles(22001374296988, fake)], ["Public"])

    def test_pages_follow_next_page(self):
        answers = {"u1": {"articles": [1], "next_page": "u2"}, "u2": {"articles": [2], "next_page": None}}
        self.assertEqual(sync.pages("u1", "articles", answers.__getitem__), [1, 2])


class FetchTest(unittest.TestCase):
    def test_retries_server_errors_then_succeeds(self):
        calls = []

        class Response(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

        def opener(request, timeout):
            calls.append(request.full_url)
            if len(calls) == 1:
                raise urllib.error.HTTPError(request.full_url, 503, "unavailable", {}, None)
            return Response(json.dumps({"ok": True}).encode())

        self.assertEqual(sync.fetch_json("https://example.test/a", opener=opener, sleep=lambda s: None), {"ok": True})
        self.assertEqual(len(calls), 2)

    def test_client_errors_stop_at_once(self):
        calls = []

        def opener(request, timeout):
            calls.append(1)
            raise urllib.error.HTTPError(request.full_url, 404, "not found", {}, None)

        with self.assertRaises(sync.SyncError):
            sync.fetch_json("https://example.test/a", opener=opener, sleep=lambda s: None)
        self.assertEqual(len(calls), 1)


class MainTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_writes_the_mirror_and_a_second_run_changes_nothing(self):
        fake = FakeHelpCenter(default_help_center())
        code, out, _ = run(["--out", self.root], fake)
        self.assertEqual(code, 0)
        self.assertIn("5 articles, 12 files: 12 added, 0 changed, 0 removed", out)
        names = ["archive/26/android-26-1", "archive/legacy/xamarin-ios", "sdk-hub/sdk-hub-introduction",
                 "sdk-hub/sdk-specs/cpp", "sdk-hub/sdk-specs/ios-watchos-tvos-macos"]
        self.assertEqual(tree_of(self.root), sorted([n + e for n in names for e in (".html", ".md")] + [
            "llms.txt", "tools/article-paths.json"]))
        self.assertEqual(json.loads(read(self.root, "tools/article-paths.json")), {
            "1": "sdk-hub/sdk-hub-introduction", "2": "sdk-hub/sdk-specs/ios-watchos-tvos-macos", "3": "sdk-hub/sdk-specs/cpp",
            "4": "archive/26/android-26-1", "5": "archive/legacy/xamarin-ios"})
        self.assertEqual(run(["--out", self.root, "--check"], fake)[0], 0)

    def test_a_large_page_gets_its_parts_and_loses_them_when_it_shrinks(self):
        center = default_help_center()
        center[22001374296988][0]["body"] = big_body()
        run(["--out", self.root], FakeHelpCenter(center))
        folder = "sdk-hub/sdk-specs/ios-watchos-tvos-macos/"
        self.assertEqual([p for p in tree_of(self.root) if p.startswith(folder)],
                         [folder + n for n in ("README.md", "part-1.md", "part-2.md", "part-3.md")])
        self.assertIn("Its 3 parts:\n\n1. [Part 1](part-1.md)", read(self.root, folder + "README.md"))
        self.assertEqual(run(["--out", self.root, "--check"], FakeHelpCenter(center))[0], 0)
        center[22001374296988][0]["body"] = "<p>short</p>"
        run(["--out", self.root], FakeHelpCenter(center))
        self.assertFalse([p for p in tree_of(self.root) if p.startswith(folder)])
        self.assertFalse(os.path.exists(os.path.join(self.root, *folder.split("/"))))

    def test_llms_txt_lists_every_page_in_reading_order(self):
        center = default_help_center()
        center[22001374296988][0]["body"] = big_body()
        run(["--out", self.root], FakeHelpCenter(center))
        text = read(self.root, "llms.txt")
        raw = sync.RAW_BASE
        self.assertTrue(text.startswith("# Countly SDK documentation\n\n> "))
        headings = [line for line in text.split("\n") if line.startswith("## ")]
        self.assertEqual(headings, ["## Section 360007310512", "## Section 22001374296988",
                                    "## SDK Archive: 26.x versions", "## SDK Archive: legacy SDKs"])
        self.assertIn(f"- [C++]({raw}sdk-hub/sdk-specs/cpp.md): 1 KB\n", text)
        self.assertRegex(text, (r"- \[iOS, watchOS, tvOS & macOS\]\(" + re.escape(raw) + r"sdk-hub/sdk-specs/ios-watchos-tvos-macos\.md\): "
                                r"\d+ KB, parts listed in \[README\.md\]\(" + re.escape(raw) + r"sdk-hub/sdk-specs/ios-watchos-tvos-macos/README\.md\)\n"))

    def test_a_renamed_article_keeps_its_path(self):
        run(["--out", self.root], FakeHelpCenter(default_help_center()))
        center = default_help_center()
        center[22001374296988][1]["title"] = "C++ SDK"
        code, out, _ = run(["--out", self.root], FakeHelpCenter(center))
        self.assertEqual(code, 0)
        self.assertNotIn("cpp-sdk", " ".join(tree_of(self.root)))
        self.assertIn('title: "C++ SDK"', read(self.root, "sdk-hub/sdk-specs/cpp.md"))

    def test_a_moved_article_takes_the_name_of_its_new_place(self):
        run(["--out", self.root], FakeHelpCenter(default_help_center()))
        center = default_help_center()
        center[24303417628828] = [article(5, "Xamarin.iOS", 24303417628828)]
        center[22001374296988].append(article(4, "Android", 22001374296988))
        run(["--out", self.root], FakeHelpCenter(center))
        self.assertIn("sdk-hub/sdk-specs/android.md", tree_of(self.root))
        self.assertNotIn("archive/26/android-26-1.md", tree_of(self.root))
        self.assertEqual(json.loads(read(self.root, "tools/article-paths.json"))["4"], "sdk-hub/sdk-specs/android")

    def test_a_broken_paths_file_writes_nothing(self):
        os.makedirs(os.path.join(self.root, "tools"))
        for text, message in (("{", "tools/article-paths.json cannot be read"), ('{"3": 7}', "must map article IDs to paths")):
            with open(os.path.join(self.root, "tools", "article-paths.json"), "w", encoding="utf-8") as fh:
                fh.write(text)
            code, _, err = run(["--out", self.root], FakeHelpCenter(default_help_center()))
            self.assertEqual(code, 2)
            self.assertIn(message, err)
            self.assertEqual(tree_of(self.root), ["tools/article-paths.json"])

    def test_the_size_check_counts_articles_not_parts(self):
        center = default_help_center()
        center[22001374296988][0]["body"] = big_body()
        run(["--out", self.root], FakeHelpCenter(center))
        del center[24303417628828]
        code, out, err = run(["--out", self.root], FakeHelpCenter(center))
        self.assertEqual((code, err), (0, ""))
        self.assertIn("3 articles", out)

    def test_a_change_inside_a_part_is_summarized_once(self):
        center = default_help_center()
        center[22001374296988][0]["body"] = big_body()
        run(["--out", self.root], FakeHelpCenter(center))
        center[22001374296988][0]["body"] = big_body().replace("<h1>Part 2</h1><p>word", "<h1>Part 2</h1><p>changed")
        summary_path = os.path.join(self.root, "summary.md")
        code, out, _ = run(["--out", self.root, "--check", "--summary", summary_path], FakeHelpCenter(center))
        self.assertEqual(code, 1)
        self.assertIn("differs: sdk-hub/sdk-specs/ios-watchos-tvos-macos/part-2.md", out)
        self.assertNotIn("part-1.md", out)
        with open(summary_path, encoding="utf-8") as fh:
            self.assertEqual(fh.read(), ("- Changed: [iOS, watchOS, tvOS & macOS](https://support.countly.com/hc/en-us/articles/2)"
                                         " (`sdk-hub/sdk-specs/ios-watchos-tvos-macos.md`)\n"))

    def test_changes_and_removals_are_applied_and_summarized(self):
        run(["--out", self.root], FakeHelpCenter(default_help_center()))
        changed = default_help_center()
        changed[22001374296988][0]["body"] = "<p>new</p>"
        changed[24303417628828] = [article(4, "Android (26.1)", 24303417628828)]
        summary_path = os.path.join(self.root, "summary.md")
        code, out, _ = run(["--out", self.root, "--check", "--summary", summary_path], FakeHelpCenter(changed))
        self.assertEqual(code, 1)
        self.assertIn("differs: sdk-hub/sdk-specs/ios-watchos-tvos-macos.html", out)
        self.assertIn("differs: sdk-hub/sdk-specs/ios-watchos-tvos-macos.md", out)
        with open(summary_path, encoding="utf-8") as fh:
            self.assertEqual(fh.read(), (
                "- Changed: [iOS, watchOS, tvOS & macOS](https://support.countly.com/hc/en-us/articles/2)"
                " (`sdk-hub/sdk-specs/ios-watchos-tvos-macos.md`)\n- Removed: `archive/legacy/xamarin-ios.md`\n"))
        self.assertEqual(run(["--out", self.root], FakeHelpCenter(changed))[0], 0)
        self.assertFalse([p for p in tree_of(self.root) if "xamarin" in p])
        self.assertFalse(os.path.exists(os.path.join(self.root, "archive", "legacy")))
        base = os.path.join(self.root, "sdk-hub", "sdk-specs", "ios-watchos-tvos-macos")
        with open(base + ".html", encoding="utf-8", newline="") as fh:
            self.assertEqual(fh.read(), "<p>new</p>")
        with open(base + ".md", encoding="utf-8", newline="") as fh:
            self.assertTrue(fh.read().endswith("\n# iOS, watchOS, tvOS & macOS\n\nnew\n"))

    def test_a_failed_request_writes_nothing(self):
        run(["--out", self.root], FakeHelpCenter(default_help_center()))
        before = tree_of(self.root)

        def failing(url):
            raise sync.SyncError("HTTP 503")

        code, _, err = run(["--out", self.root], failing)
        self.assertEqual(code, 2)
        self.assertIn("nothing written", err)
        self.assertEqual(tree_of(self.root), before)

    def test_a_missing_section_writes_nothing(self):
        code, _, err = run(["--out", self.root], FakeHelpCenter(default_help_center(), missing_section=22001374296988))
        self.assertEqual(code, 2)
        self.assertIn("no public section", err)
        self.assertEqual(tree_of(self.root), [])

    def test_a_much_shorter_list_writes_nothing(self):
        run(["--out", self.root], FakeHelpCenter(default_help_center()))
        before = tree_of(self.root)
        code, _, err = run(["--out", self.root], FakeHelpCenter({360007310512: [article(1, "SDK Hub Introduction", 360007310512)]}))
        self.assertEqual(code, 2)
        self.assertIn("the help center lists 1 articles, the mirror holds 5", err)
        self.assertEqual(tree_of(self.root), before)


if __name__ == "__main__":
    unittest.main()
