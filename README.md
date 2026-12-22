# Reddit Neographical Unicode Registry (RNUR)

RNUR stores Private Use Area allocation records in two CSV sheets:

- `data/set1_master.csv` — Set 1 allocations and reserved/open ranges.
- `data/set2_sandbox.csv` — Set 2 isolated allocations and open sandbox
  ranges.

An allocation is identified by `(Set_Number, Start_Code_Point,
End_Code_Point)`. The CSV records also contain a script/project name, owner,
status, description, and (for Set 1) flags. These files are registry data,
not a Unicode font, encoder, shaping engine, or allocation service.

Set 10 (S10) is documented separately in `S10/Roadmap/` and `UNIDATA/S10/`; it has no
CSV sheet. S10 mirrors Kreative Software Private Use Area (KSPUA) allocations
as independent `(10, C)` coordinates, preserving the original KSPUA code
points, names, mappings, and notes without merging them into Set 1, UCSUR, or
SPUCE.

## Validate the local sheets

Requirements: Python 3; only the standard library is used.

```powershell
py tools/validator.py
```

With no arguments, the validator scans both CSV files, parses the set and
hexadecimal ranges, and reports malformed rows and overlapping ranges within
the same set. It skips rows marked `Waiting for Submissions`,
`Provisional Allocation / Open for Submission`, or
`Permanent Allocation / Open for Submission`. It then verifies the
Set 1 → Set 2 migration invariants: the nine SPUCE-supplied allocations
represented in RNUR Set 1 covering
`U+EE00–U+EFFF` exactly, the six RNUR relocations into Set 2 starting at
`U+E820`, the unchanged ConstantScript block at `U+E000–U+E81F`, the removal of
the former `???` provisional reservations, the relocation of the `Placeholder`
allocation from Set 1 `U+F5C0–U+F71F` to Set 2 `U+E9A0–U+EAFF` and the
three-range subdivision of the vacated Set 1 interval, the complete red-square
SPUCE block map, all seven ordered relocations including `Placeholder`, the
Set 2-to-embassy mirror table, Pogi's provisional allocation at
`U+F700–U+F76F` (112 codepoints) and its permanent embassy mirror at
`U+F9420–U+F948F`, with agreement between the CSVs,
`UNIDATA/*/Blocks.txt`, the roadmaps, and `core/SPECIFICATION.md`.
Any RNUR Set 1 script registered in `???` territory is a provisional lease
subject to Set 2 eviction on an upstream collision; the permanent RNUR embassy
ranges `U+F9000–U+F9FFF` and `U+FB000–U+FBFFF` are not `???` territory.

To check a proposed range against one local set (use a range you believe is
still open, such as the RNUR embassy space):

```powershell
py tools/validator.py 1 U+F9080 U+F908F
py tools/validator.py 2 U+EB00 U+EBFF
```

The command accepts set 1 or 2, start, and end; it reports overlap but does
not reserve or write an allocation. It does not query upstream registries,
build fonts, or perform an eviction/migration.

## Migration regression tests

The repository ships regression tests for the SPUCE-supplied allocations
represented in RNUR Set 1, the six Set 2
relocations, the permanent-space handling of the former `???` ranges, the
`Placeholder` relocation into Set 2, and the internal consistency of the S10
KSPUA documentation and Unicode-style data:

```powershell
py -m unittest discover -s tests -v
```

## Status and limits

The repository contains registry snapshots, specifications/roadmaps, issue
templates, and a validator. Allocation and eviction language in the data
describes policy; `tools/validator.py` only performs local range checks and
does not implement automatic relocation or rewrite font metrics. The GitHub
Actions workflow contains its own inline overlap check over the two CSV files;
it is separate from the Python validator and is not an upstream-collision
service. Neither check reads S10 files; S10 documentation/data consistency is
covered by `tests/test_s10.py`, which the workflow runs through unittest
discovery.

Before proposing a range, inspect both CSVs and the relevant roadmap under
`S1/` or `S2/`. The validator only checks local overlaps; it cannot establish
that a PUA range is available under UCSUR, SPUCE, or another upstream
authority.

## Repository map

- `data/` — Set 1 and Set 2 CSV snapshots.
- `S1/`, `S2/` — set-specific roadmaps and supporting documents.
- `S10/Roadmap/` — Set 10 KSPUA master index/full character inventory and BMP/SPUA-A
  roadmaps.
- `core/` — registry specifications.
- `UNIDATA/` — mirrored Unicode data and provenance, including `UNIDATA/S10/`.
- `tools/validator.py` — command-line collision, format, and migration check.
- `tests/test_migration.py` — regression tests for the Set 1 → Set 2 migration.
- `tests/test_s10.py` — regression tests for S10 documentation/data consistency.
- `.github/workflows/registry_check.yml` — push/pull-request matrix check.

The authoritative review process and status definitions are documented in
`core/specification.md` and the set roadmaps.
