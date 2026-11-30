"""Tests for split_markdown.py, run with: python -m unittest discover -s tools"""
import unittest

import split_markdown as split
from sync_help_center import slug

BODY = (
    "Intro.\n\n"
    "## Setup\n\nText.\n\n```bash\n## not a heading\n```\n\n"
    "### Gradle\n\ng\n\n### Maven\n\nm\n\n"
    "## Events\n\n````md\n```\n### still code\n```\n````\n\ne\n"
)


class HeadingsTest(unittest.TestCase):
    def test_headings_in_code_blocks_are_not_headings(self):
        found = [(level, text) for _, level, text in split.headings(BODY.split("\n"))]
        self.assertEqual(found, [(2, "Setup"), (3, "Gradle"), (3, "Maven"), (2, "Events")])

    def test_cut_uses_the_highest_level_that_occurs_twice_and_keeps_every_line(self):
        intro, sections = split.cut(BODY)
        self.assertEqual(intro, "Intro.\n")
        self.assertEqual([h for h, _ in sections], ["Setup", "Events"])
        self.assertTrue(sections[0][1].startswith("## Setup\n") and "### Maven" in sections[0][1])
        self.assertEqual("\n".join([intro] + [text for _, text in sections]), BODY)

    def test_cut_falls_back_to_a_lower_level_when_the_top_one_occurs_once(self):
        intro, sections = split.cut("## Only\n\nx\n\n### A\n\na\n\n### B\n\nb\n")
        self.assertEqual(intro, "## Only\n\nx\n")
        self.assertEqual([h for h, _ in sections], ["A", "B"])

    def test_cut_returns_the_text_when_no_level_occurs_twice(self):
        self.assertEqual(split.cut("Text.\n\n## One\n\nx\n"), ("Text.\n\n## One\n\nx\n", []))

    def test_hints_are_the_headings_one_level_below(self):
        self.assertEqual(split.hints("## Setup\n\n### Gradle\n\n#### Kotlin DSL\n\n### [Maven](https://e.test)\n"), ["Gradle", "Maven"])
        self.assertEqual(split.hints("## Setup\n\ntext\n"), [])


class NamesTest(unittest.TestCase):
    def test_part_names_are_unique_short_and_safe(self):
        used = set()
        names = [split.part_name(h, used, slug, n) for n, h in enumerate([
            "Push Notifications", "Push Notifications", "README", "[Remote Config](https://e.test/rc)", "!!!",
            "A very long heading that goes on and on about the many settings the SDK offers to its users",
        ], start=1)]
        self.assertEqual(names, [
            "push-notifications", "push-notifications-2", "readme-section", "remote-config", "part-5",
            "a-very-long-heading-that-goes-on-and-on-about-the-many",
        ])
        self.assertTrue(all(len(n) <= split.NAME_LENGTH for n in names))

    def test_plain_drops_link_markup_and_escapes_brackets(self):
        self.assertEqual(split.plain("[Setup](https://e.test) of [CLY]_view"), "Setup of \\[CLY\\]_view")

    def test_a_part_title_keeps_brackets_and_its_link_text_escapes_them(self):
        _, parts = split.divide("## [CLY]_view events\n\nx\n\n## Other\n\ny\n", slug, limit=10)
        self.assertEqual((parts[0].title, parts[0].heading, parts[0].name), ("[CLY]_view events", "\\[CLY\\]_view events", "cly-view-events"))


class DivideTest(unittest.TestCase):
    def test_a_page_within_the_limit_is_not_divided(self):
        self.assertIsNone(split.divide(BODY, slug, limit=len(BODY.encode("utf-8"))))

    def test_a_page_without_repeated_headings_is_not_divided(self):
        self.assertIsNone(split.divide("x\n\n## One\n\n" + "y" * 50, slug, limit=10))

    def test_a_large_section_is_divided_again_without_its_heading(self):
        intro, parts = split.divide(BODY, slug, limit=20)
        self.assertEqual(intro, "Intro.\n")
        self.assertEqual([(p.heading, p.name, p.hints) for p in parts], [("Setup", "setup", ["Gradle", "Maven"]), ("Events", "events", [])])
        sub_intro, sub_parts = parts[0].division
        self.assertEqual(sub_intro, "\nText.\n\n```bash\n## not a heading\n```\n")
        self.assertEqual([p.name for p in sub_parts], ["gradle", "maven"])
        self.assertIsNone(parts[1].division)

    def test_links_to_headings_point_at_the_full_page_outside_code(self):
        text = "See [setup](#setup) and [docs](https://e.test/#a).\n\n```md\n[keep](#setup)\n```\n"
        self.assertEqual(split.point_links_at(text, "../android.md"), (
            "See [setup](../android.md#setup) and [docs](https://e.test/#a).\n\n```md\n[keep](#setup)\n```\n"))


if __name__ == "__main__":
    unittest.main()
