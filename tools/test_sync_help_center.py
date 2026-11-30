"""Tests for sync_help_center.py, run with: python -m unittest discover -s tools"""
import io
import json
import os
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
        self.assertIn("5 articles, 10 files: 10 added, 0 changed, 0 removed", out)
        names = ["archive/26/android-26-1", "archive/legacy/xamarin-ios", "sdk-hub/sdk-hub-introduction",
                 "sdk-hub/sdk-specs/cpp", "sdk-hub/sdk-specs/ios-watchos-tvos-macos"]
        self.assertEqual(tree_of(self.root), sorted(n + e for n in names for e in (".html", ".md")))
        self.assertEqual(run(["--out", self.root, "--check"], fake)[0], 0)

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
