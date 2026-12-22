# Set 10 (S10) KSPUA Master Allocation Index

This is the master allocation index for **RNUR Set 10 (S10)**, the independent
layer that records Kreative Software Private Use Area (KSPUA) allocations.
KSPUA keeps its original identity, allocation history, code point values,
character names, mappings, and notes. It is not merged into RNUR Set 1,
UCSUR, or SPUCE.

This file is both the block-level master index and the complete assigned-character
inventory for every registered KSPUA block.

Under the RNUR coordinate model, a KSPUA character at original code point `C`
is addressed as **`(10, C)`**. The code point written in this document is the
original KSPUA code point; only the set coordinate is new.

## Master index

| Marker | Start | End | Allocation | Region | Source |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 🟣 | `U+F600` | `U+F61F` | 🟣 Kreative Software Private Use-F6 | BMP PUA | [dedicated block page](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F600) · [assignments page](https://www.kreativekorp.com/miscpages/kspua.shtml) |
| 🟣 | `U+F700` | `U+F7FF` | 🟣 Kreative Software Private Use-F7 | BMP PUA | [dedicated block page](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F700) · [assignments page](https://www.kreativekorp.com/miscpages/kspua.shtml) |
| 🟣 | `U+F800` | `U+F89F` | 🟣 Kreative Software Private Use-F8 | BMP PUA | [dedicated block page](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F800) · [assignments page](https://www.kreativekorp.com/miscpages/kspua.shtml) |
| 🟣 | `U+FF000` | `U+FF0FF` | 🟣 Kreative Software Private Use-FF0 | SPUA-A (Plane 15) | [dedicated block page](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/FF000) · [assignments page](https://www.kreativekorp.com/miscpages/kspua.shtml) |
| 🟣 | `U+FF100` | `U+FF1FF` | 🟣 Kreative Software Private Use-FF1 | SPUA-A (Plane 15) | [dedicated block page](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/FF100) · [assignments page](https://www.kreativekorp.com/miscpages/kspua.shtml) |
| ⚠️ | `U+FFC00` | `U+FFCFF` | 🟣 Source-documented U+FFC00–U+FFCFF range (no KSPUA block name published; Terminals Working Group speculative/dubious/unencodable) | SPUA-B — **excluded from S10 scope** | [assignments page](https://www.kreativekorp.com/miscpages/kspua.shtml) |

The ⚠️ row is included so the index accounts for every range documented on the
assignments page. It is not an S10 registration, has no block page in the
KSPUA index, and has no roadmap, block record, UnicodeData entry, or NamesList
entry in this repository. The source does not publish a
`Kreative Software Private Use-FFC` allocation name, so none is invented here.

### Source-count check

The [Kreative Software PUA index](https://www.kreativekorp.com/charset/pua/KreativeSoftware/) lists exactly five KSPUA
blocks in the BMP and SPUA-A; those are the five 🟣 rows registered by S10. The
[assignments page](https://www.kreativekorp.com/miscpages/kspua.shtml) documents one additional range,
`U+FFC00–U+FFCFF`, in SPUA-B. It is recorded above only as source history /
scope boundary. No SPUA-B roadmap, block record, or character data is created.

## 🟣 F8 boundary discrepancy

The supplied boundary for the F8 allocation was `U+F800`. The assignments page
headings identify `U+F810–U+F89F`, but the
[dedicated 🟣 Kreative Software Private Use-F8 page](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F800) and the
[Kreative Software PUA index](https://www.kreativekorp.com/charset/pua/KreativeSoftware/) both identify `U+F800–U+F89F`. The
dedicated block page explicitly lists `U+F800–U+F80F` as assigned characters
with names; the assignments page does not provide rows, notes, or unification
values for those sixteen positions.

S10 therefore registers the full block `U+F800–U+F89F` and documents
`U+F800–U+F80F` from the dedicated block page only. No notes or unification
values are invented for those positions.

## Cross-registry coexistence

The same scalar code point values in SPUA-A are also named by other registries,
including SPUCE records already present in `UNIDATA/S1/`. S10 does not replace,
merge, or reinterpret those records. A KSPUA assignment is `(10, C)`; an SPUCE
or other registry assignment at the same `C` remains a different coordinate.
See `UNIDATA/S10/README.md` for source precedence and data conventions.

## Roadmap and data cross-links

- [S10 BMP PUA roadmap](bmp_pua_roadmap.md) — 🟣 F6, 🟣 F7, and 🟣 F8 blocks.
- [S10 SPUA-A roadmap](spua-a_roadmap.md) — 🟣 FF0 and 🟣 FF1 blocks.
- [`UNIDATA/S10/README.md`](../../UNIDATA/S10/README.md) — supportable Unicode data files.

## Allocation-by-allocation page references

| 🟣 Allocation | Start | End | Region | Dedicated page |
| :--- | :--- | :--- | :--- | :--- |
| 🟣 Kreative Software Private Use-F6 | `U+F600` | `U+F61F` | BMP PUA | [`https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F600`](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F600) |
| 🟣 Kreative Software Private Use-F7 | `U+F700` | `U+F7FF` | BMP PUA | [`https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F700`](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F700) |
| 🟣 Kreative Software Private Use-F8 | `U+F800` | `U+F89F` | BMP PUA | [`https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F800`](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/F800) |
| 🟣 Kreative Software Private Use-FF0 | `U+FF000` | `U+FF0FF` | SPUA-A (Plane 15) | [`https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/FF000`](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/FF000) |
| 🟣 Kreative Software Private Use-FF1 | `U+FF100` | `U+FF1FF` | SPUA-A (Plane 15) | [`https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/FF100`](https://www.kreativekorp.com/charset/pua/KreativeSoftware/block/FF100) |

## Full assigned-character inventory

The tables below list every assigned character in the five registered KSPUA
blocks. Each row preserves the original KSPUA name and code point, the S10
coordinate, block-page assignment status, source notes, source unification
value, documented decomposition, and documented simple case mapping.
Unavailable assignments-page data is marked explicitly; `U+F800–U+F80F` are
named from the dedicated block page only.

`⊕` in the source unification column means `U+200D`. A `≈` value is the
source's approximate relation, not an equality claim. Decomposition values are
taken from individual KSPUA character property pages. Case mappings are limited
to uppercase, lowercase, and titlecase values documented on those pages; no
case-fold status is inferred.

| Code (S10 coordinate) | KSPUA character name | Block-page status | Source/notes | Source unification | Unicode decomposition | Documented case mapping |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 🟣 Kreative Software Private Use-F6 — `U+F600–U+F61F` | | | | | | |
| `(10, U+F600)` | KREATIVE ERIN LOGO | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F601)` | ISOMETRIC GRID | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F602)` | ISOMETRIC WHITE CUBE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F603)` | ISOMETRIC STACK OF CUBES | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F604)` | ISOMETRIC SHADED CUBE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F605)` | ISOMETRIC BLACK CUBE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F606)` | ISOMETRIC COORDINATE AXES | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F607)` | DOGCOW | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F608)` | LEFT SIMPLE WINDOW DECORATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F609)` | RIGHT SIMPLE WINDOW DECORATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F60A)` | LEFT FANCY WINDOW DECORATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F60B)` | RIGHT FANCY WINDOW DECORATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F60C)` | INVERSE LEFT SIMPLE WINDOW DECORATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F60D)` | INVERSE RIGHT SIMPLE WINDOW DECORATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F60E)` | INVERSE LEFT FANCY WINDOW DECORATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F60F)` | INVERSE RIGHT FANCY WINDOW DECORATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F610)` | LATIN CAPITAL LETTER TT | Assigned (`char-def`) | — | U+0054⊕0054 | <compat> 0054 0054 | lowercase U+F611 |
| `(10, U+F611)` | LATIN SMALL LETTER TT | Assigned (`char-def`) | — | U+0074⊕0074 | <compat> 0074 0074 | uppercase U+F610 |
| `(10, U+F612)` | DIE FACE-0 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F613)` | DIE FACE-7 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F614)` | DIE FACE-8 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F615)` | DIE FACE-9 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F616)` | BLACK FIRST QUARTER MOON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F617)` | BLACK LAST QUARTER MOON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F618)` | STICK FIGURE | Assigned (`char-def`) | — | U+1FBC5 | — | — |
| `(10, U+F619)` | STICK FIGURE WITH DRESS | Assigned (`char-def`) | — | U+1FBC9 | — | — |
| `(10, U+F61A)` | SIX-POINTED STAR SURROUNDED BY FIVE SIX-POINTED STARS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F61B)` | THREE BALLOONS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F61C)` | CLOUD WITH LIGHTNING | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F61D)` | THREE APPLES | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F61E)` | THREE DIAMONDS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F61F)` | THREE BUTTERFLIES | Assigned (`char-def`) | — | — | — | — |
| 🟣 Kreative Software Private Use-F7 — `U+F700–U+F7FF` | | | | | | |
| `(10, U+F700)` | LATIN CAPITAL LETTER K WITH TILDE | Assigned (`char-def`) | Sabine 0x2BA | U+004B+0303 | 004B 0303 | lowercase U+F701 |
| `(10, U+F701)` | LATIN SMALL LETTER K WITH TILDE | Assigned (`char-def`) | Sabine 0x2BB | U+006B+0303 | 006B 0303 | uppercase U+F700; titlecase U+F700 |
| `(10, U+F702)` | LATIN CAPITAL LETTER LL | Assigned (`char-def`) | Sabine 0x296 | U+004C⊕004C | <compat> 004C 004C | lowercase U+F703; titlecase U+F70C |
| `(10, U+F703)` | LATIN SMALL LETTER LL | Assigned (`char-def`) | Sabine 0x297 | U+006C⊕006C | <compat> 006C 006C | uppercase U+F702; titlecase U+F70C |
| `(10, U+F704)` | LATIN CAPITAL LETTER M WITH TILDE | Assigned (`char-def`) | — | U+004D+0303 | 004D 0303 | lowercase U+F705 |
| `(10, U+F705)` | LATIN SMALL LETTER M WITH TILDE | Assigned (`char-def`) | — | U+006D+0303 | 006D 0303 | uppercase U+F704; titlecase U+F704 |
| `(10, U+F706)` | LATIN CAPITAL LETTER CH | Assigned (`char-def`) | — | U+0043⊕0048 | <compat> 0043 0048 | lowercase U+F707; titlecase U+F70D |
| `(10, U+F707)` | LATIN SMALL LETTER CH | Assigned (`char-def`) | — | U+0063⊕0068 | <compat> 0063 0068 | uppercase U+F706; titlecase U+F70D |
| `(10, U+F708)` | LATIN CAPITAL LETTER SH | Assigned (`char-def`) | — | U+0053⊕0048 | <compat> 0053 0048 | lowercase U+F709; titlecase U+F70E |
| `(10, U+F709)` | LATIN SMALL LETTER SH | Assigned (`char-def`) | — | U+0073⊕0068 | <compat> 0073 0068 | uppercase U+F708; titlecase U+F70E |
| `(10, U+F70A)` | LATIN CAPITAL LETTER TH | Assigned (`char-def`) | — | U+0054⊕0048 | <compat> 0054 0048 | lowercase U+F70B; titlecase U+F70F |
| `(10, U+F70B)` | LATIN SMALL LETTER TH | Assigned (`char-def`) | — | U+0074⊕0068 | <compat> 0074 0068 | uppercase U+F70A; titlecase U+F70F |
| `(10, U+F70C)` | LATIN CAPITAL LETTER L WITH SMALL LETTER L | Assigned (`char-def`) | — | U+004C⊕006C | <compat> 004C 006C | uppercase U+F702; lowercase U+F703 |
| `(10, U+F70D)` | LATIN CAPITAL LETTER C WITH SMALL LETTER H | Assigned (`char-def`) | — | U+0043⊕0068 | <compat> 0043 0068 | uppercase U+F706; lowercase U+F707 |
| `(10, U+F70E)` | LATIN CAPITAL LETTER S WITH SMALL LETTER H | Assigned (`char-def`) | — | U+0053⊕0068 | <compat> 0053 0068 | uppercase U+F708; lowercase U+F709 |
| `(10, U+F70F)` | LATIN CAPITAL LETTER T WITH SMALL LETTER H | Assigned (`char-def`) | — | U+0054⊕0068 | <compat> 0054 0068 | uppercase U+F70A; lowercase U+F70B |
| `(10, U+F710)` | KREATIVE OPERATING SYSTEM LOGO | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F711)` | KREATIVE KORPORATION LOGO | Assigned (`char-def`) | Sabine 0x130 | — | — | — |
| `(10, U+F712)` | KREATIVE ENTERTAINMENT LOGO | Assigned (`char-def`) | Sabine 0x2BD | — | — | — |
| `(10, U+F713)` | KREATIVE SOFTWARE LOGO | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F714)` | KREATIVE GAMMASOFT LOGO | Assigned (`char-def`) | Sabine 0x2BC | — | — | — |
| `(10, U+F715)` | CHECKERBOARD | Assigned (`char-def`) | Apple II 0xFF<br>Sabine 0x09F | U+2427 | — | — |
| `(10, U+F716)` | GREEK CAPITAL LETTER EI | Assigned (`char-def`) | Family Guy S2E19 | — | — | lowercase U+F816 |
| `(10, U+F717)` | GREEK CAPITAL LETTER PHELTA | Assigned (`char-def`) | Family Guy S2E19 | — | — | lowercase U+F817 |
| `(10, U+F718)` | GREEK CAPITAL LETTER THI | Assigned (`char-def`) | Family Guy S2E19<br>Friends S7E20 | — | — | lowercase U+F818 |
| `(10, U+F719)` | GREEK CAPITAL LETTER MAGNUM | Assigned (`char-def`) | Boy Meets World S5E04 | — | — | lowercase U+F819 |
| `(10, U+F71A)` | GREEK CAPITAL LETTER MEGA | Assigned (`char-def`) | Friends S7E20 | — | — | lowercase U+F81A |
| `(10, U+F71B)` | GREEK CAPITAL LETTER TAMPON | Assigned (`char-def`) | Friends S7E20 | — | — | lowercase U+F81B |
| `(10, U+F71C)` | LATIN SMALL LETTER G WITH SWISHY TAIL | Assigned (`char-def`) | Sabine 0x3C6 | ≈ U+0067 | — | — |
| `(10, U+F71D)` | LATIN SMALL LETTER J WITH SWISHY TAIL | Assigned (`char-def`) | Sabine 0x3C8 | ≈ U+006A | — | — |
| `(10, U+F71E)` | LATIN SMALL LETTER S WITH SWISHY TAIL | Assigned (`char-def`) | Sabine 0x3C7 | ≈ U+0073 | — | — |
| `(10, U+F71F)` | LATIN SMALL LETTER Y WITH SWISHY TAIL | Assigned (`char-def`) | Sabine 0x3C5 | ≈ U+0079 | — | — |
| `(10, U+F720)` | VULGAR FRACTION ONE SEVENTH | Assigned (`char-def`) | Sabine 0x213 | U+2150 | <fraction> 0031 2044 0037 | — |
| `(10, U+F721)` | VULGAR FRACTION TWO SEVENTHS | Assigned (`char-def`) | Sabine 0x214 | U+00B2⊕2044⊕2087 | <fraction> 0032 2044 0037 | — |
| `(10, U+F722)` | VULGAR FRACTION THREE SEVENTHS | Assigned (`char-def`) | Sabine 0x215 | U+00B3⊕2044⊕2087 | <fraction> 0033 2044 0037 | — |
| `(10, U+F723)` | VULGAR FRACTION FOUR SEVENTHS | Assigned (`char-def`) | Sabine 0x216 | U+2074⊕2044⊕2087 | <fraction> 0034 2044 0037 | — |
| `(10, U+F724)` | VULGAR FRACTION FIVE SEVENTHS | Assigned (`char-def`) | Sabine 0x217 | U+2075⊕2044⊕2087 | <fraction> 0035 2044 0037 | — |
| `(10, U+F725)` | VULGAR FRACTION SIX SEVENTHS | Assigned (`char-def`) | Sabine 0x218 | U+2076⊕2044⊕2087 | <fraction> 0036 2044 0037 | — |
| `(10, U+F726)` | VULGAR FRACTION ONE NINTH | Assigned (`char-def`) | Sabine 0x219 | U+2151 | <fraction> 0031 2044 0039 | — |
| `(10, U+F727)` | VULGAR FRACTION TWO NINTHS | Assigned (`char-def`) | Sabine 0x21A | U+00B2⊕2044⊕2089 | <fraction> 0032 2044 0039 | — |
| `(10, U+F728)` | VULGAR FRACTION FOUR NINTHS | Assigned (`char-def`) | Sabine 0x21B | U+2074⊕2044⊕2089 | <fraction> 0034 2044 0039 | — |
| `(10, U+F729)` | VULGAR FRACTION FIVE NINTHS | Assigned (`char-def`) | Sabine 0x21C | U+2075⊕2044⊕2089 | <fraction> 0035 2044 0039 | — |
| `(10, U+F72A)` | VULGAR FRACTION SEVEN NINTHS | Assigned (`char-def`) | Sabine 0x21D | U+2077⊕2044⊕2089 | <fraction> 0037 2044 0039 | — |
| `(10, U+F72B)` | VULGAR FRACTION EIGHT NINTHS | Assigned (`char-def`) | Sabine 0x21E | U+2078⊕2044⊕2089 | <fraction> 0038 2044 0039 | — |
| `(10, U+F72C)` | VULGAR FRACTION ONE TENTH | Assigned (`char-def`) | Sabine 0x20F | U+2152 | <fraction> 0031 2044 0031 0030 | — |
| `(10, U+F72D)` | VULGAR FRACTION THREE TENTHS | Assigned (`char-def`) | Sabine 0x210 | U+00B3⊕2044⊕2081⊕2080 | <fraction> 0033 2044 0031 0030 | — |
| `(10, U+F72E)` | VULGAR FRACTION SEVEN TENTHS | Assigned (`char-def`) | Sabine 0x211 | U+2077⊕2044⊕2081⊕2080 | <fraction> 0037 2044 0031 0030 | — |
| `(10, U+F72F)` | VULGAR FRACTION NINE TENTHS | Assigned (`char-def`) | Sabine 0x212 | U+2079⊕2044⊕2081⊕2080 | <fraction> 0039 2044 0031 0030 | — |
| `(10, U+F730)` | LATIN SIGN ET | Assigned (`char-def`) | Sabine 0x2DF | ≈ U+0026 | — | — |
| `(10, U+F731)` | LATIN LETTER SMALL CAPITAL A | Assigned (`char-def`) | Sabine 0x2A0 | U+1D00 | — | — |
| `(10, U+F732)` | LATIN LETTER SMALL CAPITAL B | Assigned (`char-def`) | Sabine 0x2A1 | U+0299 | — | — |
| `(10, U+F733)` | LATIN LETTER SMALL CAPITAL C | Assigned (`char-def`) | Sabine 0x2A2 | U+1D04 | — | — |
| `(10, U+F734)` | LATIN LETTER SMALL CAPITAL D | Assigned (`char-def`) | Sabine 0x2A3 | U+1D05 | — | — |
| `(10, U+F735)` | LATIN LETTER SMALL CAPITAL E | Assigned (`char-def`) | Sabine 0x2A4 | U+1D07 | — | — |
| `(10, U+F736)` | LATIN LETTER SMALL CAPITAL F | Assigned (`char-def`) | Sabine 0x2A5 | U+A730 | — | — |
| `(10, U+F737)` | LATIN LETTER SMALL CAPITAL G | Assigned (`char-def`) | Sabine 0x2A6 | U+0262 | — | — |
| `(10, U+F738)` | LATIN LETTER SMALL CAPITAL H | Assigned (`char-def`) | Sabine 0x2A7 | U+029C | — | — |
| `(10, U+F739)` | LATIN LETTER SMALL CAPITAL I | Assigned (`char-def`) | Sabine 0x2A8 | U+026A | — | — |
| `(10, U+F73A)` | LATIN LETTER SMALL CAPITAL J | Assigned (`char-def`) | Sabine 0x2A9 | U+1D0A | — | — |
| `(10, U+F73B)` | LATIN LETTER SMALL CAPITAL K | Assigned (`char-def`) | Sabine 0x2AA | U+1D0B | — | — |
| `(10, U+F73C)` | LATIN LETTER SMALL CAPITAL L | Assigned (`char-def`) | Sabine 0x2AB | U+029F | — | — |
| `(10, U+F73D)` | LATIN LETTER SMALL CAPITAL M | Assigned (`char-def`) | Sabine 0x2AC | U+1D0D | — | — |
| `(10, U+F73E)` | LATIN LETTER SMALL CAPITAL N | Assigned (`char-def`) | Sabine 0x2AD | U+0274 | — | — |
| `(10, U+F73F)` | LATIN LETTER SMALL CAPITAL O | Assigned (`char-def`) | Sabine 0x2AE | U+1D0F | — | — |
| `(10, U+F740)` | LATIN LETTER SMALL CAPITAL P | Assigned (`char-def`) | Sabine 0x2AF | U+1D18 | — | — |
| `(10, U+F741)` | LATIN LETTER SMALL CAPITAL Q | Assigned (`char-def`) | Sabine 0x2B0 | U+A7AF | — | — |
| `(10, U+F742)` | LATIN LETTER SMALL CAPITAL R | Assigned (`char-def`) | Sabine 0x2B1 | U+0280 | — | — |
| `(10, U+F743)` | LATIN LETTER SMALL CAPITAL S | Assigned (`char-def`) | Sabine 0x2B2 | U+A731 | — | — |
| `(10, U+F744)` | LATIN LETTER SMALL CAPITAL T | Assigned (`char-def`) | Sabine 0x2B3 | U+1D1B | — | — |
| `(10, U+F745)` | LATIN LETTER SMALL CAPITAL U | Assigned (`char-def`) | Sabine 0x2B4 | U+1D1C | — | — |
| `(10, U+F746)` | LATIN LETTER SMALL CAPITAL V | Assigned (`char-def`) | Sabine 0x2B5 | U+1D20 | — | — |
| `(10, U+F747)` | LATIN LETTER SMALL CAPITAL W | Assigned (`char-def`) | Sabine 0x2B6 | U+1D21 | — | — |
| `(10, U+F748)` | LATIN LETTER SMALL CAPITAL X | Assigned (`char-def`) | Sabine 0x2B7 | — | — | — |
| `(10, U+F749)` | LATIN LETTER SMALL CAPITAL Y | Assigned (`char-def`) | Sabine 0x2B8 | U+028F | — | — |
| `(10, U+F74A)` | LATIN LETTER SMALL CAPITAL Z | Assigned (`char-def`) | Sabine 0x2B9 | U+1D22 | — | — |
| `(10, U+F74B)` | LATIN LETTER SMALL CAPITAL A WITH RING | Assigned (`char-def`) | — | U+1D00+030A | F731 030A | — |
| `(10, U+F74C)` | LATIN LETTER SMALL CAPITAL K WITH TILDE | Assigned (`char-def`) | — | U+1D0B+0303 | F73B 0303 | — |
| `(10, U+F74D)` | LATIN LETTER SMALL CAPITAL N WITH TILDE | Assigned (`char-def`) | — | U+0274+0303 | F73E 0303 | — |
| `(10, U+F74E)` | LATIN LETTER SMALL CAPITAL AE | Assigned (`char-def`) | — | U+1D01 | — | — |
| `(10, U+F74F)` | LATIN LETTER SMALL CAPITAL E WITH ACUTE | Assigned (`char-def`) | — | U+1D07+0301 | F735 0301 | — |
| `(10, U+F750)` | VULGAR FRACTION ZERO OVER ZERO | Assigned (`char-def`) | Sabine 0x21F | U+2070⊕2044⊕2080 | <fraction> 0030 2044 0030 | — |
| `(10, U+F751)` | SUPERSCRIPT LATIN CAPITAL LETTER A | Assigned (`char-def`) | Sabine 0x152 | U+1D2C | <super> 0041 | — |
| `(10, U+F752)` | SUPERSCRIPT LATIN CAPITAL LETTER B | Assigned (`char-def`) | Sabine 0x153 | U+1D2E | <super> 0042 | — |
| `(10, U+F753)` | SUPERSCRIPT LATIN CAPITAL LETTER C | Assigned (`char-def`) | Sabine 0x3DB | U+A7F2 | <super> 0043 | — |
| `(10, U+F754)` | SUPERSCRIPT LATIN CAPITAL LETTER D | Assigned (`char-def`) | Sabine 0x3DC | U+1D30 | <super> 0044 | — |
| `(10, U+F755)` | SUPERSCRIPT LATIN CAPITAL LETTER E | Assigned (`char-def`) | Sabine 0x154 | U+1D31 | <super> 0045 | — |
| `(10, U+F756)` | SUPERSCRIPT LATIN CAPITAL LETTER F | Assigned (`char-def`) | Sabine 0x3DD | U+A7F3 | <super> 0046 | — |
| `(10, U+F757)` | SUPERSCRIPT LATIN CAPITAL LETTER G | Assigned (`char-def`) | Sabine 0x3DE | U+1D33 | <super> 0047 | — |
| `(10, U+F758)` | SUPERSCRIPT LATIN CAPITAL LETTER H | Assigned (`char-def`) | Sabine 0x3DF | U+1D34 | <super> 0048 | — |
| `(10, U+F759)` | SUPERSCRIPT LATIN CAPITAL LETTER I | Assigned (`char-def`) | Sabine 0x155 | U+1D35 | <super> 0049 | — |
| `(10, U+F75A)` | SUPERSCRIPT LATIN CAPITAL LETTER J | Assigned (`char-def`) | Sabine 0x3E0 | U+1D36 | <super> 004A | — |
| `(10, U+F75B)` | SUPERSCRIPT LATIN CAPITAL LETTER K | Assigned (`char-def`) | Sabine 0x3E1 | U+1D37 | <super> 004B | — |
| `(10, U+F75C)` | SUPERSCRIPT LATIN CAPITAL LETTER L | Assigned (`char-def`) | Sabine 0x3E2 | U+1D38 | <super> 004C | — |
| `(10, U+F75D)` | SUPERSCRIPT LATIN CAPITAL LETTER M | Assigned (`char-def`) | Sabine 0x3E3 | U+1D39 | <super> 004D | — |
| `(10, U+F75E)` | SUPERSCRIPT LATIN CAPITAL LETTER N | Assigned (`char-def`) | Sabine 0x156 | U+1D3A | <super> 004E | — |
| `(10, U+F75F)` | SUPERSCRIPT LATIN CAPITAL LETTER O | Assigned (`char-def`) | — | U+1D3C | <super> 004F | — |
| `(10, U+F760)` | SUPERSCRIPT LATIN CAPITAL LETTER P | Assigned (`char-def`) | Sabine 0x3E4 | U+1D3E | <super> 0050 | — |
| `(10, U+F761)` | SUPERSCRIPT LATIN CAPITAL LETTER Q | Assigned (`char-def`) | Sabine 0x3E5 | U+A7F4 | <super> 0051 | — |
| `(10, U+F762)` | SUPERSCRIPT LATIN CAPITAL LETTER R | Assigned (`char-def`) | Sabine 0x3E6 | U+1D3F | <super> 0052 | — |
| `(10, U+F763)` | SUPERSCRIPT LATIN CAPITAL LETTER S | Assigned (`char-def`) | Sabine 0x157 | — | <super> 0053 | — |
| `(10, U+F764)` | SUPERSCRIPT LATIN CAPITAL LETTER T | Assigned (`char-def`) | Sabine 0x158 | U+1D40 | <super> 0054 | — |
| `(10, U+F765)` | SUPERSCRIPT LATIN CAPITAL LETTER U | Assigned (`char-def`) | Sabine 0x3E7 | U+1D41 | <super> 0055 | — |
| `(10, U+F766)` | SUPERSCRIPT LATIN CAPITAL LETTER V | Assigned (`char-def`) | Sabine 0x3E8 | U+2C7D | <super> 0056 | — |
| `(10, U+F767)` | SUPERSCRIPT LATIN CAPITAL LETTER W | Assigned (`char-def`) | Sabine 0x3E9 | U+1D42 | <super> 0057 | — |
| `(10, U+F768)` | SUPERSCRIPT LATIN CAPITAL LETTER X | Assigned (`char-def`) | Sabine 0x3EA | — | <super> 0058 | — |
| `(10, U+F769)` | SUPERSCRIPT LATIN CAPITAL LETTER Y | Assigned (`char-def`) | Sabine 0x3EB | — | <super> 0059 | — |
| `(10, U+F76A)` | SUPERSCRIPT LATIN CAPITAL LETTER Z | Assigned (`char-def`) | Sabine 0x3EC | — | <super> 005A | — |
| `(10, U+F76B)` | SUPERSCRIPT ASTERISK | Assigned (`char-def`) | — | — | <super> 002A | — |
| `(10, U+F76C)` | SUPERSCRIPT SOLIDUS | Assigned (`char-def`) | — | — | <super> 002F | — |
| `(10, U+F76D)` | SUPERSCRIPT MULTIPLICATION SIGN | Assigned (`char-def`) | — | — | <super> 00D7 | — |
| `(10, U+F76E)` | SUPERSCRIPT DIVISION SIGN | Assigned (`char-def`) | — | — | <super> 00F7 | — |
| `(10, U+F76F)` | SUPERSCRIPT GREEK SMALL LETTER PI | Assigned (`char-def`) | Moved to U+FF11C | — | <super> 03C0 | — |
| `(10, U+F770)` | SUPERSCRIPT LATIN SMALL LETTER I | Assigned (`char-def`) | — | U+2071 | <super> 0069 | — |
| `(10, U+F771)` | LATIN SUBSCRIPT CAPITAL LETTER A | Assigned (`char-def`) | — | — | <sub> 0041 | — |
| `(10, U+F772)` | LATIN SUBSCRIPT CAPITAL LETTER B | Assigned (`char-def`) | — | — | <sub> 0042 | — |
| `(10, U+F773)` | LATIN SUBSCRIPT CAPITAL LETTER C | Assigned (`char-def`) | Sabine 0x3C9 | — | <sub> 0043 | — |
| `(10, U+F774)` | LATIN SUBSCRIPT CAPITAL LETTER D | Assigned (`char-def`) | Sabine 0x3CA | — | <sub> 0044 | — |
| `(10, U+F775)` | LATIN SUBSCRIPT CAPITAL LETTER E | Assigned (`char-def`) | — | — | <sub> 0045 | — |
| `(10, U+F776)` | LATIN SUBSCRIPT CAPITAL LETTER F | Assigned (`char-def`) | Sabine 0x3CB | — | <sub> 0046 | — |
| `(10, U+F777)` | LATIN SUBSCRIPT CAPITAL LETTER G | Assigned (`char-def`) | Sabine 0x3CC | — | <sub> 0047 | — |
| `(10, U+F778)` | LATIN SUBSCRIPT CAPITAL LETTER H | Assigned (`char-def`) | Sabine 0x3CD | — | <sub> 0048 | — |
| `(10, U+F779)` | LATIN SUBSCRIPT CAPITAL LETTER I | Assigned (`char-def`) | — | — | <sub> 0049 | — |
| `(10, U+F77A)` | LATIN SUBSCRIPT CAPITAL LETTER J | Assigned (`char-def`) | Sabine 0x3CE | — | <sub> 004A | — |
| `(10, U+F77B)` | LATIN SUBSCRIPT CAPITAL LETTER K | Assigned (`char-def`) | Sabine 0x3CF | — | <sub> 004B | — |
| `(10, U+F77C)` | LATIN SUBSCRIPT CAPITAL LETTER L | Assigned (`char-def`) | Sabine 0x3D0 | — | <sub> 004C | — |
| `(10, U+F77D)` | LATIN SUBSCRIPT CAPITAL LETTER M | Assigned (`char-def`) | Sabine 0x3D1 | — | <sub> 004D | — |
| `(10, U+F77E)` | LATIN SUBSCRIPT CAPITAL LETTER N | Assigned (`char-def`) | — | — | <sub> 004E | — |
| `(10, U+F77F)` | LATIN SUBSCRIPT CAPITAL LETTER O | Assigned (`char-def`) | — | — | <sub> 004F | — |
| `(10, U+F780)` | LATIN SUBSCRIPT CAPITAL LETTER P | Assigned (`char-def`) | Sabine 0x3D2 | — | <sub> 0050 | — |
| `(10, U+F781)` | LATIN SUBSCRIPT CAPITAL LETTER Q | Assigned (`char-def`) | Sabine 0x3D3 | — | <sub> 0051 | — |
| `(10, U+F782)` | LATIN SUBSCRIPT CAPITAL LETTER R | Assigned (`char-def`) | Sabine 0x3D4 | — | <sub> 0052 | — |
| `(10, U+F783)` | LATIN SUBSCRIPT CAPITAL LETTER S | Assigned (`char-def`) | — | — | <sub> 0053 | — |
| `(10, U+F784)` | LATIN SUBSCRIPT CAPITAL LETTER T | Assigned (`char-def`) | — | — | <sub> 0054 | — |
| `(10, U+F785)` | LATIN SUBSCRIPT CAPITAL LETTER U | Assigned (`char-def`) | Sabine 0x3D5 | — | <sub> 0055 | — |
| `(10, U+F786)` | LATIN SUBSCRIPT CAPITAL LETTER V | Assigned (`char-def`) | Sabine 0x3D6 | — | <sub> 0056 | — |
| `(10, U+F787)` | LATIN SUBSCRIPT CAPITAL LETTER W | Assigned (`char-def`) | Sabine 0x3D7 | — | <sub> 0057 | — |
| `(10, U+F788)` | LATIN SUBSCRIPT CAPITAL LETTER X | Assigned (`char-def`) | Sabine 0x3D8 | — | <sub> 0058 | — |
| `(10, U+F789)` | LATIN SUBSCRIPT CAPITAL LETTER Y | Assigned (`char-def`) | Sabine 0x3D9 | — | <sub> 0059 | — |
| `(10, U+F78A)` | LATIN SUBSCRIPT CAPITAL LETTER Z | Assigned (`char-def`) | Sabine 0x3DA | — | <sub> 005A | — |
| `(10, U+F78B)` | SUBSCRIPT ASTERISK | Assigned (`char-def`) | — | — | <sub> 002A | — |
| `(10, U+F78C)` | SUBSCRIPT SOLIDUS | Assigned (`char-def`) | — | — | <sub> 002F | — |
| `(10, U+F78D)` | SUBSCRIPT MULTIPLICATION SIGN | Assigned (`char-def`) | — | — | <sub> 00D7 | — |
| `(10, U+F78E)` | SUBSCRIPT DIVISION SIGN | Assigned (`char-def`) | — | — | <sub> 00F7 | — |
| `(10, U+F78F)` | LATIN SUBSCRIPT SMALL LETTER E | Assigned (`char-def`) | — | U+2091 | <sub> 0065 | — |
| `(10, U+F790)` | ARROW POINTER | Assigned (`char-def`) | Apple II 0x42<br>Sabine 0x0A6 | — | — | — |
| `(10, U+F791)` | CROSSHAIR | Assigned (`char-def`) | Sabine 0x1F2 | — | — | — |
| `(10, U+F792)` | DOCUMENT ICON | Assigned (`char-def`) | Sabine 0x0AC | U+1F5CB | — | — |
| `(10, U+F793)` | DIRECTORY ICON | Assigned (`char-def`) | Sabine 0x0AD | U+1F5C0 | — | — |
| `(10, U+F794)` | APPLICATION ICON | Assigned (`char-def`) | Sabine 0x0AE | ≈ U+1F5D4 | — | — |
| `(10, U+F795)` | REVERSED DOCUMENT ICON | Assigned (`char-def`) | Sabine 0x0AF | — | — | — |
| `(10, U+F796)` | HARD DISK ICON | Assigned (`char-def`) | Sabine 0x125 | U+1F5B4 | — | — |
| `(10, U+F797)` | FLOPPY DISK ICON | Assigned (`char-def`) | Sabine 0x126 | U+1F5AB | — | — |
| `(10, U+F798)` | COMPUTER ICON | Assigned (`char-def`) | Sabine 0x3FB | ≈ U+1F5B3 | — | — |
| `(10, U+F799)` | NETWORK ADAPTER ICON | Assigned (`char-def`) | Sabine 0x3FA | — | — | — |
| `(10, U+F79A)` | PRINTER ICON | Assigned (`char-def`) | Sabine 0x1ED | U+1F5B6 | — | — |
| `(10, U+F79B)` | MODEM ICON | Assigned (`char-def`) | Sabine 0x1EE | ≈ U+1F580 | — | — |
| `(10, U+F79C)` | ETHERNET ICON | Assigned (`char-def`) | Sabine 0x1EF | — | — | — |
| `(10, U+F79D)` | USB ICON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F79E)` | VIDEO OUTPUT ICON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F79F)` | FIREWIRE ICON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7A0)` | TELEVISION | Assigned (`char-def`) | — | U+1F4FA | — | — |
| `(10, U+F7A1)` | MICROWAVE OVEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7A2)` | COFFEE MAKER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7A3)` | REFRIGERATOR | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7A4)` | KITCHEN MIXER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7A5)` | COMPACT DISC ICON | Assigned (`char-def`) | Sabine 0x127 | U+1F4BF | — | — |
| `(10, U+F7A6)` | CARTRIDGE ICON | Assigned (`char-def`) | — | U+1F4BD | — | — |
| `(10, U+F7A7)` | DESKTOP ICON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7A8)` | OPENED DIRECTORY ICON | Assigned (`char-def`) | — | U+1F5C1 | — | — |
| `(10, U+F7A9)` | SPEAKER ICON | Assigned (`char-def`) | — | ≈ U+1F50A | — | — |
| `(10, U+F7AA)` | MICROPHONE ICON | Assigned (`char-def`) | — | ≈ U+1F3A4 | — | — |
| `(10, U+F7AB)` | APPLE DESKTOP BUS ICON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7AC)` | BATTERY ICON | Assigned (`char-def`) | — | U+1F50B | — | — |
| `(10, U+F7AD)` | ALARM CLOCK | Assigned (`char-def`) | — | U+23F0 | — | — |
| `(10, U+F7AE)` | RINGING ALARM CLOCK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7AF)` | HORIZONTAL LEVEL SLIDER | Assigned (`char-def`) | — | ≈ U+1F39A | — | — |
| `(10, U+F7B0)` | MENU | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7B1)` | SEARCH ICON | Assigned (`char-def`) | — | U+1F50E | — | — |
| `(10, U+F7B2)` | VOLUME MUTE ICON | Assigned (`char-def`) | — | U+1F508 | — | — |
| `(10, U+F7B3)` | VOLUME DECREASE ICON | Assigned (`char-def`) | — | U+1F509 | — | — |
| `(10, U+F7B4)` | VOLUME INCREASE ICON | Assigned (`char-def`) | — | U+1F50A | — | — |
| `(10, U+F7B5)` | LEFT FLASH | Assigned (`char-def`) | — | U+1F5E6 | — | — |
| `(10, U+F7B6)` | RIGHT FLASH | Assigned (`char-def`) | — | U+1F5E7 | — | — |
| `(10, U+F7B7)` | SQUARE WITH TOP BAR | Assigned (`char-def`) | Sabine 0x144 | — | — | — |
| `(10, U+F7B8)` | SQUARE WITH HORIZONTAL BARS | Assigned (`char-def`) | Sabine 0x12E | — | — | — |
| `(10, U+F7B9)` | SQUARE WITH VERTICAL BARS | Assigned (`char-def`) | Sabine 0x12F | — | — | — |
| `(10, U+F7BA)` | WHITE SQUARE CONTAINING WHITE SMALL SQUARE | Assigned (`char-def`) | Sabine 0x170 | U+29C8 | — | — |
| `(10, U+F7BB)` | RECTANGLE WITH DIAGONAL CROSSHATCH FILL | Assigned (`char-def`) | Sabine 0x13A | — | — | — |
| `(10, U+F7BC)` | THREE LINES RUNNING UPPER RIGHT TO LOWER LEFT | Assigned (`char-def`) | Sabine 0x27C | — | — | — |
| `(10, U+F7BD)` | TWO WHITE SQUARES OF DIFFERENT SIZES | Assigned (`char-def`) | Sabine 0x27D | — | — | — |
| `(10, U+F7BE)` | FLAG | Assigned (`char-def`) | Sabine 0x173 | ≈ U+26FF | — | — |
| `(10, U+F7BF)` | FRACTION BACKSLASH | Assigned (`char-def`) | Sabine 0x05C | — | — | — |
| `(10, U+F7C0)` | UNDO ICON | Assigned (`char-def`) | — | ≈ U+293A | — | — |
| `(10, U+F7C1)` | CUT ICON | Assigned (`char-def`) | — | ≈ U+2702 | — | — |
| `(10, U+F7C2)` | COPY ICON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7C3)` | PASTE ICON | Assigned (`char-def`) | — | ≈ U+1F4CB | — | — |
| `(10, U+F7C4)` | BOX DRAWINGS LIGHT LEFT WITH CIRCLE | Assigned (`char-def`) | Sabine 0x3F7 | — | — | — |
| `(10, U+F7C5)` | BOX DRAWINGS LIGHT UP WITH CIRCLE | Assigned (`char-def`) | Sabine 0x3F6 | — | — | — |
| `(10, U+F7C6)` | BOX DRAWINGS LIGHT RIGHT WITH CIRCLE | Assigned (`char-def`) | Sabine 0x3F9 | — | — | — |
| `(10, U+F7C7)` | BOX DRAWINGS LIGHT DOWN WITH CIRCLE | Assigned (`char-def`) | Sabine 0x3F8 | — | — | — |
| `(10, U+F7C8)` | LATIN CAPITAL LETTER A WITH VERTICAL RIGHT SIDE | Assigned (`char-def`) | Sabine 0x0A9<br>= “Fonterian A” | — | — | — |
| `(10, U+F7C9)` | SCRIPT SMALL A | Assigned (`char-def`) | Sabine 0x0AA<br>= “PostScript A” | U+1D4B6 | — | — |
| `(10, U+F7CA)` | DOUBLE LATIN CAPITAL LETTER T | Assigned (`char-def`) | Sabine 0x0AB<br>= “TrueType TT” | — | — | — |
| `(10, U+F7CB)` | BRICK BLOCK | Assigned (`char-def`) | Sabine 0x135 | — | — | — |
| `(10, U+F7CC)` | INVERSE BRICK BLOCK | Assigned (`char-def`) | Sabine 0x136 | — | — | — |
| `(10, U+F7CD)` | LADDER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7CE)` | WHITE SQUARE CONTAINING LATIN CAPITAL LETTER P | Assigned (`char-def`) | Sabine 0x16C | U+1F13F | — | — |
| `(10, U+F7CF)` | SPEECH BALLOON CONTAINING QUESTION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7D0)` | BOX DRAWINGS FRAME TOP LEFT | Assigned (`char-def`) | Sabine 0x25E | — | — | — |
| `(10, U+F7D1)` | BOX DRAWINGS FRAME TOP | Assigned (`char-def`) | Sabine 0x279 | — | — | — |
| `(10, U+F7D2)` | BOX DRAWINGS FRAME TOP RIGHT | Assigned (`char-def`) | Sabine 0x25F | — | — | — |
| `(10, U+F7D3)` | BOX DRAWINGS FRAME RIGHT | Assigned (`char-def`) | Sabine 0x278 | — | — | — |
| `(10, U+F7D4)` | BOX DRAWINGS FRAME BOTTOM RIGHT | Assigned (`char-def`) | Sabine 0x261 | — | — | — |
| `(10, U+F7D5)` | BOX DRAWINGS FRAME BOTTOM | Assigned (`char-def`) | Sabine 0x27A | — | — | — |
| `(10, U+F7D6)` | BOX DRAWINGS FRAME BOTTOM LEFT | Assigned (`char-def`) | Sabine 0x260 | — | — | — |
| `(10, U+F7D7)` | BOX DRAWINGS FRAME LEFT | Assigned (`char-def`) | Sabine 0x277 | — | — | — |
| `(10, U+F7D8)` | BOX DRAWINGS LIGHT ARC DOWN AND RIGHT | Assigned (`char-def`) | Sabine 0x3ED | U+256D | — | — |
| `(10, U+F7D9)` | BOX DRAWINGS LIGHT ARC DOWN AND HORIZONTAL | Assigned (`char-def`) | Sabine 0x3F1 | — | — | — |
| `(10, U+F7DA)` | BOX DRAWINGS LIGHT ARC DOWN AND LEFT | Assigned (`char-def`) | Sabine 0x3EE | U+256E | — | — |
| `(10, U+F7DB)` | BOX DRAWINGS LIGHT ARC VERTICAL AND LEFT | Assigned (`char-def`) | Sabine 0x3F4 | — | — | — |
| `(10, U+F7DC)` | BOX DRAWINGS LIGHT ARC UP AND LEFT | Assigned (`char-def`) | Sabine 0x3F0 | U+256F | — | — |
| `(10, U+F7DD)` | BOX DRAWINGS LIGHT ARC UP AND HORIZONTAL | Assigned (`char-def`) | Sabine 0x3F2 | — | — | — |
| `(10, U+F7DE)` | BOX DRAWINGS LIGHT ARC UP AND RIGHT | Assigned (`char-def`) | Sabine 0x3EF | U+2570 | — | — |
| `(10, U+F7DF)` | BOX DRAWINGS LIGHT ARC VERTICAL AND RIGHT | Assigned (`char-def`) | Sabine 0x3F3 | — | — | — |
| `(10, U+F7E0)` | NORTH EAST SOUTH WEST ARROW | Assigned (`char-def`) | Sabine 0x17E | U+2922 | — | — |
| `(10, U+F7E1)` | NORTH WEST SOUTH EAST ARROW | Assigned (`char-def`) | Sabine 0x17D | U+2921 | — | — |
| `(10, U+F7E2)` | CARDINAL POINTS ARROW | Assigned (`char-def`) | Sabine 0x178 | — | — | — |
| `(10, U+F7E3)` | INTERMEDIATE POINTS ARROW | Assigned (`char-def`) | Sabine 0x17F | — | — | — |
| `(10, U+F7E4)` | CARDINAL AND INTERMEDIATE POINTS ARROW | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F7E5)` | SUPERSCRIPT FIFTEEN | Assigned (`char-def`) | Relay Fonts | U+00B9⊕2075 | <super> 0031 0035 | — |
| `(10, U+F7E6)` | SUPERSCRIPT EIGHTEEN | Assigned (`char-def`) | Relay Fonts | U+00B9⊕2078 | <super> 0031 0038 | — |
| `(10, U+F7E7)` | SUPERSCRIPT NINETEEN | Assigned (`char-def`) | Relay Fonts | U+00B9⊕2079 | <super> 0031 0039 | — |
| `(10, U+F7E8)` | BOX DRAWINGS LIGHT DOWN AND RIGHT WITH GAP | Assigned (`char-def`) | Sabine 0x08B | — | — | — |
| `(10, U+F7E9)` | BOX DRAWINGS LIGHT DOWN AND HORIZONTAL WITH GAP | Assigned (`char-def`) | Sabine 0x09D | — | — | — |
| `(10, U+F7EA)` | BOX DRAWINGS LIGHT DOWN AND LEFT WITH GAP | Assigned (`char-def`) | Sabine 0x08A | — | — | — |
| `(10, U+F7EB)` | BOX DRAWINGS LIGHT VERTICAL AND LEFT WITH GAP | Assigned (`char-def`) | Sabine 0x09C | — | — | — |
| `(10, U+F7EC)` | BOX DRAWINGS LIGHT UP AND LEFT WITH GAP | Assigned (`char-def`) | Sabine 0x088 | — | — | — |
| `(10, U+F7ED)` | BOX DRAWINGS LIGHT UP AND HORIZONTAL WITH GAP | Assigned (`char-def`) | Sabine 0x09E | — | — | — |
| `(10, U+F7EE)` | BOX DRAWINGS LIGHT UP AND RIGHT WITH GAP | Assigned (`char-def`) | Sabine 0x089 | — | — | — |
| `(10, U+F7EF)` | BOX DRAWINGS LIGHT VERTICAL AND RIGHT WITH GAP | Assigned (`char-def`) | Sabine 0x09B | — | — | — |
| `(10, U+F7F0)` | BOX DRAWINGS LIGHT ARC VERTICAL AND HORIZONTAL | Assigned (`char-def`) | Sabine 0x3F5 | — | — | — |
| `(10, U+F7F1)` | FUNCTION KEY 1 | Assigned (`char-def`) | — | U+0046⊕0031 | — | — |
| `(10, U+F7F2)` | FUNCTION KEY 2 | Assigned (`char-def`) | — | U+0046⊕0032 | — | — |
| `(10, U+F7F3)` | FUNCTION KEY 3 | Assigned (`char-def`) | — | U+0046⊕0033 | — | — |
| `(10, U+F7F4)` | FUNCTION KEY 4 | Assigned (`char-def`) | — | U+0046⊕0034 | — | — |
| `(10, U+F7F5)` | FUNCTION KEY 5 | Assigned (`char-def`) | — | U+0046⊕0035 | — | — |
| `(10, U+F7F6)` | FUNCTION KEY 6 | Assigned (`char-def`) | — | U+0046⊕0036 | — | — |
| `(10, U+F7F7)` | FUNCTION KEY 7 | Assigned (`char-def`) | — | U+0046⊕0037 | — | — |
| `(10, U+F7F8)` | FUNCTION KEY 8 | Assigned (`char-def`) | — | U+0046⊕0038 | — | — |
| `(10, U+F7F9)` | FUNCTION KEY 9 | Assigned (`char-def`) | — | U+0046⊕0039 | — | — |
| `(10, U+F7FA)` | FUNCTION KEY 10 | Assigned (`char-def`) | — | U+0046⊕0031⊕0030 | — | — |
| `(10, U+F7FB)` | FUNCTION KEY 11 | Assigned (`char-def`) | — | U+0046⊕0031⊕0031 | — | — |
| `(10, U+F7FC)` | FUNCTION KEY 12 | Assigned (`char-def`) | — | U+0046⊕0031⊕0032 | — | — |
| `(10, U+F7FD)` | FUNCTION KEY 13 | Assigned (`char-def`) | — | U+0046⊕0031⊕0033 | — | — |
| `(10, U+F7FE)` | FUNCTION KEY 14 | Assigned (`char-def`) | — | U+0046⊕0031⊕0034 | — | — |
| `(10, U+F7FF)` | FUNCTION KEY 15 | Assigned (`char-def`) | — | U+0046⊕0031⊕0035 | — | — |
| 🟣 Kreative Software Private Use-F8 — `U+F800–U+F89F` | | | | | | |
| `(10, U+F800)` | FONT VERSION INDICATOR | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F801)` | UPPER LEFT PENCIL | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F802)` | LOWER LEFT PENCIL | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F803)` | CONTEXTUAL MENU SYMBOL | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F804)` | EJECT SYMBOL | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F805)` | BLACK DIAMOND MINUS WHITE SQUARE | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F806)` | BLACK SQUARE MINUS WHITE DIAMOND | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F807)` | TELEPHONE DIAL | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F808)` | FIVE VERTICAL LINES | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F809)` | ONE DOWNWARD-POINTING BLACK TRIANGLE OVER TWO OTHERS | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F80A)` | TWO INTERWOVEN EYE SHAPES | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F80B)` | NARROW-LEAF FOUR-PETAL FLORETTE | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F80C)` | FOUR INTERLEAVED FISHEYES | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F80D)` | HORIZONTAL LINE THICKENING AT CENTER | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F80E)` | HORIZONTAL LINE WITH WASP WAIST AT CENTER | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F80F)` | HORIZONTAL LINE THICKENING AT CENTER ALTERNATE | Assigned (`char-def`) | Not documented in the assignments page; name/status from the dedicated block page. | Not documented in the assignments page. | — | — |
| `(10, U+F810)` | KEYBOARD SYMBOL FLYING FLAG | Assigned (`char-def`) | Linux U+F810<br>Moved to U+FFCE0 | — | — | — |
| `(10, U+F811)` | KEYBOARD SYMBOL PULLDOWN MENU | Assigned (`char-def`) | Linux U+F811<br>Moved to U+FFCE1 | — | — | — |
| `(10, U+F812)` | KEYBOARD SYMBOL OPEN APPLE | Assigned (`char-def`) | Apple II 0x41<br>Linux U+F812<br>Moved to U+FFCE2 | — | — | — |
| `(10, U+F813)` | KEYBOARD SYMBOL SOLID APPLE | Assigned (`char-def`) | Apple II 0x40<br>Apple Lisa 0x10<br>Linux U+F813<br>Moved to U+FFCE3 | — | — | — |
| `(10, U+F814)` | EXCLAMATION COMMA | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F815)` | QUESTION COMMA | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F816)` | GREEK SMALL LETTER EI | Assigned (`char-def`) | Family Guy S2E19 | — | — | uppercase U+F716; titlecase U+F716 |
| `(10, U+F817)` | GREEK SMALL LETTER PHELTA | Assigned (`char-def`) | Family Guy S2E19 | — | — | uppercase U+F717; titlecase U+F717 |
| `(10, U+F818)` | GREEK SMALL LETTER THI | Assigned (`char-def`) | Family Guy S2E19<br>Friends S7E20 | — | — | uppercase U+F718; titlecase U+F718 |
| `(10, U+F819)` | GREEK SMALL LETTER MAGNUM | Assigned (`char-def`) | Boy Meets World S5E04 | — | — | uppercase U+F719; titlecase U+F719 |
| `(10, U+F81A)` | GREEK SMALL LETTER MEGA | Assigned (`char-def`) | Friends S7E20 | — | — | uppercase U+F71A; titlecase U+F71A |
| `(10, U+F81B)` | GREEK SMALL LETTER TAMPON | Assigned (`char-def`) | Friends S7E20 | — | — | uppercase U+F71B; titlecase U+F71B |
| `(10, U+F81C)` | LATIN CAPITAL LETTER B WITH INITIAL SWASH | Assigned (`char-def`) | — | ≈ U+0042 | — | — |
| `(10, U+F81D)` | LATIN CAPITAL LETTER D WITH INITIAL SWASH | Assigned (`char-def`) | — | ≈ U+0044 | — | — |
| `(10, U+F81E)` | LATIN CAPITAL LETTER P WITH INITIAL SWASH | Assigned (`char-def`) | — | ≈ U+0050 | — | — |
| `(10, U+F81F)` | LATIN CAPITAL LETTER R WITH INITIAL SWASH | Assigned (`char-def`) | — | ≈ U+0052 | — | — |
| `(10, U+F820)` | KEYBOARD SYMBOL CONVERGING LINES | Assigned (`char-def`) | Atari 400/800<br>Moved to U+FFCE4 | — | — | — |
| `(10, U+F821)` | KEYBOARD SYMBOL CHICKEN LIPS | Assigned (`char-def`) | Commodore 64/128<br>Moved to U+FFCE5 | — | — | — |
| `(10, U+F822)` | KEYBOARD SYMBOL SOLID ITALIC A | Assigned (`char-def`) | Commodore Amiga<br>Moved to U+FFCE6 | — | — | — |
| `(10, U+F823)` | KEYBOARD SYMBOL OPEN ITALIC A | Assigned (`char-def`) | Commodore Amiga<br>Moved to U+FFCE7 | — | — | — |
| `(10, U+F824)` | KEYBOARD SYMBOL LEAP BACKWARD | Assigned (`char-def`) | Canon Cat<br>Moved to U+FFCE8 | — | — | — |
| `(10, U+F825)` | KEYBOARD SYMBOL LEAP FORWARD | Assigned (`char-def`) | Canon Cat<br>Moved to U+FFCE9 | — | — | — |
| `(10, U+F826)` | KEYBOARD SYMBOL FLOATING CIRCLES | Assigned (`char-def`) | Google Pixelbook<br>= Google Assistant<br>Moved to U+FFCEA | — | — | — |
| `(10, U+F827)` | KEYBOARD SYMBOL RASPBERRY | Assigned (`char-def`) | Raspberry Pi<br>Moved to U+FFCEB | — | — | — |
| `(10, U+F828)` | SCRIPT LISA | Assigned (`char-def`) | Apple Lisa 0x11<br>Moved to U+FFCF1 | — | — | — |
| `(10, U+F829)` | ACORN | Assigned (`char-def`) | Acorn Electron<br>Moved to U+FFCF0 | — | — | — |
| `(10, U+F82A)` | LEFT HALF CONVERGING LINES | Assigned (`char-def`) | Atari ST 0x0E<br>Moved to U+FFCFA | — | — | — |
| `(10, U+F82B)` | RIGHT HALF CONVERGING LINES | Assigned (`char-def`) | Atari ST 0x0F<br>Moved to U+FFCFB | — | — | — |
| `(10, U+F82C)` | UPPER LEFT QUARTER BOB DOBBS | Assigned (`char-def`) | Atari ST 0x1C<br>Moved to U+FFCFC | — | — | — |
| `(10, U+F82D)` | UPPER RIGHT QUARTER BOB DOBBS | Assigned (`char-def`) | Atari ST 0x1D<br>Moved to U+FFCFD | — | — | — |
| `(10, U+F82E)` | LOWER LEFT QUARTER BOB DOBBS | Assigned (`char-def`) | Atari ST 0x1E<br>Moved to U+FFCFE | — | — | — |
| `(10, U+F82F)` | LOWER RIGHT QUARTER BOB DOBBS | Assigned (`char-def`) | Atari ST 0x1F<br>Moved to U+FFCFF | — | — | — |
| `(10, U+F830)` | CHECKBOX | Assigned (`char-def`) | SeaChel 0xE9 | — | — | — |
| `(10, U+F831)` | CHECKBOX IN ACTIVE STATE | Assigned (`char-def`) | SeaChel 0xEE | — | — | — |
| `(10, U+F832)` | CHECKBOX WITH CHECK | Assigned (`char-def`) | SeaChel 0xEC | — | — | — |
| `(10, U+F833)` | CHECKBOX IN ACTIVE STATE WITH CHECK | Assigned (`char-def`) | SeaChel 0xEF | — | — | — |
| `(10, U+F834)` | CHECKBOX WITH MINUS SIGN | Assigned (`char-def`) | SeaChel 0xEA | — | — | — |
| `(10, U+F835)` | CHECKBOX IN ACTIVE STATE WITH MINUS SIGN | Assigned (`char-def`) | SeaChel 0xF4 | — | — | — |
| `(10, U+F836)` | CHECKBOX WITH PLUS SIGN | Assigned (`char-def`) | SeaChel 0xEB | — | — | — |
| `(10, U+F837)` | CHECKBOX IN ACTIVE STATE WITH PLUS SIGN | Assigned (`char-def`) | SeaChel 0x7F | — | — | — |
| `(10, U+F838)` | RADIO BUTTON | Assigned (`char-def`) | SeaChel 0xE5 | — | — | — |
| `(10, U+F839)` | RADIO BUTTON IN ACTIVE STATE | Assigned (`char-def`) | SeaChel 0xED | — | — | — |
| `(10, U+F83A)` | RADIO BUTTON WITH BULLET | Assigned (`char-def`) | SeaChel 0xE6 | — | — | — |
| `(10, U+F83B)` | RADIO BUTTON IN ACTIVE STATE WITH BULLET | Assigned (`char-def`) | SeaChel 0xF1 | — | — | — |
| `(10, U+F83C)` | RADIO BUTTON WITH MINUS SIGN | Assigned (`char-def`) | SeaChel 0xE7 | — | — | — |
| `(10, U+F83D)` | RADIO BUTTON IN ACTIVE STATE WITH MINUS SIGN | Assigned (`char-def`) | SeaChel 0xF2 | — | — | — |
| `(10, U+F83E)` | RADIO BUTTON WITH PLUS SIGN | Assigned (`char-def`) | SeaChel 0xE8 | — | — | — |
| `(10, U+F83F)` | RADIO BUTTON IN ACTIVE STATE WITH PLUS SIGN | Assigned (`char-def`) | SeaChel 0xF3 | — | — | — |
| `(10, U+F840)` | PERCONTATION POINT | Assigned (`char-def`) | — | U+2E2E | — | — |
| `(10, U+F841)` | WILKINS IRONY POINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F842)` | DE BRAHM IRONY POINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F843)` | LOVE POINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F844)` | CONVICTION POINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F845)` | AUTHORITY POINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F846)` | HERVE BAZIN IRONY POINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F847)` | ACCLAMATION POINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F848)` | DOUBT POINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F849)` | SNARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F84A)` | IRONIETEKEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F84B)` | SARCASM MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F84C)` | INTERCAL OPERATOR SPARK-SPOT | Assigned (`char-def`) | Moved to U+FFC1C | — | — | — |
| `(10, U+F84D)` | INTERCAL OPERATOR RABBIT | Assigned (`char-def`) | Moved to U+FFC1D | — | — | — |
| `(10, U+F84E)` | INTERCAL OPERATOR BOOKWORM | Assigned (`char-def`) | Moved to U+FFC1E | — | — | — |
| `(10, U+F84F)` | INTERCAL OPERATOR BLOTCH | Assigned (`char-def`) | Moved to U+FFC1F | — | — | — |
| `(10, U+F850)` | SINGLE QUASIQUOTATION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F851)` | DOUBLE QUASIQUOTATION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F852)` | LEFT SINGLE QUASIQUOTATION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F853)` | RIGHT SINGLE QUASIQUOTATION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F854)` | LEFT DOUBLE QUASIQUOTATION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F855)` | RIGHT DOUBLE QUASIQUOTATION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F856)` | NOT ANGRY MARK | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F857)` | SINCERIOD | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F858)` | LEFT SARCASTISIS | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F859)` | RIGHT SARCASTISIS | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F85A)` | HEMI-DEMI-SEMICOLON | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F85B)` | ANDORPERSAND | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F85C)` | LEFT MOCKWOTATION MARK | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F85D)` | RIGHT MOCKWOTATION MARK | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F85E)` | SUPERELLIPSIS | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F85F)` | MORGAN FREEMARK | Assigned (`char-def`) | CollegeHumor | — | — | — |
| `(10, U+F860)` | SUNDAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F861)` | MONDAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F862)` | TUESDAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F863)` | WEDNESDAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F864)` | THURSDAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F865)` | FRIDAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F866)` | SATURDAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F867)` | EIGHTH DAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F868)` | NINTH DAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F869)` | TENTH DAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F86A)` | ANTE MERIDIEM | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F86B)` | POST MERIDIEM | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F86C)` | BEFORE CHRIST | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F86D)` | ANNO DOMINI | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F86E)` | BEFORE COMMON ERA | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F86F)` | COMMON ERA | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F870)` | JANUARY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F871)` | FEBRUARY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F872)` | MARCH | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F873)` | APRIL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F874)` | MAY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F875)` | JUNE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F876)` | JULY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F877)` | AUGUST | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F878)` | SEPTEMBER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F879)` | OCTOBER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F87A)` | NOVEMBER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F87B)` | DECEMBER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F87C)` | UNDECIMBER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F87D)` | ALARM BELL | Assigned (`char-def`) | — | U+1F514 | — | — |
| `(10, U+F87E)` | AMPLITUDE MODULATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F87F)` | FREQUENCY MODULATION | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F880)` | MARTIN HEXADECIMAL DIGIT ZERO | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F881)` | MARTIN HEXADECIMAL DIGIT ONE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F882)` | MARTIN HEXADECIMAL DIGIT TWO | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F883)` | MARTIN HEXADECIMAL DIGIT THREE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F884)` | MARTIN HEXADECIMAL DIGIT FOUR | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F885)` | MARTIN HEXADECIMAL DIGIT FIVE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F886)` | MARTIN HEXADECIMAL DIGIT SIX | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F887)` | MARTIN HEXADECIMAL DIGIT SEVEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F888)` | MARTIN HEXADECIMAL DIGIT EIGHT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F889)` | MARTIN HEXADECIMAL DIGIT NINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F88A)` | MARTIN HEXADECIMAL DIGIT TEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F88B)` | MARTIN HEXADECIMAL DIGIT ELEVEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F88C)` | MARTIN HEXADECIMAL DIGIT TWELVE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F88D)` | MARTIN HEXADECIMAL DIGIT THIRTEEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F88E)` | MARTIN HEXADECIMAL DIGIT FOURTEEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F88F)` | MARTIN HEXADECIMAL DIGIT FIFTEEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F890)` | DIGIT ZERO WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F891)` | DIGIT ONE WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F892)` | DIGIT TWO WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F893)` | DIGIT THREE WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F894)` | DIGIT FOUR WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F895)` | DIGIT FIVE WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F896)` | DIGIT SIX WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F897)` | DIGIT SEVEN WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F898)` | DIGIT EIGHT WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F899)` | DIGIT NINE WITH OVERLINE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F89A)` | DOZENAL DIGIT DEK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F89B)` | DOZENAL DIGIT EL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F89C)` | TURNED DIGIT TWO | Assigned (`char-def`) | — | U+218A | — | — |
| `(10, U+F89D)` | TURNED DIGIT THREE | Assigned (`char-def`) | — | U+218B | — | — |
| `(10, U+F89E)` | TURNED DIGIT FOUR | Assigned (`char-def`) | — | — | — | — |
| `(10, U+F89F)` | TURNED DIGIT FIVE | Assigned (`char-def`) | — | — | — | — |
| 🟣 Kreative Software Private Use-FF0 — `U+FF000–U+FF0FF` | | | | | | |
| `(10, U+FF000)` | HEART-SHAPED MERCURY | Assigned (`char-def`) | = Sailor Mercury | — | — | — |
| `(10, U+FF001)` | WHITE HEART BULLET | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF002)` | BLACK HEART BULLET | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF003)` | HEART-SHAPED FEMALE SIGN | Assigned (`char-def`) | = Sailor Venus | — | — | — |
| `(10, U+FF004)` | DOUBLED HEART-SHAPED FEMALE SIGN | Assigned (`char-def`) | = Sappho | — | — | — |
| `(10, U+FF005)` | HEART-SHAPED EARTH | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF006)` | HEART-SHAPED MALE SIGN | Assigned (`char-def`) | = Sailor Mars | — | — | — |
| `(10, U+FF007)` | DOUBLED HEART-SHAPED MALE SIGN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF008)` | HEART-SHAPED MALE WITH STROKE SIGN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF009)` | VERTICAL HEART-SHAPED MALE WITH STROKE SIGN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF00A)` | HEART-SHAPED NEUTER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF00B)` | LOVE SYMBOL | Assigned (`char-def`) | = Prince | — | — | — |
| `(10, U+FF00C)` | PAW PRINT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF00D)` | PHI PAW SYMBOL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF00E)` | DELTA THETA SYMBOL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF00F)` | SEVEN-POINTED STAR | Assigned (`char-def`) | = fairy star | — | — | — |
| `(10, U+FF010)` | POKE BALL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF011)` | POKE DOLLAR SIGN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF012)` | SYMBOL FOR POKE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF013)` | SYMBOL FOR MON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF014)` | LATIN SMALL LETTER D PRECEDED BY APOSTROPHE | Assigned (`char-def`) | — | U+02BC⊕0064 | <compat> 02BC 0064 | — |
| `(10, U+FF015)` | LATIN SMALL LETTER L PRECEDED BY APOSTROPHE | Assigned (`char-def`) | — | U+02BC⊕006C | <compat> 02BC 006C | — |
| `(10, U+FF016)` | LATIN SMALL LETTER M PRECEDED BY APOSTROPHE | Assigned (`char-def`) | — | U+02BC⊕006D | <compat> 02BC 006D | — |
| `(10, U+FF017)` | LATIN SMALL LETTER R PRECEDED BY APOSTROPHE | Assigned (`char-def`) | — | U+02BC⊕0072 | <compat> 02BC 0072 | — |
| `(10, U+FF018)` | LATIN SMALL LETTER S PRECEDED BY APOSTROPHE | Assigned (`char-def`) | — | U+02BC⊕0073 | <compat> 02BC 0073 | — |
| `(10, U+FF019)` | LATIN SMALL LETTER T PRECEDED BY APOSTROPHE | Assigned (`char-def`) | — | U+02BC⊕0074 | <compat> 02BC 0074 | — |
| `(10, U+FF01A)` | LATIN SMALL LETTER V PRECEDED BY APOSTROPHE | Assigned (`char-def`) | — | U+02BC⊕0076 | <compat> 02BC 0076 | — |
| `(10, U+FF01B)` | BOX DRAWINGS DOUBLE DOWN AND RIGHT WITH POKE BALL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF01C)` | BOX DRAWINGS DOUBLE DOWN AND LEFT WITH POKE BALL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF01D)` | BOX DRAWINGS DOUBLE UP AND RIGHT WITH POKE BALL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF01E)` | BOX DRAWINGS DOUBLE UP AND LEFT WITH POKE BALL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF01F)` | DEATHLY HALLOWS SYMBOL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF020)` | LATIN SMALL LETTER I WITH SMALL HEART ABOVE | Assigned (`char-def`) | Neoletters U+F800 | — | — | — |
| `(10, U+FF021)` | LATIN SMALL LETTER J WITH SMALL HEART ABOVE | Assigned (`char-def`) | Neoletters U+F801 | — | — | — |
| `(10, U+FF022)` | HEART-SHAPED FULL STOP | Assigned (`char-def`) | Neoletters U+F802 | — | — | — |
| `(10, U+FF023)` | HEART-SHAPED COLON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF024)` | LATIN SMALL LETTER I WITH SMALL WHITE CIRCLE ABOVE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF025)` | LATIN SMALL LETTER J WITH SMALL WHITE CIRCLE ABOVE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF026)` | WHITE CIRCLE FULL STOP | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF027)` | WHITE CIRCLE COLON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF028)` | LATIN SMALL LETTER I WITH SMALL BLACK CIRCLE ABOVE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF029)` | LATIN SMALL LETTER J WITH SMALL BLACK CIRCLE ABOVE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF02A)` | BLACK CIRCLE FULL STOP | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF02B)` | BLACK CIRCLE COLON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF02C)` | STICK FIGURE WITH TOP HAT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF02D)` | JUSTIFYING SNAKE TAIL PART | Assigned (`char-def`) | XKCD 1676<br>Neoletters U+F80D | — | — | — |
| `(10, U+FF02E)` | JUSTIFYING SNAKE TRUNK PART | Assigned (`char-def`) | XKCD 1676<br>Neoletters U+F80E | — | — | — |
| `(10, U+FF02F)` | JUSTIFYING SNAKE HEAD PART | Assigned (`char-def`) | XKCD 1676<br>Neoletters U+F80F | — | — | — |
| `(10, U+FF030)` | DOMINO TILE HORIZONTAL-00-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF031)` | DOMINO TILE HORIZONTAL-00-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF032)` | DOMINO TILE HORIZONTAL-00-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF033)` | DOMINO TILE HORIZONTAL-01-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF034)` | DOMINO TILE HORIZONTAL-01-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF035)` | DOMINO TILE HORIZONTAL-01-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF036)` | DOMINO TILE HORIZONTAL-02-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF037)` | DOMINO TILE HORIZONTAL-02-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF038)` | DOMINO TILE HORIZONTAL-02-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF039)` | DOMINO TILE HORIZONTAL-03-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF03A)` | DOMINO TILE HORIZONTAL-03-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF03B)` | DOMINO TILE HORIZONTAL-03-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF03C)` | DOMINO TILE HORIZONTAL-04-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF03D)` | DOMINO TILE HORIZONTAL-04-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF03E)` | DOMINO TILE HORIZONTAL-04-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF03F)` | DOMINO TILE HORIZONTAL-05-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF040)` | DOMINO TILE HORIZONTAL-05-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF041)` | DOMINO TILE HORIZONTAL-05-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF042)` | DOMINO TILE HORIZONTAL-06-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF043)` | DOMINO TILE HORIZONTAL-06-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF044)` | DOMINO TILE HORIZONTAL-06-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF045)` | DOMINO TILE HORIZONTAL-07-00 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF046)` | DOMINO TILE HORIZONTAL-07-01 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF047)` | DOMINO TILE HORIZONTAL-07-02 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF048)` | DOMINO TILE HORIZONTAL-07-03 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF049)` | DOMINO TILE HORIZONTAL-07-04 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF04A)` | DOMINO TILE HORIZONTAL-07-05 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF04B)` | DOMINO TILE HORIZONTAL-07-06 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF04C)` | DOMINO TILE HORIZONTAL-07-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF04D)` | DOMINO TILE HORIZONTAL-07-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF04E)` | DOMINO TILE HORIZONTAL-07-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF04F)` | DOMINO TILE HORIZONTAL-08-00 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF050)` | DOMINO TILE HORIZONTAL-08-01 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF051)` | DOMINO TILE HORIZONTAL-08-02 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF052)` | DOMINO TILE HORIZONTAL-08-03 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF053)` | DOMINO TILE HORIZONTAL-08-04 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF054)` | DOMINO TILE HORIZONTAL-08-05 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF055)` | DOMINO TILE HORIZONTAL-08-06 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF056)` | DOMINO TILE HORIZONTAL-08-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF057)` | DOMINO TILE HORIZONTAL-08-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF058)` | DOMINO TILE HORIZONTAL-08-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF059)` | DOMINO TILE HORIZONTAL-09-00 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF05A)` | DOMINO TILE HORIZONTAL-09-01 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF05B)` | DOMINO TILE HORIZONTAL-09-02 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF05C)` | DOMINO TILE HORIZONTAL-09-03 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF05D)` | DOMINO TILE HORIZONTAL-09-04 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF05E)` | DOMINO TILE HORIZONTAL-09-05 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF05F)` | DOMINO TILE HORIZONTAL-09-06 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF060)` | DOMINO TILE HORIZONTAL-09-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF061)` | DOMINO TILE HORIZONTAL-09-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF062)` | DOMINO TILE HORIZONTAL-09-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF063)` | DOMINO TILE VERTICAL-00-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF064)` | DOMINO TILE VERTICAL-00-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF065)` | DOMINO TILE VERTICAL-00-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF066)` | DOMINO TILE VERTICAL-01-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF067)` | DOMINO TILE VERTICAL-01-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF068)` | DOMINO TILE VERTICAL-01-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF069)` | DOMINO TILE VERTICAL-02-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF06A)` | DOMINO TILE VERTICAL-02-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF06B)` | DOMINO TILE VERTICAL-02-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF06C)` | DOMINO TILE VERTICAL-03-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF06D)` | DOMINO TILE VERTICAL-03-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF06E)` | DOMINO TILE VERTICAL-03-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF06F)` | DOMINO TILE VERTICAL-04-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF070)` | DOMINO TILE VERTICAL-04-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF071)` | DOMINO TILE VERTICAL-04-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF072)` | DOMINO TILE VERTICAL-05-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF073)` | DOMINO TILE VERTICAL-05-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF074)` | DOMINO TILE VERTICAL-05-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF075)` | DOMINO TILE VERTICAL-06-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF076)` | DOMINO TILE VERTICAL-06-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF077)` | DOMINO TILE VERTICAL-06-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF078)` | DOMINO TILE VERTICAL-07-00 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF079)` | DOMINO TILE VERTICAL-07-01 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF07A)` | DOMINO TILE VERTICAL-07-02 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF07B)` | DOMINO TILE VERTICAL-07-03 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF07C)` | DOMINO TILE VERTICAL-07-04 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF07D)` | DOMINO TILE VERTICAL-07-05 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF07E)` | DOMINO TILE VERTICAL-07-06 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF07F)` | DOMINO TILE VERTICAL-07-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF080)` | DOMINO TILE VERTICAL-07-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF081)` | DOMINO TILE VERTICAL-07-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF082)` | DOMINO TILE VERTICAL-08-00 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF083)` | DOMINO TILE VERTICAL-08-01 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF084)` | DOMINO TILE VERTICAL-08-02 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF085)` | DOMINO TILE VERTICAL-08-03 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF086)` | DOMINO TILE VERTICAL-08-04 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF087)` | DOMINO TILE VERTICAL-08-05 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF088)` | DOMINO TILE VERTICAL-08-06 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF089)` | DOMINO TILE VERTICAL-08-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF08A)` | DOMINO TILE VERTICAL-08-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF08B)` | DOMINO TILE VERTICAL-08-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF08C)` | DOMINO TILE VERTICAL-09-00 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF08D)` | DOMINO TILE VERTICAL-09-01 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF08E)` | DOMINO TILE VERTICAL-09-02 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF08F)` | DOMINO TILE VERTICAL-09-03 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF090)` | DOMINO TILE VERTICAL-09-04 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF091)` | DOMINO TILE VERTICAL-09-05 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF092)` | DOMINO TILE VERTICAL-09-06 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF093)` | DOMINO TILE VERTICAL-09-07 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF094)` | DOMINO TILE VERTICAL-09-08 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF095)` | DOMINO TILE VERTICAL-09-09 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF0A0)` | VERSION CONTROL BRANCH | Assigned (`char-def`) | Powerline U+E0A0 | — | — | — |
| `(10, U+FF0A1)` | LINE NUMBER SYMBOL | Assigned (`char-def`) | Powerline U+E0A1 | — | — | — |
| `(10, U+FF0A2)` | LOCK SYMBOL | Assigned (`char-def`) | Powerline U+E0A2 | — | — | — |
| `(10, U+FF0A3)` | COLUMN NUMBER SYMBOL | Assigned (`char-def`) | Powerline U+E0A3 | — | — | — |
| `(10, U+FF0B0)` | BLACK RIGHT-POINTING TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline U+E0B0 | — | — | — |
| `(10, U+FF0B1)` | WHITE RIGHT-POINTING TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline U+E0B1 | — | — | — |
| `(10, U+FF0B2)` | BLACK LEFT-POINTING TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline U+E0B2 | — | — | — |
| `(10, U+FF0B3)` | WHITE LEFT-POINTING TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline U+E0B3 | — | — | — |
| `(10, U+FF0B4)` | BLACK RIGHT-POINTING SEMICIRCULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0B4 | — | — | — |
| `(10, U+FF0B5)` | WHITE RIGHT-POINTING SEMICIRCULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0B5 | — | — | — |
| `(10, U+FF0B6)` | BLACK LEFT-POINTING SEMICIRCULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0B6 | — | — | — |
| `(10, U+FF0B7)` | WHITE LEFT-POINTING SEMICIRCULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0B7 | — | — | — |
| `(10, U+FF0B8)` | BLACK LOWER LEFT TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0B8 | — | — | — |
| `(10, U+FF0B9)` | WHITE LOWER LEFT TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0B9 | — | — | — |
| `(10, U+FF0BA)` | BLACK LOWER RIGHT TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0BA | — | — | — |
| `(10, U+FF0BB)` | WHITE LOWER RIGHT TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0BB | — | — | — |
| `(10, U+FF0BC)` | BLACK UPPER LEFT TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0BC | — | — | — |
| `(10, U+FF0BD)` | WHITE UPPER LEFT TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0BD | — | — | — |
| `(10, U+FF0BE)` | BLACK UPPER RIGHT TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0BE | — | — | — |
| `(10, U+FF0BF)` | WHITE UPPER RIGHT TRIANGULAR PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0BF | — | — | — |
| `(10, U+FF0C0)` | BLACK RIGHT-POINTING FLAMES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C0 | — | — | — |
| `(10, U+FF0C1)` | WHITE RIGHT-POINTING FLAMES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C1 | — | — | — |
| `(10, U+FF0C2)` | BLACK LEFT-POINTING FLAMES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C2 | — | — | — |
| `(10, U+FF0C3)` | WHITE LEFT-POINTING FLAMES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C3 | — | — | — |
| `(10, U+FF0C4)` | SMALL RIGHT-POINTING SQUARES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C4 | — | — | — |
| `(10, U+FF0C5)` | SMALL LEFT-POINTING SQUARES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C5 | — | — | — |
| `(10, U+FF0C6)` | MEDIUM RIGHT-POINTING SQUARES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C6 | — | — | — |
| `(10, U+FF0C7)` | MEDIUM LEFT-POINTING SQUARES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C7 | — | — | — |
| `(10, U+FF0C8)` | BLACK RIGHT-POINTING ICICLES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0C8 | — | — | — |
| `(10, U+FF0C9)` | WHITE RIGHT-POINTING ICICLES PATH SEPARATOR | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF0CA)` | BLACK LEFT-POINTING ICICLES PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0CA | — | — | — |
| `(10, U+FF0CB)` | WHITE LEFT-POINTING ICICLES PATH SEPARATOR | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF0CC)` | BLACK RIGHT-POINTING HEXAGONS PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0CC | — | — | — |
| `(10, U+FF0CD)` | WHITE RIGHT-POINTING HEXAGONS PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0CD | — | — | — |
| `(10, U+FF0CE)` | BLACK ISOMETRIC RIGHT-POINTING BUILDING BLOCK PATH SEP. | Assigned (`char-def`) | Powerline Extra U+E0CE | — | — | — |
| `(10, U+FF0CF)` | BLACK ISOMETRIC UP-POINTING BUILDING BLOCK PATH SEP. | Assigned (`char-def`) | Powerline Extra U+E0CF | — | — | — |
| `(10, U+FF0D0)` | WHITE BUILDING BLOCK STUDS PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0D0 | — | — | — |
| `(10, U+FF0D1)` | BLACK RIGHT-POINTING BUILDING BLOCK PATH SEPARATOR | Assigned (`char-def`) | Powerline Extra U+E0D1 | — | — | — |
| `(10, U+FF0D2)` | BLACK RIGHT-POINTING ISOMETRIC CUBE CORNER PATH SEP. | Assigned (`char-def`) | Powerline Extra U+E0D2 | — | — | — |
| `(10, U+FF0D3)` | WHITE RIGHT-POINTING ISOMETRIC CUBE CORNER PATH SEP. | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF0D4)` | BLACK LEFT-POINTING ISOMETRIC CUBE CORNER PATH SEP. | Assigned (`char-def`) | Powerline Extra U+E0D4 | — | — | — |
| `(10, U+FF0D5)` | WHITE LEFT-POINTING ISOMETRIC CUBE CORNER PATH SEP. | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF0E0)` | COLOR SYMBOL CIRCLE | Assigned (`char-def`) | = white | — | — | — |
| `(10, U+FF0E1)` | COLOR SYMBOL CIRCLE WITH DOT | Assigned (`char-def`) | = yellow | — | — | — |
| `(10, U+FF0E2)` | COLOR SYMBOL CIRCLE WITH ONE SPOKE | Assigned (`char-def`) | = gold | — | — | — |
| `(10, U+FF0E3)` | COLOR SYMBOL CIRCLE WITH LINE | Assigned (`char-def`) | = orange | — | — | — |
| `(10, U+FF0E4)` | COLOR SYMBOL CIRCLE WITH THREE SPOKES | Assigned (`char-def`) | = scarlet | — | — | — |
| `(10, U+FF0E5)` | COLOR SYMBOL CIRCLE WITH CROSS | Assigned (`char-def`) | = red | — | — | — |
| `(10, U+FF0E6)` | COLOR SYMBOL CIRCLE WITH ASTERISK | Assigned (`char-def`) | = infrared | — | — | — |
| `(10, U+FF0E7)` | COLOR SYMBOL CIRCLE WITH INNER CIRCLE | Assigned (`char-def`) | = warm white | — | — | — |
| `(10, U+FF0E8)` | COLOR SYMBOL TRIANGLE | Assigned (`char-def`) | = gray | — | — | — |
| `(10, U+FF0E9)` | COLOR SYMBOL TRIANGLE WITH DOT | Assigned (`char-def`) | = cyan | — | — | — |
| `(10, U+FF0EA)` | COLOR SYMBOL TRIANGLE WITH ONE SPOKE | Assigned (`char-def`) | = aquamarine | — | — | — |
| `(10, U+FF0EB)` | COLOR SYMBOL TRIANGLE WITH LINE | Assigned (`char-def`) | = green | — | — | — |
| `(10, U+FF0EC)` | COLOR SYMBOL TRIANGLE WITH THREE SPOKES | Assigned (`char-def`) | = fawn | — | — | — |
| `(10, U+FF0ED)` | COLOR SYMBOL TRIANGLE WITH CROSS | Assigned (`char-def`) | = brown | — | — | — |
| `(10, U+FF0EE)` | COLOR SYMBOL TRIANGLE WITH ASTERISK | Assigned (`char-def`) | = octarine | — | — | — |
| `(10, U+FF0EF)` | COLOR SYMBOL TRIANGLE WITH INNER TRIANGLE | Assigned (`char-def`) | = transparent | — | — | — |
| `(10, U+FF0F0)` | COLOR SYMBOL SQUARE | Assigned (`char-def`) | = black | — | — | — |
| `(10, U+FF0F1)` | COLOR SYMBOL SQUARE WITH DOT | Assigned (`char-def`) | = magenta | — | — | — |
| `(10, U+FF0F2)` | COLOR SYMBOL SQUARE WITH ONE SPOKE | Assigned (`char-def`) | = purple | — | — | — |
| `(10, U+FF0F3)` | COLOR SYMBOL SQUARE WITH LINE | Assigned (`char-def`) | = violet | — | — | — |
| `(10, U+FF0F4)` | COLOR SYMBOL SQUARE WITH THREE SPOKES | Assigned (`char-def`) | = indigo | — | — | — |
| `(10, U+FF0F5)` | COLOR SYMBOL SQUARE WITH CROSS | Assigned (`char-def`) | = blue | — | — | — |
| `(10, U+FF0F6)` | COLOR SYMBOL SQUARE WITH ASTERISK | Assigned (`char-def`) | = ultraviolet | — | — | — |
| `(10, U+FF0F7)` | COLOR SYMBOL SQUARE WITH INNER SQUARE | Assigned (`char-def`) | = opaque | — | — | — |
| `(10, U+FF0F8)` | COLOR SYMBOL CIRCLE WITH INNER TRIANGLE | Assigned (`char-def`) | = chartreuse | — | — | — |
| `(10, U+FF0F9)` | COLOR SYMBOL CIRCLE WITH INNER SQUARE | Assigned (`char-def`) | = rose | — | — | — |
| `(10, U+FF0FA)` | COLOR SYMBOL TRIANGLE WITH INNER CIRCLE | Assigned (`char-def`) | = chartreuse | — | — | — |
| `(10, U+FF0FB)` | COLOR SYMBOL TRIANGLE WITH INNER SQUARE | Assigned (`char-def`) | = azure | — | — | — |
| `(10, U+FF0FC)` | COLOR SYMBOL SQUARE WITH INNER CIRCLE | Assigned (`char-def`) | = rose | — | — | — |
| `(10, U+FF0FD)` | COLOR SYMBOL SQUARE WITH INNER TRIANGLE | Assigned (`char-def`) | = azure | — | — | — |
| `(10, U+FF0FE)` | COLOR SYMBOL CROSS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF0FF)` | COLOR SYMBOL ASTERISK | Assigned (`char-def`) | — | — | — | — |
| 🟣 Kreative Software Private Use-FF1 — `U+FF100–U+FF1FF` | | | | | | |
| `(10, U+FF100)` | COMMA ELLIPSIS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF101)` | EXCLAMATION ELLIPSIS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF102)` | QUESTION ELLIPSIS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF103)` | EXCLAMATION QUESTION ELLIPSIS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF104)` | QUESTION EXCLAMATION ELLIPSIS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF105)` | INTERROBANG ELLIPSIS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF106)` | JE MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF107)` | ELREY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF108)` | REVERSED INVERTED QUESTION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF109)` | QUARTERCOLON | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF10A)` | FRIENDLY PERIOD | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF10B)` | HALF HYPHEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF10C)` | SUPERSCRIPT FULL STOP | Assigned (`char-def`) | — | — | <super> 002E | — |
| `(10, U+FF10D)` | SUPERSCRIPT COMMA | Assigned (`char-def`) | — | — | <super> 002C | — |
| `(10, U+FF10E)` | SUBSCRIPT FULL STOP | Assigned (`char-def`) | — | — | <sub> 002E | — |
| `(10, U+FF10F)` | SUBSCRIPT COMMA | Assigned (`char-def`) | — | — | <sub> 002C | — |
| `(10, U+FF110)` | VULGAR FRACTION ONE TWELFTH | Assigned (`char-def`) | — | U+00B9⊕2044⊕2081⊕2082 | <fraction> 0031 2044 0031 0032 | — |
| `(10, U+FF111)` | VULGAR FRACTION FIVE TWELFTHS | Assigned (`char-def`) | — | U+2075⊕2044⊕2081⊕2082 | <fraction> 0035 2044 0031 0032 | — |
| `(10, U+FF112)` | VULGAR FRACTION SEVEN TWELFTHS | Assigned (`char-def`) | — | U+2077⊕2044⊕2081⊕2082 | <fraction> 0037 2044 0031 0032 | — |
| `(10, U+FF113)` | VULGAR FRACTION ELEVEN TWELFTHS | Assigned (`char-def`) | — | U+00B9⊕00B9⊕2044⊕2081⊕2082 | <fraction> 0031 0031 2044 0031 0032 | — |
| `(10, U+FF114)` | VULGAR FRACTION ZERO OVER ONE | Assigned (`char-def`) | — | U+2070⊕2044⊕2081 | <fraction> 0030 2044 0031 | — |
| `(10, U+FF115)` | VULGAR FRACTION ONE WHOLE | Assigned (`char-def`) | — | U+00B9⊕2044⊕2081 | <fraction> 0031 2044 0031 | — |
| `(10, U+FF116)` | VULGAR FRACTION ONE OVER ZERO | Assigned (`char-def`) | — | U+00B9⊕2044⊕2080 | <fraction> 0031 2044 0030 | — |
| `(10, U+FF117)` | SUPERSCRIPT NEGATIVE ONE | Assigned (`char-def`) | — | U+207B⊕00B9 | <super> 2212 0031 | — |
| `(10, U+FF118)` | TURNED DIGIT ONE | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF119)` | TURNED DIGIT SEVEN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF11A)` | POSITIVE EXPONENT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF11B)` | NEGATIVE EXPONENT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF11C)` | SUPERSCRIPT GREEK SMALL LETTER PI | Assigned (`char-def`) | — | — | <super> 03C0 | — |
| `(10, U+FF11D)` | SUPERSCRIPT INFINITY | Assigned (`char-def`) | — | — | <super> 221E | — |
| `(10, U+FF11E)` | GREEK SUBSCRIPT SMALL LETTER PI | Assigned (`char-def`) | — | — | <sub> 03C0 | — |
| `(10, U+FF11F)` | SUBSCRIPT INFINITY | Assigned (`char-def`) | — | — | <sub> 221E | — |
| `(10, U+FF120)` | LATIN CAPITAL LETTER G WITH DIAERESIS | Assigned (`char-def`) | — | U+0047+0308 | 0047 0308 | lowercase U+FF121 |
| `(10, U+FF121)` | LATIN SMALL LETTER G WITH DIAERESIS | Assigned (`char-def`) | — | U+0067+0308 | 0067 0308 | uppercase U+FF120; titlecase U+FF120 |
| `(10, U+FF122)` | LATIN CAPITAL LETTER L WITH TILDE | Assigned (`char-def`) | — | U+004C+0303 | 004C 0303 | lowercase U+FF123 |
| `(10, U+FF123)` | LATIN SMALL LETTER L WITH TILDE | Assigned (`char-def`) | — | U+006C+0303 | 006C 0303 | uppercase U+FF122; titlecase U+FF122 |
| `(10, U+FF124)` | LATIN CAPITAL LETTER X WITH MACRON | Assigned (`char-def`) | — | U+0058+0304 | 0058 0304 | lowercase U+FF125 |
| `(10, U+FF125)` | LATIN SMALL LETTER X WITH MACRON | Assigned (`char-def`) | — | U+0078+0304 | 0078 0304 | uppercase U+FF124; titlecase U+FF124 |
| `(10, U+FF126)` | LATIN CAPITAL LETTER N WITH DIAERESIS | Assigned (`char-def`) | — | U+004E+0308 | 004E 0308 | lowercase U+FF127 |
| `(10, U+FF127)` | LATIN SMALL LETTER N WITH DIAERESIS | Assigned (`char-def`) | — | U+006E+0308 | 006E 0308 | uppercase U+FF126; titlecase U+FF126 |
| `(10, U+FF128)` | LATIN CAPITAL LETTER A WITH RING ABOVE AND DIAERESIS | Assigned (`char-def`) | — | U+00C5+0308 | 00C5 0308 | lowercase U+FF129 |
| `(10, U+FF129)` | LATIN SMALL LETTER A WITH RING ABOVE AND DIAERESIS | Assigned (`char-def`) | — | U+00E5+0308 | 00E5 0308 | uppercase U+FF128; titlecase U+FF128 |
| `(10, U+FF12A)` | LATIN CAPITAL LETTER O WITH STROKE AND DIAERESIS | Assigned (`char-def`) | — | U+00D8+0308 | 00D8 0308 | lowercase U+FF12B |
| `(10, U+FF12B)` | LATIN SMALL LETTER O WITH STROKE AND DIAERESIS | Assigned (`char-def`) | — | U+00F8+0308 | 00F8 0308 | uppercase U+FF12A; titlecase U+FF12A |
| `(10, U+FF12C)` | LATIN CAPITAL LETTER MB | Assigned (`char-def`) | — | — | — | lowercase U+FF12D |
| `(10, U+FF12D)` | LATIN SMALL LETTER MB | Assigned (`char-def`) | — | — | — | uppercase U+FF12C; titlecase U+FF12C |
| `(10, U+FF12E)` | LATIN CAPITAL LETTER TRIPLE U | Assigned (`char-def`) | — | — | — | lowercase U+FF12F |
| `(10, U+FF12F)` | LATIN SMALL LETTER TRIPLE U | Assigned (`char-def`) | — | — | — | uppercase U+FF12E; titlecase U+FF12E |
| `(10, U+FF130)` | LATIN CAPITAL LETTER P WITH CIRCUMFLEX | Assigned (`char-def`) | — | U+0050+0302 | 0050 0302 | lowercase U+FF131 |
| `(10, U+FF131)` | LATIN SMALL LETTER P WITH CIRCUMFLEX | Assigned (`char-def`) | — | U+0070+0302 | 0070 0302 | uppercase U+FF130; titlecase U+FF130 |
| `(10, U+FF132)` | LATIN CAPITAL LETTER THORN WITH HORIZONTAL STROKE | Assigned (`char-def`) | — | — | — | lowercase U+FF133 |
| `(10, U+FF133)` | LATIN SMALL LETTER THORN WITH HORIZONTAL STROKE | Assigned (`char-def`) | — | — | — | uppercase U+FF132; titlecase U+FF132 |
| `(10, U+FF134)` | LATIN CAPITAL LETTER THORN WITH DIAGONAL STROKE | Assigned (`char-def`) | — | — | — | lowercase U+FF135 |
| `(10, U+FF135)` | LATIN SMALL LETTER THORN WITH DIAGONAL STROKE | Assigned (`char-def`) | — | — | — | uppercase U+FF134; titlecase U+FF134 |
| `(10, U+FF136)` | LATIN CAPITAL LETTER AT | Assigned (`char-def`) | — | — | — | lowercase U+FF137 |
| `(10, U+FF137)` | LATIN SMALL LETTER AT | Assigned (`char-def`) | — | — | — | uppercase U+FF136; titlecase U+FF136 |
| `(10, U+FF138)` | LATIN CAPITAL LETTER Q WITH CIRCUMFLEX | Assigned (`char-def`) | — | U+0051+0302 | 0051 0302 | lowercase U+FF139 |
| `(10, U+FF139)` | LATIN SMALL LETTER Q WITH CIRCUMFLEX | Assigned (`char-def`) | — | U+0071+0302 | 0071 0302 | uppercase U+FF138; titlecase U+FF138 |
| `(10, U+FF13A)` | LATIN CAPITAL LETTER R WITH TILDE | Assigned (`char-def`) | — | U+0052+0303 | 0052 0303 | lowercase U+FF13B |
| `(10, U+FF13B)` | LATIN SMALL LETTER R WITH TILDE | Assigned (`char-def`) | — | U+0072+0303 | 0072 0303 | uppercase U+FF13A; titlecase U+FF13A |
| `(10, U+FF13C)` | LATIN CAPITAL LETTER RR | Assigned (`char-def`) | — | U+0052⊕0052 | <compat> 0052 0052 | lowercase U+FF13E; titlecase U+FF13D |
| `(10, U+FF13D)` | LATIN CAPITAL LETTER R WITH SMALL LETTER R | Assigned (`char-def`) | — | U+0052⊕0072 | <compat> 0052 0072 | uppercase U+FF13C; lowercase U+FF13E |
| `(10, U+FF13E)` | LATIN SMALL LETTER RR | Assigned (`char-def`) | — | U+0072⊕0072 | <compat> 0072 0072 | uppercase U+FF13C; titlecase U+FF13D |
| `(10, U+FF13F)` | DIAGONAL EXCLAMATION MARK | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF140)` | COOL S | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF141)` | SYMBOL FOR PANSEXUALITY | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF142)` | SMALL CAPITAL Q WITH SMALL CAPITAL V BELOW | Assigned (`char-def`) | Sinclair QL 0x85<br>Moved to U+FFC21 | — | — | — |
| `(10, U+FF143)` | ELECTRONIC SYMBOL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF144)` | MIKIANAN DOLLAR SIGN | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF145)` | HISTERIA SIGN | Assigned (`char-def`) | Histeria! | — | — | — |
| `(10, U+FF160)` | SQUARED DD | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF161)` | SQUARED DS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF162)` | SQUARED FDD | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF163)` | SQUARED HD | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF164)` | SQUARED HDD | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF165)` | SQUARED LO-RES | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF166)` | SQUARED UHF | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF167)` | SQUARED VHF | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF168)` | SQUARED XL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF169)` | SQUARED XS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF16A)` | SQUARED XXL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF16B)` | SQUARED XXS | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF180)` | LAMP | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF181)` | ERASER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF182)` | INTEGRATED CIRCUIT | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF183)` | SKYSCRAPER | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF184)` | SHIBUYA-109 | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF185)` | PELICAN EEL | Assigned (`char-def`) | — | — | — | — |
| `(10, U+FF1A0)` | LATIN CAPITAL LETTER KWAK | Assigned (`char-def`) | RobWords | — | — | lowercase U+FF1A1 |
| `(10, U+FF1A1)` | LATIN SMALL LETTER KWAK | Assigned (`char-def`) | RobWords | — | — | uppercase U+FF1A0; titlecase U+FF1A0 |
| `(10, U+FF1C0)` | DIGNITY | Assigned (`char-def`) | The Simpsons S8E6 | — | — | — |
| `(10, U+FF1E0)` | SYMBOL FOR VOTGIL | Assigned (`char-def`) | Vötgil | — | — | — |
| `(10, U+FF1F0)` | WORTH STEALING | Assigned (`char-def`) | Freefall | — | — | — |

## Unassigned positions inside registered blocks

Positions below belong to a registered KSPUA allocation block but carry no
KSPUA character in the cited source. They are not separate allocations.

- 🟣 Kreative Software Private Use-FF0: `U+FF096`–`U+FF09F`, `U+FF0A4`–`U+FF0AF`, `U+FF0D6`–`U+FF0DF`
- 🟣 Kreative Software Private Use-FF1: `U+FF146`–`U+FF15F`, `U+FF16C`–`U+FF17F`, `U+FF186`–`U+FF19F`, `U+FF1A2`–`U+FF1BF`, `U+FF1C1`–`U+FF1DF`, `U+FF1E1`–`U+FF1EF`, `U+FF1F1`–`U+FF1FF`

## Historical and renamed assignments

Former names and historical destinations are preserved exactly as source
history. A `Moved to U+FFCxx` note points into SPUA-B, which is outside S10
scope; it is recorded as history only and is not registered here.

| S10 coordinate | Source historical note | Allocation |
| :--- | :--- | :--- |
| `(10, U+F60C)` | Former name: `INVERTED LEFT SIMPLE WINDOW DECORATION` | Kreative Software Private Use-F6 |
| `(10, U+F60D)` | Former name: `INVERTED RIGHT SIMPLE WINDOW DECORATION` | Kreative Software Private Use-F6 |
| `(10, U+F60E)` | Former name: `INVERTED LEFT FANCY WINDOW DECORATION` | Kreative Software Private Use-F6 |
| `(10, U+F60F)` | Former name: `INVERTED RIGHT FANCY WINDOW DECORATION` | Kreative Software Private Use-F6 |
| `(10, U+F61B)` | Former name: `BALLOONS` | Kreative Software Private Use-F6 |
| `(10, U+F61C)` | Former name: `CLOUD WITH THUNDER` | Kreative Software Private Use-F6 |
| `(10, U+F61D)` | Former name: `APPLES` | Kreative Software Private Use-F6 |
| `(10, U+F61E)` | Former name: `DIAMONDS` | Kreative Software Private Use-F6 |
| `(10, U+F61F)` | Former name: `BUTTERFLIES` | Kreative Software Private Use-F6 |
| `(10, U+F750)` | Former name: `VULGAR FRACTION ZERO ZEROITHS` | Kreative Software Private Use-F7 |
| `(10, U+F76F)` | Historical destination: `U+FF11C` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F7 |
| `(10, U+F7A1)` | Former name: `MICROWAVE` | Kreative Software Private Use-F7 |
| `(10, U+F7A3)` | Former name: `REFRIDGERATOR` | Kreative Software Private Use-F7 |
| `(10, U+F7A4)` | Former name: `MIXER` | Kreative Software Private Use-F7 |
| `(10, U+F7AF)` | Former name: `SLIDER ICON` | Kreative Software Private Use-F7 |
| `(10, U+F7BC)` | Former name: `THREE LINES RUNNING UPPER LEFT TO LOWER RIGHT` | Kreative Software Private Use-F7 |
| `(10, U+F7C4)` | Former name: `HORIZONTAL LINE WITH CIRCLE ON RIGHT` | Kreative Software Private Use-F7 |
| `(10, U+F7C5)` | Former name: `VERTICAL LINE WITH CIRCLE ON BOTTOM` | Kreative Software Private Use-F7 |
| `(10, U+F7C6)` | Former name: `HORIZONTAL LINE WITH CIRCLE ON LEFT` | Kreative Software Private Use-F7 |
| `(10, U+F7C7)` | Former name: `VERTICAL LINE WITH CIRCLE ON TOP` | Kreative Software Private Use-F7 |
| `(10, U+F7CC)` | Former name: `INVERTED BRICK BLOCK` | Kreative Software Private Use-F7 |
| `(10, U+F810)` | Historical destination: `U+FFCE0` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F811)` | Historical destination: `U+FFCE1` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F812)` | Historical destination: `U+FFCE2` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F813)` | Historical destination: `U+FFCE3` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F820)` | Historical destination: `U+FFCE4` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F821)` | Historical destination: `U+FFCE5` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F822)` | Historical destination: `U+FFCE6` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F823)` | Historical destination: `U+FFCE7` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F824)` | Historical destination: `U+FFCE8` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F825)` | Historical destination: `U+FFCE9` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F826)` | Historical destination: `U+FFCEA` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F827)` | Historical destination: `U+FFCEB` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F828)` | Historical destination: `U+FFCF1` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F829)` | Historical destination: `U+FFCF0` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F82A)` | Historical destination: `U+FFCFA` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F82B)` | Historical destination: `U+FFCFB` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F82C)` | Historical destination: `U+FFCFC` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F82D)` | Historical destination: `U+FFCFD` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F82E)` | Historical destination: `U+FFCFE` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F82F)` | Historical destination: `U+FFCFF` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F84C)` | Historical destination: `U+FFC1C` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F84D)` | Historical destination: `U+FFC1D` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F84E)` | Historical destination: `U+FFC1E` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+F84F)` | Historical destination: `U+FFC1F` (SPUA-B; out of S10 scope) | Kreative Software Private Use-F8 |
| `(10, U+FF142)` | Historical destination: `U+FFC21` (SPUA-B; out of S10 scope) | Kreative Software Private Use-FF1 |
