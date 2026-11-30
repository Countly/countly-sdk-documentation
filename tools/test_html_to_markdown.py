"""Tests for html_to_markdown.py, run with: python -m unittest discover -s tools"""
import unittest

from html_to_markdown import convert


class ConvertTest(unittest.TestCase):
    def test_headings_move_one_level_down_and_inline_formatting_is_kept(self):
        html = ('<h1 id="h_1">Setup</h1><p>Use <strong>bold</strong>, <em>it</em>, <code>x()</code> and '
                '<a href="https://e.test/a">a link</a>.</p>')
        self.assertEqual(convert(html), "## Setup\n\nUse **bold**, *it*, `x()` and [a link](https://e.test/a).\n")

    def test_links_to_headings_use_the_github_anchors(self):
        html = ('<h2 id="h_a">Push Notifications</h2><p><a href="#h_a">see</a> <a href="#h_b">again</a> '
                '<a href="#h_gone">old</a></p><h2 id="h_b">Push Notifications</h2>')
        self.assertEqual(convert(html, "Android"), (
            "### Push Notifications\n\n[see](#push-notifications) [again](#push-notifications-1) [old](#h_gone)"
            "\n\n### Push Notifications\n"))

    def test_code_blocks_keep_their_text_and_language(self):
        html = '<pre class="wysiwyg-code-block"><code class="language-java java">a = "``` b";\nb();</code></pre>'
        self.assertEqual(convert(html), '````java\na = "``` b";\nb();\n````\n')

    def test_lists_nest_and_number(self):
        html = ('<ul><li>one<ul><li>two</li></ul></li><li><p>three</p><pre><code>x</code></pre></li></ul>'
                '<ol><li>a</li><li>b</li></ol>')
        self.assertEqual(convert(html), "- one\n\n  - two\n- three\n\n  ```\n  x\n  ```\n\n1. a\n2. b\n")

    def test_tables_use_the_first_row_as_header(self):
        html = ('<figure class="wysiwyg-table"><table><thead><tr><th>Key</th><th>Value</th></tr></thead><tbody>'
                '<tr><td>a|b</td><td><p>x</p><p>y</p></td></tr><tr><td>only</td></tr></tbody></table></figure>')
        self.assertEqual(convert(html), "| Key | Value |\n|---|---|\n| a\\|b | x<br>y |\n| only |  |\n")

    def test_callouts_become_github_alerts(self):
        html = ('<div class="callout callout--warning"><p class="callout__title">Heads up</p>'
                '<p>Line one<br>Line two</p></div>')
        self.assertEqual(convert(html), "> [!WARNING]\n> **Heads up**\n>\n> Line one\n> Line two\n")

    def test_tabs_put_each_label_before_its_content(self):
        html = ('<div class="tabs"><div class="tabs-menu"><span class="tabs-link is-active">Objective-C</span> '
                '<span class="tabs-link">Swift</span></div>'
                '<div class="tab"><pre><code class="language-objectivec">[a b];</code></pre></div>'
                '<div class="tab is-hidden"><pre><code class="language-swift">a.b()</code></pre></div></div>')
        self.assertEqual(convert(html), "**Objective-C**\n\n```objectivec\n[a b];\n```\n\n**Swift**\n\n```swift\na.b()\n```\n")

    def test_the_sdk_selector_labels_each_block_with_its_sdks(self):
        html = ('<div class="tabs"><div class="tabs-menu"><span class="tabs-link">Web</span> '
                '<span class="tabs-link">Android</span> <span class="tabs-link">iOS</span></div>'
                '<div class="tab"></div><div class="tab is-hidden"></div><div class="tab is-hidden"></div></div>'
                '<h2>Events</h2>'
                '<div class="automated-tab-item-generated-1"><pre><code class="language-java">a();</code></pre></div>'
                '<p class="automated-tab-item-generated-1">Android note.</p>'
                '<div class="automated-tab-item-generated-0 automated-tab-item-generated-2"><p>Shared.</p></div>')
        self.assertEqual(convert(html), (
            "### Events\n\n**For Android:**\n\n```java\na();\n```\n\nAndroid note.\n\n**For Web, iOS:**\n\nShared.\n"))

    def test_cards_become_links_and_version_links_are_labeled(self):
        html = ('<div class="card-grid"><a class="card-link" href="https://e.test/1"><div class="card">'
                '<div class="card-icon"><em class="fa-solid fa-book"></em></div><p class="card-text">Guide</p></div></a>'
                '<div class="card"><div class="card-icon"><a href="https://e.test/2"><em class="fa-solid fa-x"></em></a>'
                '</div><p class="card-text"><a class="card-link" href="https://e.test/2">Other</a></p></div></div>'
                '<p><a class="cv-until-26.01" href="https://e.test/old">here</a> '
                '<a class="cv-since-27.0" href="https://e.test/new">here</a></p>')
        self.assertEqual(convert(html), (
            "- [Guide](https://e.test/1)\n- [Other](https://e.test/2)\n\n"
            "[here](https://e.test/old) (Countly 26.01 and earlier) [here](https://e.test/new) (Countly 27.0 and later)\n"))

    def test_styles_and_scripts_are_dropped_and_tag_like_text_is_escaped(self):
        html = ('<style>.x{}</style><script>alert(1)</script>'
                '<p>Returns Map&lt;String, Object&gt; and device_id=&lt;new&gt;; 1 &lt; 2.</p>'
                '<div class="img-container"><img src="https://e.test/i.png" alt="Dash"></div>')
        self.assertEqual(convert(html), (
            "Returns Map\\<String, Object> and device_id=\\<new>; 1 < 2.\n\n![Dash](https://e.test/i.png)\n"))


if __name__ == "__main__":
    unittest.main()
