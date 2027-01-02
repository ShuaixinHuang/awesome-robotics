"""Offline checks for resource rows, navigation anchors and published counts."""

import json
import posixpath
import re
import string
import sys
from html import unescape
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ("robots", "embedded", "arch-os", "ml")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")


def without_hidden_blocks(text):
    """Ignore fenced examples and HTML comment blocks, preserving line numbers."""
    lines = []
    fence = None
    in_comment = False
    for line in text.splitlines():
        marker = re.match(r" {0,3}(`{3,}|~{3,})(.*)", line)
        if fence:
            # A closer uses the same character and must be at least as long.
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            lines.append("")
        elif in_comment or re.match(r" {0,3}<!--", line):
            # GFM §4.6 type 2. Fences inside the comment have no effect.
            in_comment = "-->" not in line
            lines.append("")
        elif marker and (marker[1].startswith("~") or "`" not in marker[2]):
            fence = marker[1]
            lines.append("")
        else:
            lines.append(line)
    return "\n".join(lines)


def visible_inline(text, *, keep_code=False, mark_code=False):
    # Match escapes, code spans and single-line comments in source order.
    # A literal comment opener in code must not hide the next real link.
    comment = r"<!--(?!-?>)(?:[^-\n]|-(?!-))*-->"

    def replace(match):
        if match[0].startswith("\\") or (keep_code and match[1]):
            return match[0]
        # A nonempty code span can be a visible label. Mask its contents
        # so a link shown as an example inside the code stays inactive.
        if mark_code and match[1] and match[0].strip("`").strip():
            return " x "
        return " "

    return re.sub(
        rf"\\[\\`<]|{comment}|{CODE_SPAN.pattern}",
        replace,
        text,
    )


def inline_link_pattern():
    """Single-line inline links used in this catalog (GFM §6.6)."""
    # A label can contain brackets or a linked badge. With ordinary links
    # inside links, the inner link wins, so leave it for the next match.
    char = r"(?:\\.|[^\[\]\\\n])"
    brackets = rf"\[{char}*\](?!\()"
    badge = rf"(?<=!)\[{char}*\](?=\()"
    label = rf"(?<![!\\])\[(?P<label>(?:{char}|{brackets}|{badge})*)\]"
    # GFM allows bounded nesting in bare destinations. Support three levels
    # of balanced parentheses, with escaped parentheses treated as literals.
    atom = r"(?:\\\S|[^\s()\\])"
    part = atom
    for _ in range(3):
        part = rf"(?:{atom}|\({part}*\))"
    destination = rf"(?:<(?P<angle>(?:\\.|[^\\<>\n])+)>|(?P<bare>(?!<){part}+))"
    title = r"""(?:"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|\((?:\\.|[^()\\\n])*\))"""
    return re.compile(label + rf"\([ \t]*{destination}(?:[ \t]+{title})?[ \t]*\)")


INLINE_LINK = inline_link_pattern()
ESCAPED_PUNCTUATION = re.compile(r"\\([" + re.escape(string.punctuation) + "])")


def link_target(match):
    # Only ASCII punctuation can be backslash-escaped in Markdown.
    return ESCAPED_PUNCTUATION.sub(r"\1", match["angle"] or match["bare"])


def local_fragment(match, *, require_label=False):
    if not match or (require_label and not has_inline_text(match["label"])):
        return None
    target = link_target(match)
    return unquote(target[1:]) if target.startswith("#") else None


def topic_targets(cells):
    # GFM parses links inside each cell. Joining cells can turn
    # "[Self | Driving](#driving)" into a link readers never see.
    for cell in cells:
        visible = visible_inline(cell, mark_code=True)
        for match in INLINE_LINK.finditer(visible):
            target = local_fragment(match, require_label=True)
            if target is not None:
                yield target


def index_anchors(text, document):
    """Keep the first definition of each explicit anchor within one document."""
    first_lines = {}
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        for name in re.findall(r'<a id="([^"]+)"></a>', line):
            if name in first_lines:
                errors.append(
                    f"{document}:{number}: duplicate explicit anchor #{name} "
                    f"(first on line {first_lines[name]})"
                )
            else:
                first_lines[name] = number
    return first_lines, errors


def check_robot_topics(navigation, source_lines):
    """Match the robot navigation table to the section's level-three headings."""
    errors = []
    topics = {}
    links = {}
    in_robots = False
    table_width = 0
    pending = None
    heading_count = 0
    for number, line in enumerate(navigation.splitlines(), 1):
        anchor = re.fullmatch(r'<a id="([^"]+)"></a>', line)
        if anchor and anchor[1] in (*SECTIONS, "top", "credits"):
            in_robots = anchor[1] == "robots"
            pending = None
            continue
        if not in_robots:
            continue
        if anchor:
            pending = anchor[1]
        elif line.startswith("### "):
            heading_count += 1
            if pending is None:
                errors.append(f"Line {number}: robot topic needs an explicit anchor")
            else:
                topics[pending] = number
            pending = None
        elif not heading_count:
            # Only collect rows after the Markdown table delimiter. An ordinary
            # line of links separated by pipes is not part of the topic table.
            source = source_lines[number - 1]
            if "|" not in source:
                table_width = 0
                continue
            # GFM splits cells before parsing inline code, and discards cells
            # beyond the header width instead of rendering their links.
            cells = table_cells(source)
            if not table_width:
                if len(cells) > 1 and all(re.fullmatch(r":?-+:?", c) for c in cells):
                    table_width = len(cells)
                    header_width = len(table_cells(source_lines[number - 2]))
                    if header_width != table_width:
                        errors.append(
                            f"Line {number}: robot topic delimiter has {table_width} "
                            f"columns but the header has {header_width}"
                        )
                continue
            if len(cells) > table_width:
                errors.append(
                    f"Line {number}: robot topic table hides cells after column {table_width}"
                )
            for target in topic_targets(cells[:table_width]):
                if target in links:
                    errors.append(f"Line {number}: duplicate robot topic link #{target}")
                links[target] = number

    for topic, number in topics.items():
        if topic not in links:
            errors.append(f"Line {number}: missing robot topic link #{topic}")
    for target, number in links.items():
        if target not in topics:
            errors.append(f"Line {number}: not a robot topic: #{target}")
    summary = re.search(r"\*\*(\d+) 个机器人专题\*\*", navigation)
    if summary is None or int(summary[1]) != heading_count:
        errors.append(f"Robot topic total must be {heading_count}")
    return errors


def table_cells(line):
    """Split cells on unescaped pipes, ignoring optional outer pipes."""
    cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line)]
    if not cells[0]:
        cells.pop(0)
    if cells and not cells[-1]:
        cells.pop()
    return cells


def has_delimiter(lines, header, width):
    """Check the line immediately after a one-based header line number."""
    cells = table_cells(lines[header]) if header < len(lines) else []
    return len(cells) == width and all(re.fullmatch(r":?-+:?", cell) for cell in cells)


def check_section_navigation(navigation, source_lines, counts):
    """Only the main navigation table supplies the published section counts."""
    errors = []
    summary = re.search(r"\*\*(\d+) 大方向\*\*", navigation)
    if summary is None or int(summary[1]) != len(counts):
        errors.append(f"Section total must be {len(counts)}")

    in_navigation = False
    header = None
    links = {}
    for number, line in enumerate(navigation.splitlines(), 1):
        if not in_navigation:
            in_navigation = line == '<a id="navigation"></a>'
            continue
        if line.startswith('<a id="'):
            break
        if header is None:
            if "|" not in line:
                continue
            header = number
            if len(table_cells(source_lines[number - 1])) != 3 or not has_delimiter(
                source_lines, number, 3
            ):
                errors.append(
                    f"Line {number}: expected a three-column section header and delimiter"
                )
            continue
        if number == header + 1:
            continue
        if not line.strip():
            break
        # GFM ignores excess cells. A correct count hidden in column four
        # must never override the number readers see in column three.
        # Code next to the number remains visible and must not be stripped.
        cells = table_cells(source_lines[number - 1])
        if len(cells) != 3:
            errors.append(f"Line {number}: expected three section navigation columns")
        entry = visible_inline(cells[0], mark_code=True).strip() if cells else ""
        section = local_fragment(INLINE_LINK.fullmatch(entry), require_label=True)
        if section not in counts:
            errors.append(f"Line {number}: expected a section link in column 1")
            continue
        first = links.setdefault(section, number)
        if first != number:
            errors.append(
                f"Line {number}: duplicate section link #{section} (first on line {first})"
            )
        count = visible_inline(cells[2], keep_code=True).strip() if len(cells) >= 3 else ""
        if count != str(counts[section]):
            errors.append(
                f"Line {number}: Navigation count for #{section} must be {counts[section]}"
            )
    for section in counts:
        if section not in links:
            errors.append(f"Missing section link #{section}")
    return errors


def has_inline_text(text):
    # GFM §6.2 requires the semicolon. html.unescape alone would also
    # turn literal text such as "&nbsp" into whitespace.
    text = re.sub(
        r"&(?:[A-Za-z][A-Za-z0-9]*|#[0-9]{1,7}|#[xX][0-9a-fA-F]{1,6});",
        lambda match: unescape(match[0]),
        text,
    )
    return bool(text.strip().strip("*").strip())


def resource_has_text(cell):
    # Keep link labels only, so a URL cannot fill an otherwise empty cell.
    text = visible_inline(cell, mark_code=True)
    labels = INLINE_LINK.sub(r"\g<label>", text)
    return has_inline_text(labels)


def resource_name_key(cell):
    """Compare names copied from a linked feature or written as inline code."""
    def strip_emphasis(text):
        # Keep unpaired stars in names such as A*.
        text = text.strip()
        match = re.fullmatch(r"(\*{1,3})(.+)\1", text)
        return match[2].strip() if match else text

    name = strip_emphasis(visible_inline(cell, keep_code=True))
    # Keep qualifiers outside a link. A code span containing Markdown
    # displays the syntax literally, so unwrap the link before the code.
    link = INLINE_LINK.fullmatch(name)
    if link:
        name = strip_emphasis(link["label"])
    code = CODE_SPAN.match(name)
    if code and code.end() == len(name):
        name = name.strip("`").strip()
    return name.casefold()


def project_targets(cell):
    """Read inline HTTP(S) links, excluding code, images and escaped brackets."""
    for match in INLINE_LINK.finditer(visible_inline(cell, mark_code=True)):
        if not has_inline_text(match["label"]):
            continue
        link = link_target(match)
        try:
            target = urlsplit(link)
        except ValueError:
            continue
        if target.scheme not in ("http", "https"):
            continue
        if target.hostname and not re.search(r"\s", target.hostname):
            yield target


def check_catalog(text):
    errors = []
    counts = dict.fromkeys(SECTIONS, 0)
    names = {}
    repositories = {}
    text = without_hidden_blocks(text)
    lines = text.splitlines()
    navigation = visible_inline(text)
    errors.extend(check_robot_topics(navigation, lines))
    anchors, duplicates = index_anchors(navigation, "README.md")
    errors.extend(duplicates)
    for match in INLINE_LINK.finditer(navigation):
        target = local_fragment(match)
        if target is not None and target not in anchors:
            errors.append(f"Missing explicit navigation anchor: #{target}")
    section = None
    table_header = None
    for number, line in enumerate(lines, 1):
        match = re.fullmatch(r'<a id="([^"]+)"></a>', line)
        if match and match[1] in counts:
            section = match[1]
        elif match and match[1] in ("top", "credits"):
            section = None
        line = line.strip()
        if "|" not in line:
            table_header = None
            continue
        if re.match(r"^\|?\s*项目名称\s*\|", line):
            table_header = number
            if len(table_cells(line)) != 4:
                errors.append(f"Line {number}: expected four resource header columns")
            # GFM needs a matching delimiter row directly below the header.
            # Look ahead without consuming the first resource if it is missing.
            if not has_delimiter(lines, number, 4):
                errors.append(
                    f"Line {number}: expected a four-column delimiter below the header"
                )
            continue
        # The table identifies resources even when project names aren't bold.
        # Keep catching conventional bold rows detached from their header.
        if table_header is None and not line.startswith("| **"):
            continue
        # A malformed alignment row should not inflate the published totals.
        if number - 1 == table_header and re.fullmatch(r"[-:| \t]+", line):
            continue
        cells = table_cells(line)
        if section not in counts:
            errors.append(f"Line {number}: resource outside a catalog section")
            continue
        counts[section] += 1
        if table_header is None:
            errors.append(f"Line {number}: resource is detached from its table header")
        if len(cells) != 4:
            errors.append(f"Line {number}: expected four resource columns")
            continue
        if resource_has_text(cells[0]):
            first = names.setdefault(resource_name_key(cells[0]), number)
            if first != number:
                errors.append(
                    f"Line {number}: duplicate resource name {cells[0]} (first on line {first})"
                )
        else:
            errors.append(f"Line {number}: missing resource name in column 1")
        if not resource_has_text(cells[1]):
            errors.append(f"Line {number}: missing resource author in column 2")
        # The catalog also accepts an explicit pointer to a source in the description.
        if visible_inline(cells[2], keep_code=True).strip() == "见说明":
            if not any(project_targets(cells[3])):
                errors.append(f"Line {number}: expected a project or source link in column 4")
            continue
        if not resource_has_text(cells[3]):
            errors.append(f"Line {number}: missing resource description in column 4")
        targets = list(project_targets(cells[2]))
        if not targets:
            errors.append(f"Line {number}: expected a project or source link in column 3")
        # Only root URLs in the project column identify the project. Multiple
        # resources can legitimately link to different paths in one monorepo.
        for target in targets:
            if target.hostname not in ("github.com", "www.github.com"):
                continue
            match = re.fullmatch(r"/([\w-]+/[\w.-]+)/?", target.path)
            if not match:
                continue
            key = match[1].casefold().removesuffix(".git")
            first = repositories.setdefault(key, number)
            if first != number:
                errors.append(
                    f"Line {number}: duplicate GitHub repository {key} (first on line {first})"
                )
    summary = re.search(r"\*\*(\d+) 个资源条目\*\*", navigation)
    if summary is None or int(summary[1]) != sum(counts.values()):
        errors.append(f"Resource total must be {sum(counts.values())}")
    errors.extend(check_section_navigation(navigation, lines, counts))
    return counts, errors


def check_documentation_links(root):
    """Check relative Markdown links using the catalog's explicit anchors."""
    root = root.resolve()
    # Use repository paths as strings. Windows Path equality ignores case,
    # and resolve() can silently correct the spelling of an existing file.
    documents = {
        path.relative_to(root).as_posix(): visible_inline(
            without_hidden_blocks(path.read_text(encoding="utf-8"))
        )
        for path in [*root.glob("*.[mM][dD]"), *(root / "docs").rglob("*.[mM][dD]")]
        if path.is_file()
    }
    anchors = {}
    spellings = {}
    errors = []
    for path, text in documents.items():
        spellings.setdefault(path.casefold(), []).append(path)
        anchors[path], duplicates = index_anchors(text, path)
        errors.extend(duplicates)
    for source, text in documents.items():
        for number, line in enumerate(text.splitlines(), 1):
            for match in INLINE_LINK.finditer(line):
                link = link_target(match)
                location = f"{source}:{number}"
                if link.startswith("//"):
                    continue
                try:
                    target = urlsplit(link)
                    if target.scheme or target.netloc:
                        continue
                    path = unquote(target.path)
                    if path and not path.lower().endswith(".md"):
                        continue
                    if not path and not target.fragment:
                        continue
                except ValueError:
                    errors.append(f"{location}: invalid link {link}")
                    continue
                destination = source
                if path:
                    # GitHub resolves a leading slash from the repository root.
                    base = "" if path.startswith("/") else posixpath.dirname(source)
                    destination = posixpath.normpath(posixpath.join(base, path.lstrip("/")))
                if destination not in documents:
                    matches = spellings.get(destination.casefold(), [])
                    if len(matches) == 1:
                        errors.append(
                            f"{location}: Markdown path case mismatch in {link} "
                            f"(repository path {matches[0]})"
                        )
                    else:
                        errors.append(f"{location}: missing Markdown target {link}")
                elif target.fragment and unquote(target.fragment) not in anchors[destination]:
                    errors.append(f"{location}: missing explicit anchor in {link}")
    return errors


def main():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    counts, errors = check_catalog(text)
    # Both standalone checks inspect README.md anchors.
    reported = set(errors)
    errors.extend(error for error in check_documentation_links(ROOT) if error not in reported)
    print(
        json.dumps(
            {"total": sum(counts.values()), "sections": counts, "errors": errors},
            ensure_ascii=False,
            indent=2,
        )
    )
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
