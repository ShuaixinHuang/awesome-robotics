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

    def test_plain_rows_need_four_columns_and_a_source(self):
        rows = (
            "| Missing link | Team | None | Example |\n"
            "| Missing column | Team | [Source](https://example.com) |\n"
        )
        _, errors = check_catalog(self.text.replace("| **LeLab**", rows + "| **LeLab**", 1))
        self.assertTrue(any("expected a project or source link" in e for e in errors))
        self.assertTrue(any("expected four resource columns" in e for e in errors))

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
        second = "| **Fixture B** | Team | [Source](https://github.com/team/robot/?x=1#docs) | B |"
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


if __name__ == "__main__":
    unittest.main()
