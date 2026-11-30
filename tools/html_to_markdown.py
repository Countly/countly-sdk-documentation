"""Convert a help-center article body (Zendesk HTML) into Markdown that people and AI agents can read.

Besides plain HTML, the converter knows the help-center components:
- tabs: the content of each tab follows the tab's label,
- the SDK selector of the Quick Access guides: each block is labeled with the SDKs it is for,
- callouts: GitHub alerts (> [!NOTE]),
- card grids: lists of links,
- links that the help center shows for one Countly version only: labeled with that version.
"""
import re
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP = {"script", "style", "svg", "button", "colgroup", "template", "head", "noscript"}
BLOCK = {
    "address", "article", "aside", "blockquote", "dd", "details", "div", "dl", "dt", "figcaption", "figure",
    "footer", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre",
    "section", "summary", "table", "ul",
}
ALERTS = {"callout--info": "NOTE", "callout--success": "TIP", "callout--warning": "WARNING", "callout--danger": "CAUTION"}
LANGUAGES = {
    "arkts": "typescript", "bash": "bash", "c": "c", "cpp": "cpp", "cs": "csharp", "csharp": "csharp", "css": "css",
    "dart": "dart", "go": "go", "gradle": "groovy", "groovy": "groovy", "html": "html", "java": "java",
    "javascript": "javascript", "js": "javascript", "json": "json", "kotlin": "kotlin", "kt": "kotlin",
    "objc": "objectivec", "objectivec": "objectivec", "php": "php", "plaintext": "text", "properties": "properties",
    "python": "python", "ruby": "ruby", "sh": "bash", "shell": "bash", "sql": "sql", "swift": "swift",
    "text": "text", "ts": "typescript", "typescript": "typescript", "xml": "xml", "yaml": "yaml", "yml": "yaml",
}
GENERATED_TAB = "automated-tab-item-generated-"
BR = " "


class Node:
    """One element of the parsed body."""

    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children = tag, dict(attrs), parent, []

    def classes(self):
        """Return the element's class names."""
        return (self.attrs.get("class") or "").split()

    def elements(self):
        """Return the element children, in order."""
        return [c for c in self.children if isinstance(c, Node)]

    def descendants(self):
        """Yield every element below this one, in document order."""
        for child in self.elements():
            yield child
            yield from child.descendants()


class TreeBuilder(HTMLParser):
    """Build a Node tree; an end tag closes the nearest open element with that name."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("body", {}, None)
        self.current = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, attrs, self.current))

    def handle_endtag(self, tag):
        node = self.current
        while node is not None and node.tag != tag:
            node = node.parent
        if node is not None and node.parent is not None:
            self.current = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def text_of(node, keep_breaks=False):
    """Return the text below node; <br> becomes a line break when keep_breaks is set."""
    parts = []
    for child in node.children:
        if isinstance(child, str):
            parts.append(child)
        elif child.tag == "br":
            parts.append("\n" if keep_breaks else " ")
        elif child.tag not in SKIP:
            parts.append(text_of(child, keep_breaks))
    return "".join(parts)


def squeeze(text):
    """Collapse HTML whitespace runs into single spaces, keeping the line breaks that <br> produced."""
    text = re.sub(r"[ \t\r\n\f\v\xa0]+", " ", text)
    return re.sub(f" *{BR} *", "\n", text).strip(" ")


def escape_text(text):
    """Escape a < that would start an HTML tag, so that GitHub shows it instead of hiding it as markup."""
    return re.sub(r"<(?=[A-Za-z/!?])", r"\\<", text)


def wrap(marker, text):
    """Put an emphasis marker around text, keeping the outer spaces outside the marker."""
    core = text.strip()
    if not core:
        return text
    if core.startswith(marker) and core.endswith(marker):
        return text
    lead = text[: len(text) - len(text.lstrip())]
    trail = text[len(text.rstrip()):]
    return f"{lead}{marker}{core}{marker}{trail}"


def code_span(text):
    """Return inline code that survives backticks inside it."""
    text = squeeze(text).replace("\n", " ")
    if not text:
        return ""
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * (longest + 1)
    pad = " " if text.startswith("`") or text.endswith("`") else ""
    return f"{fence}{pad}{text}{pad}{fence}"


def language_of(pre):
    """Return the fence language of a code block, from its <code> or <pre> classes."""
    candidates = [c for n in [pre] + list(pre.descendants()) if n.tag in ("pre", "code") for c in n.classes()]
    for name in candidates:
        if name.startswith("language-"):
            name = name[len("language-"):]
        key = re.sub(r"[^a-z+]", "", name.lower()).replace("c++", "cpp")
        if key in LANGUAGES:
            return LANGUAGES[key]
    return ""


def version_note(link):
    """Return the version label of a link that the help center shows for one Countly version only."""
    for name in link.classes():
        if name.startswith("cv-until-"):
            return f" (Countly {name[len('cv-until-'):]} and earlier)"
        if name.startswith("cv-since-"):
            return f" (Countly {name[len('cv-since-'):]} and later)"
    return ""


def is_icon(node):
    """Return True for a Font Awesome icon element."""
    return any(c in ("fa", "fa-solid", "fa-brands", "fa-regular") or c.startswith("fa-") for c in node.classes())


def is_empty(node):
    """Return True when an element holds no text and no image."""
    return not text_of(node).strip() and not any(d.tag == "img" for d in node.descendants())


def anchor_slug(text):
    """Return the anchor GitHub gives a Markdown heading with this text."""
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


class Converter:
    """Renders one parsed body as Markdown blocks."""

    def __init__(self, root, title=None):
        self.selector = self.find_selector(root)
        self.anchors = self.find_anchors(root, title)

    @staticmethod
    def find_anchors(root, title):
        """Return {heading id: GitHub anchor}, numbering repeated headings as GitHub does (-1, -2, ...)."""
        used, anchors = {}, {}

        def claim(text):
            base = anchor_slug(text)
            count = used.get(base, 0)
            used[base] = count + 1
            return base if count == 0 else f"{base}-{count}"

        if title:
            claim(title)
        for node in root.descendants():
            if re.fullmatch(r"h[1-6]", node.tag) and squeeze(text_of(node)):
                anchor = claim(squeeze(text_of(node)).replace("\n", " "))
                if node.attrs.get("id"):
                    anchors[node.attrs["id"]] = anchor
        return anchors

    @staticmethod
    def find_selector(root):
        """Return {index: SDK name} of the Quick Access SDK selector: a tab set whose tabs are all empty."""
        for node in root.descendants():
            if "tabs" in node.classes():
                panes = [c for c in node.elements() if "tab" in c.classes()]
                if panes and all(is_empty(p) for p in panes):
                    links = [d for d in node.descendants() if "tabs-link" in d.classes()]
                    return {i: squeeze(text_of(link)) for i, link in enumerate(links)}
        return {}

    def label_of(self, node):
        """Return the SDK names an element of the Quick Access guides is for, or None."""
        if not self.selector:
            return None
        indexes = sorted({int(c[len(GENERATED_TAB):]) for c in node.classes() if c.startswith(GENERATED_TAB) and c[len(GENERATED_TAB):].isdigit()})
        names = [self.selector[i] for i in indexes if i in self.selector]
        return ", ".join(names) if names else None

    def inline(self, node):
        """Return the inline Markdown of node's children, with <br> kept as BR."""
        parts = []
        for child in node.children:
            if isinstance(child, str):
                parts.append(escape_text(child))
                continue
            tag = child.tag
            if tag in SKIP or (tag in ("em", "i", "span") and is_icon(child)):
                continue
            if tag == "br":
                parts.append(BR)
            elif tag in ("strong", "b"):
                parts.append(wrap("**", self.inline(child)))
            elif tag in ("em", "i"):
                parts.append(wrap("*", self.inline(child)))
            elif tag == "code":
                parts.append(code_span(text_of(child)))
            elif tag == "a":
                parts.append(self.link(child))
            elif tag == "img":
                parts.append(self.image(child))
            elif tag in BLOCK:
                parts.append(" " + self.inline(child) + " ")
            else:
                parts.append(self.inline(child))
        return "".join(parts)

    def link(self, node):
        """Return a Markdown link; a link without a target keeps only its text."""
        text = squeeze(self.inline(node)).replace("\n", " ")
        href = (node.attrs.get("href") or "").strip()
        if not href:
            return text
        if href.startswith("#") and href[1:] in self.anchors:
            href = "#" + self.anchors[href[1:]]
        return f"[{text or href}]({href.replace(' ', '%20')}){version_note(node)}"

    @staticmethod
    def image(node):
        """Return a Markdown image."""
        alt = squeeze(node.attrs.get("alt") or "").replace("]", "")
        src = (node.attrs.get("src") or "").strip()
        return f"![{alt}]({src})" if src else ""

    def blocks(self, node, label=None, in_callout=False):
        """Return the Markdown blocks of node's children; consecutive inline content becomes one paragraph."""
        out, buffer = [], []

        def flush():
            text = squeeze("".join(buffer))
            buffer.clear()
            if text.strip():
                out.append(text.strip())

        current = label
        for child in node.children:
            if isinstance(child, str):
                buffer.append(escape_text(child))
                continue
            if child.tag in SKIP:
                continue
            child_label = self.label_of(child) or label
            if child_label != current:
                flush()
                if child_label and child_label != label:
                    out.append(f"**For {child_label}:**")
                current = child_label
            if child.tag in BLOCK:
                flush()
                out.extend(self.block(child, child_label, in_callout))
            else:
                buffer.append(self.inline_one(child))
        flush()
        return out

    def inline_one(self, node):
        """Return the inline Markdown of one element."""
        holder = Node("span", {}, None)
        holder.children = [node]
        return self.inline(holder)

    def block(self, node, label, in_callout):
        """Return the Markdown blocks of one block-level element."""
        tag, classes = node.tag, node.classes()
        if "tabs" in classes:
            return self.tabs(node, label, in_callout)
        if "callout" in classes:
            return self.callout(node, label)
        if "card-grid" in classes:
            return self.cards(node)
        if re.fullmatch(r"h[1-6]", tag):
            text = squeeze(self.inline(node)).replace("\n", " ")
            if not text:
                return []
            if in_callout:
                return [wrap("**", text)]
            return ["#" * min(int(tag[1]) + 1, 6) + " " + text]
        if tag == "p" and in_callout and "callout__title" in classes:
            return [wrap("**", squeeze(self.inline(node)).replace("\n", " "))]
        if tag == "pre":
            return self.code_block(node)
        if tag in ("ul", "ol"):
            return self.list_block(node, label, in_callout)
        if tag == "table":
            return self.table(node, label, in_callout)
        if tag == "hr":
            return ["---"]
        if tag == "blockquote":
            inner = self.blocks(node, label, in_callout)
            return ["\n".join("> " + line if line else ">" for line in "\n\n".join(inner).split("\n"))] if inner else []
        return self.blocks(node, label, in_callout)

    def tabs(self, node, label, in_callout):
        """Return each tab's label followed by its content; the empty SDK selector renders as nothing."""
        panes = [c for c in node.elements() if "tab" in c.classes()]
        names = [squeeze(text_of(d)) for d in node.descendants() if "tabs-link" in d.classes()]
        out = []
        for name, pane in zip(names, panes):
            inner = self.blocks(pane, label, in_callout)
            if inner:
                out.append(f"**{name}**")
                out.extend(inner)
        return out

    def callout(self, node, label):
        """Return a callout as a GitHub alert."""
        kind = next((ALERTS[c] for c in node.classes() if c in ALERTS), "NOTE")
        inner = self.blocks(node, label, in_callout=True)
        if not inner:
            return []
        lines = [f"> [!{kind}]"]
        for line in "\n\n".join(inner).split("\n"):
            lines.append("> " + line if line else ">")
        return ["\n".join(lines)]

    def cards(self, node):
        """Return a card grid as a list of links."""
        items = []
        for card in (d for d in node.descendants() if "card" in d.classes()):
            text_node = next((d for d in card.descendants() if "card-text" in d.classes()), card)
            text = squeeze(text_of(text_node))
            anchor = card.parent if card.parent is not None and card.parent.tag == "a" else None
            anchor = anchor or next((d for d in card.descendants() if d.tag == "a" and d.attrs.get("href")), None)
            href = (anchor.attrs.get("href") or "").strip() if anchor is not None else ""
            items.append(f"- [{text}]({href})" if href else f"- {text}")
        return ["\n".join(items)] if items else []

    @staticmethod
    def code_block(node):
        """Return a fenced code block with the block's language."""
        text = text_of(node, keep_breaks=True).replace("\xa0", " ").replace("\r\n", "\n")
        if text.startswith("\n"):
            text = text[1:]
        text = text.rstrip()
        if not text.strip():
            return []
        longest = max((len(run) for run in re.findall(r"`{3,}", text)), default=2)
        fence = "`" * (longest + 1)
        return [f"{fence}{language_of(node)}\n{text}\n{fence}"]

    def list_block(self, node, label, in_callout):
        """Return a bullet or numbered list; a list nested directly in a list goes under the previous item."""
        ordered = node.tag == "ol"
        items = []
        for child in node.elements():
            if child.tag == "li":
                items.append([child])
            elif child.tag in ("ul", "ol") and items:
                items[-1].append(child)
        lines = []
        for number, parts in enumerate(items, start=1):
            marker = f"{number}. " if ordered else "- "
            pad = " " * len(marker)
            inner = self.blocks(parts[0], label, in_callout)
            for extra in parts[1:]:
                inner.extend(self.list_block(extra, label, in_callout))
            body = "\n\n".join(inner).split("\n") if inner else [""]
            lines.append(marker + body[0])
            lines.extend(pad + line if line else "" for line in body[1:])
        return ["\n".join(lines)] if lines else []

    def table(self, node, label, in_callout):
        """Return a GitHub table; the first row is the header."""
        rows = []
        for row in (d for d in node.descendants() if d.tag == "tr"):
            cells = [c for c in row.elements() if c.tag in ("td", "th")]
            rows.append([self.cell(c, label, in_callout) for c in cells])
        rows = [r for r in rows if any(r)]
        if not rows:
            return []
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        lines = ["| " + " | ".join(rows[0]) + " |", "|" + "|".join(["---"] * width) + "|"]
        lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return ["\n".join(lines)]

    def cell(self, node, label, in_callout):
        """Return the one-line Markdown of a table cell."""
        text = "<br>".join(b.replace("\n", "<br>") for b in self.blocks(node, label, in_callout))
        return text.replace("|", "\\|")


def convert(html, title=None):
    """Return the Markdown of a help-center article body; title is the heading placed above it, if any."""
    builder = TreeBuilder()
    builder.feed(html or "")
    builder.close()
    converter = Converter(builder.root, title)
    markdown = "\n\n".join(converter.blocks(builder.root))
    return re.sub(r"\n{3,}", "\n\n", markdown).strip() + "\n"
