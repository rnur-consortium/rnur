# UNIDATA/S10

This directory contains the RNUR Set 10 (S10) Unicode-style data files for
**Kreative Software Private Use Area (KSPUA)** assignments. S10 is an
independent registry layer. A KSPUA character at original code point `C` is
addressed as **`(10, C)`**; the code point itself is never renumbered.

KSPUA is not merged into RNUR Set 1, UCSUR, or SPUCE. Where another registry
names the same scalar value, both records remain distinct.

## Scope

| 🟣 Allocation | Original KSPUA range | Assigned characters | Unassigned positions |
| :--- | :--- | ---: | ---: |
| 🟣 Kreative Software Private Use-F6 | `U+F600–U+F61F` | 32 | 0 |
| 🟣 Kreative Software Private Use-F7 | `U+F700–U+F7FF` | 256 | 0 |
| 🟣 Kreative Software Private Use-F8 | `U+F800–U+F89F` | 160 | 0 |
| 🟣 Kreative Software Private Use-FF0 | `U+FF000–U+FF0FF` | 224 | 32 |
| 🟣 Kreative Software Private Use-FF1 | `U+FF100–U+FF1FF` | 93 | 163 |

The source assignments page also documents `U+FFC00–U+FFCFF` (SPUA-B), but it
has no KSPUA block page in the
[Kreative Software PUA index](https://www.kreativekorp.com/charset/pua/KreativeSoftware/). SPUA-B is outside S10 scope; no
SPUA-B block, character, roadmap, or property record is created here.

## Files

- **`Blocks.txt`** — the five KSPUA allocation blocks at their actual
  boundaries. It does not register broad PUA regions as KSPUA blocks.
- **`UnicodeData.txt`** — UCD 15-field records for the 765 assigned characters,
  with source-documented categories, bidi properties, decompositions, and case
  mappings. Numeric fields are empty because the cited source documents no
  numeric values.
- **`NamesList.txt`** — current names plus source-stated former names and
  notes. Missing assignments-page data is marked explicitly.
- **`CaseFolding.txt`** — no data rows. The cited KSPUA sources publish
  `Uppercase`, `Lowercase`, and `Titlecase` properties but no case-folding
  table; those simple case mappings stay in `UnicodeData.txt` and the
  roadmaps, and no case-fold status is inferred.
- **`Sources.txt`** — source agreements and URLs for the assignments page, the
  KSPUA PUA index, the five block pages, and the character property pages.

`DerivedCoreProperties.txt`, `PropList.txt`, and `SpecialCasing.txt` are not
included because the cited KSPUA sources do not document those property
tables. Creating them would require invented data.

## Source precedence

1. **Block boundaries and assigned/unassigned status** come from the five
   dedicated KSPUA block pages and the KSPUA PUA index.
2. **Current names, general categories, combining classes, bidi classes,
   mirrored values, decompositions, and case mappings** come from individual
   KSPUA character property pages.
3. **Source notes, former names, and unification values** come from the
   [KSPUA assignments page](https://www.kreativekorp.com/miscpages/kspua.shtml).

### F8 boundary discrepancy

The assignments page heading says `U+F810–U+F89F`; the dedicated
[🟣 Kreative Software Private Use-F8 page](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F800) and the KSPUA
index say `U+F800–U+F89F`. S10 uses `U+F800–U+F89F`. The sixteen positions
`U+F800–U+F80F` are assigned and named on the block page, while their
assignments-page notes and unification values are unavailable. This is marked
as unavailable in `NamesList.txt` and the BMP roadmap; no values are invented.

### Assigned versus unassigned

A block boundary is not the same as a fully assigned repertoire. 🟣
Kreative Software Private Use-FF0 has 32 unassigned positions; 🟣 Kreative
Software Private Use-FF1 has 163. They are listed in
[`S10/Roadmap/spua-a_roadmap.md`](../../S10/Roadmap/spua-a_roadmap.md) and remain part of their
enclosing allocation blocks.

### Historical notes

Former names and `Moved to U+FFCxx` notes are preserved exactly as source
history. The `U+FFCxx` destinations are SPUA-B and are not registered in S10.

## Cross-links

- [S10 master index and full character inventory](../../S10/Roadmap/allocations.md)
- [S10 BMP roadmap](../../S10/Roadmap/bmp_pua_roadmap.md)
- [S10 SPUA-A roadmap](../../S10/Roadmap/spua-a_roadmap.md)
