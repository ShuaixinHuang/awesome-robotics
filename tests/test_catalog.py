import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.check_catalog import ROOT, check_catalog, check_documentation_links


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_real_catalog_passes_and_counts_every_direction(self):
        counts, errors = check_catalog(self.text)
        self.assertFalse(errors, errors)
        self.assertTrue(all(count > 0 for count in counts.values()))

    def test_missing_anchor_is_reported(self):
        _, errors = check_catalog(self.text.replace('<a id="vla"></a>', ""))
        self.assertTrue(any("#vla" in error for error in errors))

    def test_section_count_in_hidden_fourth_column_does_not_pass(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#robots)" in line)
        expected, _ = check_catalog(self.text)
        count = expected["robots"]
        lines[row] = f"| [Robots](#robots) | Overview | 0 | {count} |"
        counts, errors = check_catalog("\n".join(lines))
        self.assertEqual(counts, expected)
        self.assertIn(f"Line {row + 1}: expected three section navigation columns", errors)
        self.assertIn(f"Line {row + 1}: Navigation count for #robots must be {count}", errors)

    def test_section_links_must_be_unique_and_in_the_navigation_table(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#robots)" in line)
        sample = lines.copy()
        sample.insert(row, lines[row])
        _, errors = check_catalog("\n".join(sample))
        self.assertEqual(errors, [
            f"Line {row + 2}: duplicate section link #robots (first on line {row + 1})"
        ])
        # A row outside the table must not satisfy a missing section.
        sample = lines.copy()
        sample.insert(row + 1, "")
        _, errors = check_catalog("\n".join(sample))
        self.assertIn("Missing section link #embedded", errors)
        self.assertNotIn("Missing section link #robots", errors)

    def test_section_navigation_checks_header_width_and_delimiter(self):
        lines = self.text.splitlines()
        header = lines.index("| 方向 | 内容概览 | 条目数 |")
        for offset, replacement in ((0, "| A | B |"), (1, "| --- | --- |"), (1, "")):
            with self.subTest(offset=offset, replacement=replacement):
                sample = lines.copy()
                sample[header + offset] = replacement
                _, errors = check_catalog("\n".join(sample))
                self.assertIn(
                    f"Line {header + 1}: expected a three-column section header and delimiter",
                    errors,
                )

    def test_section_navigation_ignores_examples_and_accepts_compact_rows(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#robots)" in line)
        count = check_catalog(self.text)[0]["robots"]
        lines[row] = rf"[Robots](#robots)|A \| B|{count}"
        text = "`**9 大方向**`\n" + "\n".join(lines)
        self.assertEqual(check_catalog(text)[1], [])
        _, errors = check_catalog(text.replace("**4 大方向**", "**5 大方向**"))
        self.assertEqual(errors, ["Section total must be 4"])

    def test_section_link_cannot_be_replaced_by_a_sample_or_topic(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#robots)" in line)
        for cell in ("[SLAM](#slam)", "![Robots](#robots)", "`[Robots](#robots)`"):
            with self.subTest(cell=cell):
                sample = lines.copy()
                sample[row] = f"| {cell} | Overview | 0 |"
                # A correctly formatted row before #navigation is unrelated.
                _, errors = check_catalog("\n".join([lines[row]] + sample))
                self.assertIn("Missing section link #robots", errors)
                self.assertIn(f"Line {row + 2}: expected a section link in column 1", errors)

    def test_section_navigation_keeps_visible_link_and_count_next_to_comments(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#robots)" in line)
        count = check_catalog(self.text)[0]["robots"]
        lines[row] = f"| [Robots](#robots) <!-- old --> | Overview | {count} <!-- 0 --> |"
        self.assertEqual(check_catalog("\n".join(lines))[1], [])
        for number in (f"0 <!-- {count} -->", f"{count} `5`"):
            with self.subTest(number=number):
                lines[row] = f"| [Robots](#robots) | Overview | {number} |"
                _, errors = check_catalog("\n".join(lines))
                self.assertEqual(errors, [
                    f"Line {row + 1}: Navigation count for #robots must be {count}"
                ])

    def test_navigation_requires_visible_section_and_topic_labels(self):
        lines = self.text.splitlines()
        section = next(i for i, line in enumerate(lines) if "](#robots)" in line)
        topic = next(i for i, line in enumerate(lines) if "](#driving)" in line)
        expected = check_catalog(self.text)[0]
        for label in ("", "  ", "<!-- draft -->", "&nbsp;", "&#x20;"):
            with self.subTest(label=label):
                lines[section] = f"| [{label}](#robots) | Demo | {expected['robots']} |"
                lines[topic] = f"| [VLA](#vla) | [{label}](#driving) |"
                counts, errors = check_catalog("\n".join(lines))
                self.assertEqual(counts, expected)
                self.assertIn(f"Line {section + 1}: expected a section link in column 1", errors)
                self.assertIn("Missing section link #robots", errors)
                self.assertTrue(any("missing robot topic link #driving" in e for e in errors))

    def test_robot_topic_link_cannot_span_two_table_cells(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#driving)" in line)
        lines[row] = "| [VLA](#vla) [Self | Driving](#driving) |"
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(len(errors), 1)
        self.assertIn("missing robot topic link #driving", errors[0])
        lines[row] = r"| [VLA](#vla) | [Self \| Driving](#driving) |"
        self.assertEqual(check_catalog("\n".join(lines))[1], [])

    def test_navigation_keeps_code_labels_but_ignores_code_samples(self):
        lines = self.text.splitlines()
        section = next(i for i, line in enumerate(lines) if "](#robots)" in line)
        topic = next(i for i, line in enumerate(lines) if "](#driving)" in line)
        count = check_catalog(self.text)[0]["robots"]
        lines[section] = f"| [`&nbsp;`](#robots) | Demo | {count} |"
        lines[topic] = "| [<!-- note --> VLA](#vla) | [`Cars`](#driving) `[ML](#ml)` |"
        self.assertEqual(check_catalog("\n".join(lines))[1], [])

    def test_duplicate_readme_anchor_preserves_source_line_numbers(self):
        anchor = '<a id="sample"></a>'
        text = f"{anchor}\n~~~html\n{anchor}\n~~~\n{anchor}\n" + self.text
        counts, errors = check_catalog(text)
        self.assertEqual(counts, check_catalog(self.text)[0])
        self.assertEqual(errors, [
            "README.md:5: duplicate explicit anchor #sample (first on line 1)"
        ])

    def test_robot_topic_navigation_catches_valid_but_wrong_targets(self):
        for replacement, message in (
            ("](#slam)", "duplicate robot topic link #slam"),
            ("](#ml)", "not a robot topic: #ml"),
        ):
            with self.subTest(replacement=replacement):
                intro, marker, robots = self.text.partition('<a id="robots"></a>')
                text = intro + marker + robots.replace("](#driving)", replacement, 1)
                _, errors = check_catalog(text)
                self.assertTrue(any(message in e for e in errors), errors)
                self.assertTrue(
                    any("missing robot topic link #driving" in e for e in errors), errors
                )

    def test_quick_start_link_cannot_replace_a_missing_topic_entry(self):
        intro, marker, robots = self.text.partition('<a id="robots"></a>')
        self.assertIn("](#slam)", intro)
        text = intro + marker + robots.replace("](#slam)", "]", 1)
        _, errors = check_catalog(text)
        self.assertTrue(any("missing robot topic link #slam" in e for e in errors), errors)

    def test_robot_links_must_be_in_the_contiguous_topic_table(self):
        intro, marker, robots = self.text.partition('<a id="robots"></a>')
        intro += marker + "\n\n[Home](#top) | [More](#ml)\n"
        _, errors = check_catalog(intro + robots)
        self.assertEqual(errors, [])
        lines = robots.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#driving)" in line)
        lines.insert(row, "")
        _, errors = check_catalog(intro + "\n".join(lines))
        self.assertTrue(any("missing robot topic link #driving" in e for e in errors))

    def test_robot_table_needs_a_matching_header_and_delimiter(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#driving)" in line)
        lines[row - 2] += " Extra |"
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(errors, [
            f"Line {row}: robot topic delimiter has 2 columns but the header has 3"
        ])

    def test_robot_links_in_excess_cells_are_not_visible(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#driving)" in line)
        for extra in ("|", "`|`"):
            with self.subTest(extra=extra):
                sample = lines.copy()
                sample[row] = f"| [VLA](#vla) {extra} | [Driving](#driving) |"
                _, errors = check_catalog("\n".join(sample))
                self.assertIn(
                    f"Line {row + 1}: robot topic table hides cells after column 2", errors
                )
                self.assertTrue(any("missing robot topic link #driving" in e for e in errors))

    def test_robot_table_accepts_short_rows_and_escaped_pipes(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#driving)" in line)
        lines[row:row + 1] = [
            r"| [VLA \| models](#vla) `\|` | [Driving](#driving) |",
            "| `[Sample](#ml)` |",
        ]
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(errors, [])

    def test_navigation_uses_the_destination_without_the_link_title(self):
        text = self.text.replace("](#robots)", ']( <#robots> "Robot projects" )', 1)
        text = text.replace("](#driving)", "](#driving (Cars))", 1)
        self.assertEqual(check_catalog(text)[1], [])
        _, errors = check_catalog(text.replace("#driving (Cars)", "#lost (Cars)"))
        self.assertIn("Missing explicit navigation anchor: #lost", errors)
        self.assertTrue(any("missing robot topic link #driving" in e for e in errors))

    def test_robot_topic_summary_tracks_headings_and_ignores_code_samples(self):
        text = re.sub(r"\d+ 个机器人专题", "0 个机器人专题", self.text, count=1)
        _, errors = check_catalog(text)
        self.assertTrue(any("Robot topic total must be" in e for e in errors), errors)
        text = self.text.replace("#driving", "#road-vehicles").replace(
            'id="driving"', 'id="road-vehicles"'
        )
        sample = '\n~~~md\n<a id="sample"></a>\n### Demo\n| [Try](#sample) |\n~~~\n'
        text = text.replace('<a id="robots"></a>', '<a id="robots"></a>' + sample)
        _, errors = check_catalog(text)
        self.assertEqual(errors, [])

    def test_new_topic_needs_an_explicit_anchor(self):
        anchor = '<a id="tools"></a>'
        text = self.text.replace(anchor, "### New topic\n\n" + anchor, 1)
        _, errors = check_catalog(text)
        self.assertTrue(any("robot topic needs an explicit anchor" in e for e in errors))

    def test_readme_examples_are_not_navigation(self):
        example = (
            '\n`<a id="vla"></a>` and ``[Sample](#inline)``\n'
            '````markdown\n```\n[Sample](#fenced)\n<a id="ml"></a>\n'
            '| **Sample** | Team | [Source](https://example.com) | Example |\n````\n'
        )
        text = self.text.replace('<a id="vla"></a>', '<a id="vla"></a>' + example)
        _, errors = check_catalog(text)
        self.assertEqual(errors, [])
        _, errors = check_catalog(self.text.replace('<a id="vla"></a>', "") + example)
        self.assertTrue(any("#vla" in error for error in errors))

    def test_detached_table_rows_are_reported(self):
        _, errors = check_catalog(
            self.text.replace("\n| **robot-data-diff**", "\n\n| **robot-data-diff**")
        )
        self.assertTrue(any("detached" in error for error in errors))

    def test_commented_drafts_do_not_change_counts_or_supply_the_summary(self):
        draft = (
            "   <!--\n"
            "**0 个资源条目**\n"
            "| **LeLab** | Team | [Code](https://example.com) | Draft |\n"
            "```markdown\n"
            "-->\n"
        )
        self.assertEqual(check_catalog(draft + self.text), check_catalog(self.text))
        summary = re.search(r"\*\*\d+ 个资源条目\*\*", self.text)[0]
        hidden = self.text.replace(summary, f"Draft <!-- {summary} -->", 1)
        self.assertTrue(any("Resource total" in e for e in check_catalog(hidden)[1]))

    def test_topic_link_inside_an_inline_comment_is_missing(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if "](#driving)" in line)
        lines[row] = "| [VLA](#vla) | <!-- [Driving](#driving) --> |"
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(len(errors), 1)
        self.assertIn("missing robot topic link #driving", errors[0])

    def test_added_resource_requires_total_and_navigation_updates(self):
        row = "| **Checker fixture** | Example | [Source](https://example.com) | Test only |\n"
        text = self.text.replace("| **LeLab**", row + "| **LeLab**", 1)
        counts, errors = check_catalog(text)
        original, _ = check_catalog(self.text)
        self.assertEqual(counts["robots"], original["robots"] + 1)
        self.assertTrue(any("Resource total" in error for error in errors))
        self.assertTrue(
            any("Navigation count for #robots" in error for error in errors)
        )

    def test_plain_project_names_are_counted_and_checked_for_duplicates(self):
        row = next(
            line for line in self.text.splitlines() if line.startswith("| **LeLab**")
        )
        plain = row.replace("**LeLab**", "LeLab")
        counts, errors = check_catalog(self.text.replace(row, plain))
        self.assertEqual(errors, [])
        duplicate, errors = check_catalog(self.text.replace(row, plain + "\n" + row))
        self.assertEqual(duplicate["robots"], counts["robots"] + 1)
        for message in (
            "duplicate resource name",
            "duplicate GitHub repository",
            "Resource total",
            "Navigation count for #robots",
        ):
            self.assertTrue(any(message in error for error in errors), errors)

    def test_linked_and_code_names_match_the_first_resource_across_sections(self):
        lines = self.text.splitlines()
        first = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        last = next(i for i, line in enumerate(lines) if line.startswith("| **DeepSeek**"))
        expected = check_catalog(self.text)[0]
        for name in (
            "[LeLab](https://github.com/huggingface/leLab)",
            '**[lelab](<https://example.org/v2> "Overview")**',
            "[**LeLab**](https://example.org) <!-- note -->",
            "`LeLab`",
            "[`LELAB`](https://example.org)",
        ):
            with self.subTest(name=name):
                lines[last] = f"| {name} | Team | [Site](https://example.org) | Demo |"
                counts, errors = check_catalog("\n".join(lines))
                self.assertEqual(counts, expected)
                self.assertEqual(errors, [
                    f"Line {last + 1}: duplicate resource name {name} (first on line {first + 1})"
                ])

    def test_resource_names_preserve_qualifiers_and_literal_markdown(self):
        lines = self.text.splitlines()
        rows = (i for i, line in enumerate(lines) if line.startswith("| **"))
        for name in (
            "**DemoTool**",
            "[DemoTool](https://example.org) SDK",
            "`[DemoTool](https://example.org)`",
            "[`Other`](https://example.org)",
            "[`Another`](https://example.org)",
            "A",
            "[A*](https://example.org)",
        ):
            lines[next(rows)] = f"| {name} | Team | [Site](https://example.org) | Demo |"
        self.assertEqual(check_catalog("\n".join(lines))[1], [])

    def test_compact_table_preserves_escaped_pipes_and_ignores_separator(self):
        lines = self.text.splitlines()
        header = lines.index("| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |")
        lines[header:header + 3] = [
            "项目名称|发起人/作者|项目地址|项目介绍",
            ":---|:---|:---:|:---",
            r"Example|Team|[Source](https://example.com)|A \| B",
        ]
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(errors, [])

    def test_resource_header_requires_four_columns(self):
        lines = self.text.splitlines()
        header = lines.index("| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |")
        lines[header] = "| 项目名称 | 发起人/作者 | 项目地址 |"
        counts, errors = check_catalog("\n".join(lines))
        self.assertEqual(counts, check_catalog(self.text)[0])
        self.assertEqual(
            errors, [f"Line {header + 1}: expected four resource header columns"]
        )

    def test_resource_delimiter_errors_preserve_counts_and_first_resource(self):
        lines = self.text.splitlines()
        header = lines.index("| 项目名称 | 发起人/作者 | 项目地址 | 项目介绍 |")
        expected = check_catalog(self.text)[0]
        for delimiter in (
            [],
            ["| --- | --- | --- |"],
            ["| :--- | ::--- | --- | --- |"],
        ):
            with self.subTest(delimiter=delimiter):
                sample = lines.copy()
                sample[header + 1:header + 2] = delimiter
                counts, errors = check_catalog("\n".join(sample))
                self.assertEqual(counts, expected)
                self.assertEqual(
                    errors,
                    [f"Line {header + 1}: expected a four-column delimiter below the header"],
                )

    def test_resource_header_at_end_of_file_needs_a_delimiter(self):
        text = self.text.rstrip() + "\n项目名称|作者|项目地址|项目介绍"
        _, errors = check_catalog(text)
        line = len(text.splitlines())
        self.assertEqual(
            errors, [f"Line {line}: expected a four-column delimiter below the header"]
        )

    def test_plain_rows_need_four_columns_and_a_source(self):
        rows = (
            "| Missing link | Team | None | Example |\n"
            "| Missing column | Team | [Source](https://example.com) |\n"
        )
        _, errors = check_catalog(self.text.replace("| **LeLab**", rows + "| **LeLab**", 1))
        self.assertTrue(any("expected a project or source link" in e for e in errors))
        self.assertTrue(any("expected four resource columns" in e for e in errors))

    def test_empty_resource_fields_preserve_counts_and_report_each_line(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        lines[row] = "|  | <!-- team --> | [Code](https://example.org) |   |"
        lines[row + 1] = (
            "| **<!-- pending -->** | [ ](https://example.org) | "
            "[Site](https://example.org) | &nbsp; |"
        )
        counts, errors = check_catalog("\n".join(lines))
        self.assertEqual(counts, check_catalog(self.text)[0])
        self.assertCountEqual(errors, [
            f"Line {line}: missing resource {field} in column {column}"
            for line in (row + 1, row + 2)
            for column, field in ((1, "name"), (2, "author"), (4, "description"))
        ])

    def test_project_links_need_visible_labels_in_both_address_forms(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        lines[row] = "| A | Team | [<!-- Code -->](https://example.org) | Demo |"
        lines[row + 1] = "| B | Team | 见说明 | See [ ](https://example.org) |"
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(errors, [
            f"Line {row + 1}: expected a project or source link in column 3",
            f"Line {row + 2}: expected a project or source link in column 4",
        ])

    def test_only_complete_markdown_entities_can_hide_resource_text(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        lines[row] = "| A | &#32; | [**<!-- hidden -->**](https://example.org) | &#x20; |"
        lines[row + 1] = "| B | &nbsp | [`&nbsp;`](https://example.org) | &#32 |"
        _, errors = check_catalog("\n".join(lines))
        self.assertCountEqual(errors, [
            f"Line {row + 1}: missing resource author in column 2",
            f"Line {row + 1}: expected a project or source link in column 3",
            f"Line {row + 1}: missing resource description in column 4",
        ])

    def test_resource_fields_accept_code_labels_and_adjacent_comments(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        lines[row] = (
            "| `Demo` | [Team](https://example.org) <!-- note --> | "
            "[`API`](https://example.org) | `sensor.read()` |"
        )
        lines[row + 1] = (
            "| Reader | A | 见说明 | [<!-- note --> Guide](https://example.org) |"
        )
        self.assertEqual(check_catalog("\n".join(lines))[1], [])

    def test_description_links_cannot_replace_the_project_link(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        expected = check_catalog(self.text)[0]
        for address in (
            "",
            "`[Source](https://example.com)`",
            "![Logo](https://example.com/icon.png)",
            "[](https://example.com)",
            "[[Guide](guide.md)](https://example.com)",
            r"\[Sample](https://example.com)",
            "[Broken](https:///project)",
            "[Broken](https://[invalid)",
            "<!-- [Source](https://example.com) -->",
        ):
            with self.subTest(address=address):
                lines[row] = f"| Demo | Team | {address} | [Article](https://example.com) |"
                counts, errors = check_catalog("\n".join(lines))
                self.assertEqual(counts, expected)
                self.assertEqual(errors, [
                    f"Line {row + 1}: expected a project or source link in column 3"
                ])

    def test_comments_beside_names_and_description_pointers(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        lines[row] = "| Demo | Team | 见说明 <!-- old --> | [Guide](https://example.com) |"
        self.assertEqual(check_catalog("\n".join(lines))[1], [])
        lines[row] = "| Demo | Team | 见说明 | <!-- [Guide](https://example.com) --> |"
        lines[row + 1] = "| **Demo** <!-- v2 --> | Team | [Code](https://example.org) | More |"
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(len(errors), 2)
        self.assertIn(f"Line {row + 1}: expected a project or source link in column 4", errors)
        self.assertTrue(any(f"Line {row + 2}: duplicate resource name" in e for e in errors))

    def test_inline_code_does_not_register_a_duplicate_repository(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        lines[row] = "| A | Team | [Code](https://github.com/Team/Robot) | Demo |"
        lines[row + 1] = (
            "| B | Team | [`Site`](HTTP://example.com) "
            "``[Sample](https://github.com/Team/Robot)`` | Demo |"
        )
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(errors, [])

    def test_titled_project_links_are_checked_for_duplicates(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        lines[row] = '| A | Team | [Code](<https://github.com/Team/Bot> "Repo") | Demo |'
        lines[row + 1] = "| B | Team | [Code]( https://github.com/team/bot.git 'Repo' ) | Demo |"
        lines[row + 2] = "| C | Team | 见说明 | [Manual](https://example.org/Guide(v2) (PDF)) |"
        _, errors = check_catalog("\n".join(lines))
        self.assertEqual(errors, [
            f"Line {row + 2}: duplicate GitHub repository team/bot (first on line {row + 1})"
        ])

    def test_malformed_titles_and_unbalanced_addresses_are_not_project_links(self):
        lines = self.text.splitlines()
        row = next(i for i, line in enumerate(lines) if line.startswith("| **LeLab**"))
        for link in (
            '[Code](https://example.org "unfinished)',
            "[Code](<https://example.org)",
            "[Code](<https://example .org>)",
            "[Code](https://example.org/Guide(v2)",
            '[Code](https://example.org "first" "second")',
        ):
            with self.subTest(link=link):
                lines[row] = f"| A | Team | {link} | Demo |"
                _, errors = check_catalog("\n".join(lines))
                self.assertEqual(errors, [
                    f"Line {row + 1}: expected a project or source link in column 3"
                ])

    def test_duplicate_names_and_bad_columns_are_reported(self):
        row = next(
            line for line in self.text.splitlines() if line.startswith("| **LeLab**")
        )
        _, errors = check_catalog(self.text.replace(row, row + "\n" + row))
        self.assertTrue(any("duplicate resource name" in error for error in errors))
        _, errors = check_catalog(
            self.text.replace(row, row[:-1] + " extra | column |")
        )
        self.assertTrue(any("four resource columns" in error for error in errors))


    def test_duplicate_repository_under_different_names(self):
        first = "| **Fixture A** | Team | [Code](https://github.com/Team/Robot.git) | A |"
        badge = "![Source](https://example.com/badge.svg)"
        second = f"| **Fixture B** | Team | [{badge}](https://github.com/team/robot/?x=1#docs) | B |"
        rows = first + "\n" + second + "\n"
        _, errors = check_catalog(self.text.replace("| **LeLab**", rows + "| **LeLab**", 1))
        duplicates = [e for e in errors if "duplicate GitHub repository" in e]
        self.assertEqual(len(duplicates), 1)
        self.assertIn("team/robot (first on line", duplicates[0])

    def test_repository_subpaths_and_related_links_are_not_duplicates(self):
        root = "https://github.com/Team/Robot"
        rows = (
            f"| **Fixture A** | Team | [Code]({root}) | A |\n"
            f"| **Fixture B** | Team | [SDK]({root}/tree/main/sdk) | [Related]({root}) |\n"
        )
        _, errors = check_catalog(self.text.replace("| **LeLab**", rows + "| **LeLab**", 1))
        self.assertFalse(any("duplicate GitHub repository" in e for e in errors))

    def test_real_documentation_links_pass(self):
        self.assertEqual(check_documentation_links(ROOT), [])

    def test_comments_neither_define_anchors_nor_create_guide_links(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "[Guide](guide.md#draft) [Public](guide.md#public)\n", encoding="utf-8"
            )
            (root / "guide.md").write_text(
                '<!--\n<a id="draft"></a>\n[Sample](absent.md)\n-->\n'
                '~~~html\n<!--\n~~~\n<a id="public"></a>\n'
                "See <!-- [Draft](old.md) --> [Public](missing.md)\n"
                "`<!--` [Visible](visible.md) `-->`\n"
                r"\<!-- [Escaped](escaped.md) -->" "\n"
                "<!-- unfinished draft\n[Sample](unpublished.md)\n",
                encoding="utf-8",
            )
            self.assertCountEqual(check_documentation_links(root), [
                "README.md:1: missing explicit anchor in guide.md#draft",
                "guide.md:9: missing Markdown target missing.md",
                "guide.md:10: missing Markdown target visible.md",
                "guide.md:11: missing Markdown target escaped.md",
            ])

    def test_guide_links_with_titles_spaces_and_parentheses(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                '[Good](<Quick Start.md#intro> "Read (here)")\n'
                '[Good]( Guide(v2).md?plain=1#intro )\n'
                r'[Good](Guide\(v2\).md "Say \"hi\"")' "\n"
                '[Broken](<Quick Start.md#lost>) [Also broken](absent.md "Read me")\n'
                "[Missing](Guide(v3).md 'Read me')\n"
                "[Bad anchor](Guide(v2).md#lost (Read me))\n"
                '[External](https://example.org/a.md "See [example](unused.md)")\n'
                r"[A \] B](Guide(v2(a(b))).md)" "\n"
                "[[Guide](inner.md)](outer.md) [](empty-label.md)\n",
                encoding="utf-8",
            )
            for name in ("Quick Start.md", "Guide(v2).md"):
                (root / name).write_text('<a id="intro"></a>', encoding="utf-8")
            self.assertEqual(check_documentation_links(root), [
                "README.md:4: missing explicit anchor in Quick Start.md#lost",
                "README.md:4: missing Markdown target absent.md",
                "README.md:5: missing Markdown target Guide(v3).md",
                "README.md:6: missing explicit anchor in Guide(v2).md#lost",
                "README.md:8: missing Markdown target Guide(v2(a(b))).md",
                "README.md:9: missing Markdown target inner.md",
                "README.md:9: missing Markdown target empty-label.md",
            ])

    def test_markdown_paths_must_match_the_repository_case(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "README.md").write_text(
                "[Folder](Docs/guide.md#start)\n"
                "[File](docs/Guide.md?plain=1#start)\n"
                "[Extension](docs/guide.MD)\n"
                "[Correct](./docs/guide.md#start)\n",
                encoding="utf-8",
            )
            (root / "docs/guide.md").write_text(
                '<a id="start"></a>\n[Back](../readme.md)\n', encoding="utf-8"
            )
            self.assertCountEqual(check_documentation_links(root), [
                "README.md:1: Markdown path case mismatch in Docs/guide.md#start "
                "(repository path docs/guide.md)",
                "README.md:2: Markdown path case mismatch in docs/Guide.md?plain=1#start "
                "(repository path docs/guide.md)",
                "README.md:3: Markdown path case mismatch in docs/guide.MD "
                "(repository path docs/guide.md)",
                "docs/guide.md:2: Markdown path case mismatch in ../readme.md "
                "(repository path README.md)",
            ])

    def test_markdown_paths_keep_encoded_names_and_relative_navigation(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/examples").mkdir(parents=True)
            (root / "README.md").write_text(
                "[Guide](docs/examples/Quick%20Start.MD?plain=1#intro)\n",
                encoding="utf-8",
            )
            (root / "docs/examples/Quick Start.MD").write_text(
                '<a id="intro"></a>\n[Home](../../README.md)\n[Here](#intro)\n'
                '[Broken](../../absent.md)\n',
                encoding="utf-8",
            )
            self.assertEqual(check_documentation_links(root), [
                "docs/examples/Quick Start.MD:4: missing Markdown target ../../absent.md",
            ])

    def test_repository_root_links_follow_the_same_path_and_anchor_checks(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "README.md").write_text('<a id="home"></a>', encoding="utf-8")
            (root / "docs/guide.md").write_text(
                '[Home](/README.md#home)\n[Wrong case](/readme.md)\n'
                '[Missing](/docs/absent.md)\n[Bad anchor](/README.md#lost)\n'
                '[External](//example.com/missing.md)\n',
                encoding="utf-8",
            )
            self.assertEqual(check_documentation_links(root), [
                "docs/guide.md:2: Markdown path case mismatch in /readme.md "
                "(repository path README.md)",
                "docs/guide.md:3: missing Markdown target /docs/absent.md",
                "docs/guide.md:4: missing explicit anchor in /README.md#lost",
            ])

    def test_duplicate_guide_anchor_reports_both_lines_once_per_definition(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "README.md").write_text(
                "[Guide](docs/guide.md#start) [Again](docs/guide.md#start)\n",
                encoding="utf-8",
            )
            (root / "docs/guide.md").write_text(
                '<a id="start"></a>\n## First\n\n'
                '<a id="start"></a>\n## Second\n\n'
                '<a id="start"></a>\n## Third\n',
                encoding="utf-8",
            )
            self.assertEqual(check_documentation_links(root), [
                "docs/guide.md:4: duplicate explicit anchor #start (first on line 1)",
                "docs/guide.md:7: duplicate explicit anchor #start (first on line 1)",
            ])

    def test_anchor_scope_excludes_other_documents_and_code_samples(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "README.md").write_text(
                '<a id="start"></a>\n[Guide](docs/guide.md#start)\n', encoding="utf-8"
            )
            (root / "docs/guide.md").write_text(
                '<a id="start"></a>\n[Back](#start) [Home](../README.md#start)\n'
                'Example: `<a id="start"></a>`\n'
                '~~~html\n<a id="start"></a>\n~~~\n',
                encoding="utf-8",
            )
            self.assertEqual(check_documentation_links(root), [])

    def test_code_samples_neither_define_anchors_nor_create_links(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "[Example](guide.md#example) [Hidden](guide.md#hidden)\n"
                "[Real](guide.md#real)\n",
                encoding="utf-8",
            )
            (root / "guide.md").write_text(
                'Use `<a id="example"></a>` before a heading.\n'
                '   ~~~markdown\n<a id="hidden"></a>\n```\n[Sample](absent.md)\n'
                '   ~~~~\n<a id="real"></a>\n'
                '`[Sample](absent.md)` and [Real](missing.md)\n'
                r'\` [Visible](visible.md) \`',
                encoding="utf-8",
            )
            self.assertCountEqual(
                check_documentation_links(root),
                [
                    "README.md:1: missing explicit anchor in guide.md#example",
                    "README.md:1: missing explicit anchor in guide.md#hidden",
                    "guide.md:8: missing Markdown target missing.md",
                    "guide.md:9: missing Markdown target visible.md",
                ],
            )

    def test_relative_markdown_targets_and_anchors_are_checked(self):
        with TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / "docs").mkdir()
            (root / "README.md").write_text(
                '<a id="start"></a>\n[Guide](docs/guide.md#missing)\n'
                '[Missing](docs/missing.md)\n[External](https://example.com/page.md)\n',
                encoding="utf-8",
            )
            (root / "docs/guide.md").write_text(
                '[Home](../README.md#start)\n', encoding="utf-8"
            )
            self.assertEqual(
                check_documentation_links(root),
                [
                    "README.md:2: missing explicit anchor in docs/guide.md#missing",
                    "README.md:3: missing Markdown target docs/missing.md",
                ],
            )

    def test_query_strings_and_same_page_links_in_guides(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "README.md").write_text('<a id="start"></a>', encoding="utf-8")
            (root / "docs/guide.md").write_text(
                '[Good](../README.md?plain=1#start)\n[Local](#gone)\n'
                '[Bad](../README.md?plain=1#lost)\n[Absent](missing.md?raw=1)\n'
                '[External](https://example.com/file.md?x=1#intro)\n',
                encoding="utf-8",
            )
            self.assertEqual(check_documentation_links(root), [
                "docs/guide.md:2: missing explicit anchor in #gone",
                "docs/guide.md:3: missing explicit anchor in ../README.md?plain=1#lost",
                "docs/guide.md:4: missing Markdown target missing.md?raw=1",
            ])

    def test_official_source_can_appear_in_description(self):
        row = "| **Fixture** | Example | 见说明 | [Source](https://example.com) |"
        text = self.text.replace("| **LeLab**", row + "\n| **LeLab**", 1)
        _, errors = check_catalog(text)
        self.assertFalse(any("expected a project or source link" in error for error in errors))
        example = row.replace("[Source](https://example.com)", "`[Source](https://example.com)`")
        _, errors = check_catalog(text.replace(row, example))
        self.assertTrue(any("expected a project or source link in column 4" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
