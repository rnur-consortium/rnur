#!/usr/bin/env python3
"""Regression tests for RNUR Set 10 (S10) KSPUA documentation and data.

Run from the repository root:

    python -m unittest discover -s tests -v
"""
import re
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
S10_DIR = BASE_DIR / "S10" / "Roadmap"
UNIDATA_DIR = BASE_DIR / "UNIDATA" / "S10"

BLOCKS = {
    "F600": (0xF600, 0xF61F, 32, 0),
    "F700": (0xF700, 0xF7FF, 256, 0),
    "F800": (0xF800, 0xF89F, 160, 0),
    "FF000": (0xFF000, 0xFF0FF, 224, 32),
    "FF100": (0xFF100, 0xFF1FF, 93, 163),
}
BLOCK_URLS = [
    "https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F600",
    "https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F700",
    "https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F800",
    "https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/FF000",
    "https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/FF100",
]
UNASSIGNED = {
    "FF000": [
        "U+FF096–U+FF09F", "U+FF0A4–U+FF0AF", "U+FF0D6–U+FF0DF",
    ],
    "FF100": [
        "U+FF146–U+FF15F", "U+FF16C–U+FF17F", "U+FF186–U+FF19F",
        "U+FF1A2–U+FF1BF", "U+FF1C1–U+FF1DF", "U+FF1E1–U+FF1EF",
        "U+FF1F1–U+FF1FF",
    ],
}


def read(path):
    return path.read_text(encoding="utf-8")


def expanded_codes(start, end):
    return {f"{cp:X}" for cp in range(start, end + 1)}


def assigned_codes():
    codes = set()
    for start, end, _, _ in BLOCKS.values():
        codes |= expanded_codes(start, end)
    for ranges in UNASSIGNED.values():
        for item in ranges:
            first, last = item.replace("U+", "").split("–")
            codes -= expanded_codes(int(first, 16), int(last, 16))
    return codes


class S10FileInventoryTests(unittest.TestCase):
    """S10 has exactly the documented documentation and supportable data files."""

    def test_documentation_directory(self):
        actual = sorted(p.name for p in S10_DIR.iterdir() if p.is_file())
        self.assertEqual(
            actual,
            ["allocations.md", "bmp_pua_roadmap.md", "spua-a_roadmap.md"],
        )

    def test_unidata_directory(self):
        actual = sorted(p.name for p in UNIDATA_DIR.iterdir() if p.is_file())
        self.assertEqual(
            actual,
            [
                "Blocks.txt", "CaseFolding.txt", "NamesList.txt",
                "README.md", "Sources.txt", "UnicodeData.txt",
            ],
        )


class S10DocumentationTests(unittest.TestCase):
    """The master index and roadmaps describe the same source inventory."""

    def setUp(self):
        self.alloc = read(S10_DIR / "allocations.md")
        self.bmp = read(S10_DIR / "bmp_pua_roadmap.md")
        self.spua = read(S10_DIR / "spua-a_roadmap.md")

    def master_rows(self):
        rows = []
        for line in self.alloc.splitlines():
            if line.startswith("| ") and line.count("|") == 7:
                cells = [cell.strip() for cell in line.strip("|").split("|")]
                if cells[0] in {"🟣", "⚠️"} and cells[1].startswith("`U+"):
                    rows.append(cells)
        return rows

    def test_master_index_columns_and_complete_source_inventory(self):
        self.assertIn("| Marker | Start | End | Allocation | Region | Source |", self.alloc)
        rows = self.master_rows()
        self.assertEqual(len(rows), 6)
        for cells in rows:
            self.assertTrue(cells[3].startswith("🟣"), cells)
        registered = {
            (cells[1].strip("`"), cells[2].strip("`"))
            for cells in rows if cells[0] == "🟣"
        }
        expected = {
            (f"U+{start:X}", f"U+{end:X}")
            for start, end, _, _ in BLOCKS.values()
        }
        self.assertEqual(registered, expected)
        excluded = [cells for cells in rows if cells[0] == "⚠️"]
        self.assertEqual(len(excluded), 1)
        self.assertEqual(excluded[0][1:3], ["`U+FFC00`", "`U+FFCFF`"])
        self.assertIn("excluded from S10 scope", excluded[0][4])

    def test_allocations_contains_full_character_inventory(self):
        pattern = re.compile(
            r"^\| `\(10, U\+([0-9A-F]+)\)` \| .*Assigned \(`char-def`\)",
            re.M,
        )
        codes = pattern.findall(self.alloc)
        self.assertEqual(len(codes), 765)
        self.assertEqual(set(codes), assigned_codes())
        self.assertIn("Full assigned-character inventory", self.alloc)
        self.assertIn("FONT VERSION INDICATOR", self.alloc)
        self.assertIn("HORIZONTAL LINE THICKENING AT CENTER ALTERNATE", self.alloc)
        self.assertIn("WORTH STEALING", self.alloc)
        for ranges in UNASSIGNED.values():
            for item in ranges:
                first, last = item.replace("U+", "").split("–")
                self.assertIn(f"`U+{first}`", self.alloc)
                self.assertIn(f"`U+{last}`", self.alloc)
        self.assertEqual(self.alloc.count("Former name:"), 20)
        self.assertEqual(self.alloc.count("Historical destination:"), 26)

    def test_required_block_urls(self):
        for url in BLOCK_URLS:
            self.assertIn(url, self.alloc)
        for url in BLOCK_URLS[:3]:
            self.assertIn(url, self.bmp)
        for url in BLOCK_URLS[3:]:
            self.assertIn(url, self.spua)

    def test_f8_discrepancy_is_explicit(self):
        for text in (
            self.alloc, self.bmp,
            read(UNIDATA_DIR / "README.md"),
            read(UNIDATA_DIR / "Blocks.txt"),
        ):
            self.assertIn("F810", text)
            self.assertIn("F800", text)
        self.assertIn("U+F800–U+F80F", self.alloc)
        self.assertIn("U+F800–U+F80F", self.bmp)

    def test_roadmap_assigned_rows_match_data(self):
        pattern = re.compile(
            r"^\| `\(10, U\+([0-9A-F]+)\)` \| .*Assigned \(`char-def`\)",
            re.M,
        )
        bmp_codes = pattern.findall(self.bmp)
        spua_codes = pattern.findall(self.spua)
        self.assertEqual(set(bmp_codes) | set(spua_codes), assigned_codes())
        self.assertEqual(len(bmp_codes), 448)
        self.assertEqual(len(spua_codes), 317)

    def test_historical_notes_preserved(self):
        combined = self.bmp + "\n" + self.spua
        self.assertEqual(combined.count("Former name:"), 20)
        self.assertEqual(combined.count("Historical destination:"), 26)

    def test_spua_unassigned_ranges_listed(self):
        for ranges in UNASSIGNED.values():
            for item in ranges:
                first, last = item.replace("U+", "").split("–")
                self.assertIn(f"`U+{first}`", self.spua)
                self.assertIn(f"`U+{last}`", self.spua)

    def test_set10_identity_is_not_merged(self):
        for text in (self.alloc, self.bmp, self.spua):
            self.assertIn("(10, C)", text)
        flattened = {
            name: re.sub(r"\s+", " ", text)
            for name, text in (
                ("alloc", self.alloc), ("bmp", self.bmp), ("spua", self.spua),
            )
        }
        self.assertIn(
            "not merged into RNUR Set 1, UCSUR, or SPUCE", flattened["alloc"]
        )
        self.assertIn(
            "does not merge with any Set 1, UCSUR, or SPUCE", flattened["bmp"]
        )
        self.assertIn("remain separate records", flattened["spua"])


class S10UnicodeDataTests(unittest.TestCase):
    """Unicode-style files match the documentation and cited source properties."""

    def setUp(self):
        self.blocks = read(UNIDATA_DIR / "Blocks.txt")
        self.unicode_data = read(UNIDATA_DIR / "UnicodeData.txt")
        self.names = read(UNIDATA_DIR / "NamesList.txt")
        self.folding = read(UNIDATA_DIR / "CaseFolding.txt")
        self.sources = read(UNIDATA_DIR / "Sources.txt")

    def data_rows(self):
        rows = []
        for line in self.unicode_data.splitlines():
            if line and not line.startswith("#"):
                rows.append(line.split(";"))
        return rows

    def test_blocks_only_register_five_kspua_blocks(self):
        lines = [
            line for line in self.blocks.splitlines()
            if line and not line.startswith("#")
        ]
        expected = [
            "F600..F61F; Kreative Software Private Use-F6",
            "F700..F7FF; Kreative Software Private Use-F7",
            "F800..F89F; Kreative Software Private Use-F8",
            "FF000..FF0FF; Kreative Software Private Use-FF0",
            "FF100..FF1FF; Kreative Software Private Use-FF1",
        ]
        self.assertEqual(lines, expected)

    def test_unicode_data_rows_and_fields(self):
        rows = self.data_rows()
        self.assertEqual(len(rows), 765)
        self.assertEqual({row[0] for row in rows}, assigned_codes())
        self.assertTrue(all(len(row) == 15 for row in rows))
        self.assertTrue(all(row[2] and row[3] and row[4] for row in rows))
        self.assertTrue(all(row[9] in {"Y", "N"} for row in rows))

    def test_documented_simple_case_mapping_counts(self):
        rows = self.data_rows()
        self.assertEqual(sum(1 for row in rows if row[12]), 34)
        self.assertEqual(sum(1 for row in rows if row[13]), 34)
        self.assertEqual(sum(1 for row in rows if row[14]), 33)

    def test_names_list_matches_unicode_data(self):
        codes = set(re.findall(r"^([0-9A-F]{4,6})    ", self.names, re.M))
        self.assertEqual(codes, assigned_codes())
        self.assertEqual(self.names.count("Formerly:"), 20)
        self.assertIn("Not documented in the assignments page", self.names)

    def test_case_folding_has_no_data_rows(self):
        rows = [line for line in self.folding.splitlines()
                if line and not line.startswith("#")]
        self.assertEqual(rows, [])
        self.assertIn("No data rows", self.folding)
        self.assertIn("no case-fold status is inferred", read(UNIDATA_DIR / "README.md"))

    def test_sources_cover_all_primary_pages(self):
        for url in [
            "https://www.kreativekorp.com/miscpages/kspua.shtml",
            "https://www.kreativekorp.com/charset/pua/KreativeSoftware/",
            *BLOCK_URLS,
        ]:
            self.assertIn(url, self.sources)


if __name__ == "__main__":
    unittest.main()
