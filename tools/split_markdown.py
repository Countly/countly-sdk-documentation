"""Divide a large Markdown page into parts, one per section, so that a reader can open only the part it needs.

A page larger than PART_LIMIT bytes is cut at its highest heading level that occurs at least twice. The text
before the first cut is the page's intro. A part larger than PART_LIMIT is divided again the same way. Headings
inside fenced code blocks are not headings.
"""
import re

PART_LIMIT = 30 * 1024
NAME_LENGTH = 60
HINT_COUNT = 8
RESERVED_NAMES = {"readme", "con", "prn", "aux", "nul"} | {f"{p}{n}" for p in ("com", "lpt") for n in range(1, 10)}
FENCE = re.compile(r"^\s*(`{3,})")
HEADING = re.compile(r"^(#{2,6}) (.+?)\s*$")
LINK = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")


class Part:
    """One section of a divided page: its title, its heading for link text, file name, text, the headings one level
    below it, and its own division (intro, parts) when it is divided again."""

    def __init__(self, title, heading, name, text, hints, division):
        self.title, self.heading, self.name = title, heading, name
        self.text, self.hints, self.division = text, hints, division


def code_lines(lines):
    """Return, for each line, True when it is a code fence or inside a fenced code block."""
    marks, fence = [], 0
    for line in lines:
        match = FENCE.match(line)
        if match:
            ticks = len(match.group(1))
            if not fence:
                fence = ticks
            elif ticks >= fence and line.strip() == "`" * ticks:
                fence = 0
            marks.append(True)
        else:
            marks.append(bool(fence))
    return marks


def headings(lines):
    """Return (line index, level, text) of each heading outside fenced code blocks."""
    found = []
    for index, (line, in_code) in enumerate(zip(lines, code_lines(lines))):
        heading = None if in_code else HEADING.match(line)
        if heading:
            found.append((index, len(heading.group(1)), heading.group(2)))
    return found


def cut(text):
    """Return (intro, [(heading, section text)]) cut at the highest heading level that occurs at least twice, or
    (text, []) when no level does. Joining the intro and the section texts with line breaks gives back text."""
    lines = text.split("\n")
    found = headings(lines)
    levels = sorted({level for _, level, _ in found})
    top = next((lv for lv in levels if sum(1 for _, level, _ in found if level == lv) >= 2), None)
    if top is None:
        return text, []
    starts = [(index, heading) for index, level, heading in found if level == top]
    sections = []
    for number, (start, heading) in enumerate(starts):
        end = starts[number + 1][0] if number + 1 < len(starts) else len(lines)
        sections.append((heading, "\n".join(lines[start:end])))
    return "\n".join(lines[: starts[0][0]]), sections


def plain(heading):
    """Return a heading's text without link and image markup, with the brackets that remain escaped."""
    text = LINK.sub(r"\1", heading)
    return text.replace("[", "\\[").replace("]", "\\]")


def part_name(heading, used, slug, number):
    """Return a file name for a section, unique among used: the heading's slug cut at NAME_LENGTH on a dash,
    part-<number> when the heading has no letters or digits, and -2, -3 ... for repeated headings."""
    name = slug(LINK.sub(r"\1", heading))
    if len(name) > NAME_LENGTH:
        name = name[:NAME_LENGTH]
        name = name[: name.rfind("-")] if "-" in name else name
    name = name.strip("-") or f"part-{number}"
    if name in RESERVED_NAMES:
        name += "-section"
    unique, count = name, 2
    while unique in used:
        unique, count = f"{name}-{count}", count + 1
    used.add(unique)
    return unique


def hints(section_text):
    """Return the headings directly below a section's own heading, as plain text."""
    found = headings(section_text.split("\n"))[1:]
    if not found:
        return []
    level = min(level for _, level, _ in found)
    return [plain(heading) for _, lv, heading in found if lv == level]


def size(text):
    """Return the size of text in UTF-8 bytes."""
    return len(text.encode("utf-8"))


def divide(text, slug, limit=PART_LIMIT):
    """Return (intro, [Part]) for text larger than limit that has a heading level occurring at least twice, or None.
    slug turns a heading into a file name; parts larger than limit are divided again."""
    if size(text) <= limit:
        return None
    intro, sections = cut(text)
    if not sections:
        return None
    used, parts = set(), []
    for number, (heading, section_text) in enumerate(sections, start=1):
        name = part_name(heading, used, slug, number)
        below_heading = section_text.split("\n", 1)[1] if "\n" in section_text else ""
        parts.append(Part(LINK.sub(r"\1", heading), plain(heading), name, section_text, hints(section_text),
                          divide(below_heading, slug, limit)))
    return intro, parts


def point_links_at(text, page):
    """Return text with its links to headings of the same page (](#anchor)) pointing at page, outside code blocks."""
    lines = text.split("\n")
    return "\n".join(line if in_code else line.replace("](#", f"]({page}#") for line, in_code in zip(lines, code_lines(lines)))
