#!/usr/bin/env python3
import csv
import sys
import os
import re

# ============================================================================
# Migration invariants (RNUR Set 1 -> Set 2 migration; SPUCE-supplied
# allocation map represented in RNUR Set 1)
# ============================================================================
# SPUCE allocations are the red-square records in UNIDATA/S1/Blocks.txt.
# SPUCE does not use RNUR's Set 1 / Set 2 architecture.
SPUCE_ALLOCATIONS = [
    ("Vulcan",            0xEE00, 0xEE2F,  48),
    ("Gallifreyan",       0xEE30, 0xEE5F,  48),
    ("Atlantean",         0xEE60, 0xEE8F,  48),
    ("Valyrian",          0xEE90, 0xEEBF,  48),
    ("Dovahzul",          0xEEC0, 0xEEEF,  48),
    ("Utopian",           0xEEF0, 0xEF0F,  32),
    ("Global Alphabet",   0xEF10, 0xEF3F,  48),
    ("Ditema",            0xEF40, 0xEF6F,  48),
    ("Quốc âm tân tự", 0xEF70, 0xEFFF, 144),
    ("Stylistic Variant Forms", 0xF000, 0xF0FF, 256),
    ("Phonetic Extensions-I", 0xF100, 0xF1FF, 256),
    ("Latin Extended-I", 0xF200, 0xF2FF, 256),
    ("Greek Extended-I", 0xF300, 0xF37F, 128),
    ("Cyrillic Extended-I", 0xF380, 0xF3FF, 128),
    ("Symbols and Punctuation Extended-I", 0xF400, 0xF4BF, 192),
    ("Number Forms Extended-I", 0xF4F0, 0xF5BF, 208),
    ("Miscellaneous Symbols Extended-I", 0xF600, 0xF6FF, 256),
    ("Corporate Symbols", 0xF800, 0xF81F, 32),
    ("Font Specifics", 0xF880, 0xF89F, 32),
    ("Phonetic Extensions-II", 0xF2A00, 0xF2FFF, 1536),
    ("Latin Extended-II", 0xF3000, 0xF33FF, 1024),
    ("Halfwidth and Fullwidth Forms Extended-I", 0xF4E00, 0xF4FFF, 512),
    ("Welsh Bardic", 0xF5000, 0xF502F, 48),
    ("Mifo-Circassian", 0xF5030, 0xF507F, 80),
    ("Formosan", 0xF5080, 0xF50BF, 64),
    ("Pseudo-Kurdish", 0xF50C0, 0xF50EF, 48),
    ("Enochian", 0xF50F0, 0xF510F, 32),
    ("Litterae Ignotae", 0xF5110, 0xF512F, 32),
    ("Theban", 0xF5130, 0xF514F, 32),
    ("Gyorsrovas", 0xF8000, 0xF805F, 96),
    ("Bostani", 0xF8060, 0xF80AF, 80),
    ("New Mong", 0xF80B0, 0xF80FF, 80),
    ("New Akha", 0xF8100, 0xF813F, 64),
    ("Akkhara Muni", 0xF8140, 0xF817F, 64),
    ("New Maori", 0xF8180, 0xF81AF, 48),
    ("Placeholder", 0xF92C0, 0xF941F, 352),
    ("Vexillology Symbols", 0xFF000, 0xFF05F, 96),
    ("Miscellaneous Technical Extended-I", 0xFF060, 0xFF0FF, 160),
    ("Control Pictures Extended-I", 0xFF100, 0xFF16F, 112),
    ("Segmented Display Patterns", 0xFF170, 0xFF1FF, 144),
    ("Dozenal Numerals", 0xFF280, 0xFF28F, 16),
    ("Camp Dozenal Numerals", 0xFF290, 0xFF29F, 16),
    ("Marian Sexagesimal Numerals", 0xFF2C0, 0xFF2FF, 64),
    ("Block Elements Extended-I", 0xFF300, 0xFF3FF, 256),
    ("Box Drawing Extended-I", 0xFF400, 0xFF5BF, 448),
    ("Arrows Extended-I", 0xFF5C0, 0xFF5FF, 64),
    ("Hex Byte Pictures", 0xFF600, 0xFF6FF, 256),
    ("Control Pictures Extended-II", 0xFF700, 0xFF9FF, 768),
    ("Astronomical Symbols", 0xFFA00, 0xFFABF, 192),
    ("Chess Symbols Extended-I", 0xFFAC0, 0xFFBFF, 320),
    ("Arrows Extended-II", 0xFFC00, 0xFFC2F, 48),
    ("Rayalaka Color Symbols", 0xFFC30, 0xFFC4F, 32),
    ("Symbols for Legacy Computing Extended-I", 0xFFC50, 0xFFDFF, 432),
    ("Fragments", 0xFFFC0, 0xFFFEF, 48),
    ("Plane 15 Specials", 0xFFFF0, 0xFFFFF, 16),
    ("Plane 16 Specials", 0x10FFF0, 0x10FFFF, 16),
]
SPUCE_INTERVAL = (0xEE00, 0xEFFF)
SPUCE_INTERVAL_ALLOCATIONS = [
    allocation for allocation in SPUCE_ALLOCATIONS
    if SPUCE_INTERVAL[0] <= allocation[1] <= allocation[2] <= SPUCE_INTERVAL[1]
]
SPUCE_REGISTRY_ALLOCATIONS = [
    # These are the SPUCE entries also represented as rows in set1_master.csv.
    allocation for allocation in SPUCE_ALLOCATIONS
    if allocation[0] in {
        "Vulcan", "Gallifreyan", "Atlantean", "Valyrian", "Dovahzul",
        "Utopian", "Global Alphabet", "Ditema", "Quốc âm tân tự",
        "Miscellaneous Symbols Extended-I", "Enochian", "Litterae Ignotae",
        "Theban", "Control Pictures Extended-II",
    }
]

# RNUR scripts evicted from Set 1, in original order, with original Set 1
# ranges (old_start, old_end) and required Set 2 destinations.
RELOCATED_SCRIPTS = [
    ("Benjamin Franklin's Phonetic Additions", 0xEE00, 0xEE0F, 0xE820, 0xE82F),
    ("Loopiform",                              0xEE10, 0xEE5F, 0xE830, 0xE89F),
    ("Sulat Hiligaynon",                       0xEE90, 0xEEDF, 0xE8A0, 0xE8CF),
    ("Western Script",                         0xEEE0, 0xEF2F, 0xE8D0, 0xE8FA),
    ("Zurjon",                                 0xEF30, 0xEF6F, 0xE8FB, 0xE93A),
    ("Foldian",                                0xEF70, 0xEFAF, 0xE93B, 0xE97A),
    ("Placeholder",                            0xF5C0, 0xF71F, 0xE97B, 0xEADA),
]
RELOCATION_DESTINATION = (0xE820, 0xEADA)

# Set 1 embassy mirrors of the Set 2 relocated scripts. Each entry is
# (script, Set 2 start, Set 2 end, embassy start, embassy end).
EMBASSY_MIRRORS = [
    ("Benjamin Franklin's Phonetic Additions", 0xE820, 0xE82F, 0xF9000, 0xF900F),
    ("Loopiform", 0xE830, 0xE89F, 0xF9010, 0xF907F),
    ("Sulat Hiligaynon", 0xE8A0, 0xE8CF, 0xF9090, 0xF90BF),
    ("Western Script", 0xE8D0, 0xE8FA, 0xF90E0, 0xF910A),
    ("Placeholder", 0xE97B, 0xEADA, 0xF92C0, 0xF941F),
    ("Zurjon", 0xE8FB, 0xE93A, 0xFB130, 0xFB16F),
    ("Foldian", 0xE93B, 0xE97A, 0xFB170, 0xFB1AF),
]
PERMANENT_EMBASSY_RANGES = (
    (0xF9000, 0xF9FFF),
    (0xFB000, 0xFBFFF),
)

# Alternative names used for the displaced scripts in older records.
DISPLACED_NAME_ALIASES = {
    "Benjamin Franklin's Phonetic Additions": ["Franklin Phonetic Alphabet"],
}

# Former Set 1 ??? (PROVISIONAL_RNUR_OPEN_SLOT) reservations that must be
# dissolved into permanent space during the migration: removed from the active
# result, never migrated to Set 2, never recreated as slots/reservations.
FORMER_PROVISIONAL_RANGES = [
    (0xEE60, 0xEE8F),
    (0xEFB0, 0xEFFF),
]

# Unrelated allocations that must survive the migration untouched.
CONSTANTSCRIPT_RANGE = (0xE000, 0xE81F)

# The named 'Placeholder' allocation was relocated from Set 1 (U+F5C0-U+F71F)
# to Set 2 (U+E97B-U+EADA) under the SPUCE allocation update of 2026-10-22.
# Its inclusive size (352 code points) is preserved, and the Set 2 destination
# begins immediately after Foldian (U+E93B-U+E97A).
PLACEHOLDER_SET2_RANGE = (0xE97B, 0xEADA)
PLACEHOLDER_SET1_RANGE = (0xF5C0, 0xF71F)
PLACEHOLDER_SIZE = 352
FOLDIAN_SET2_RANGE = (0xE93B, 0xE97A)

# The current Set 1 layout across the former Placeholder range and adjacent
# provisional space, with Pogi occupying U+F700-U+F76F.
PLACEHOLDER_AREA_LAYOUT = [
    (0xF5C0, 0xF5FF, 'PROVISIONAL_RNUR_OPEN_SLOT'),
    (0xF600, 0xF6FF, 'Miscellaneous Symbols Extended-I'),
    (0xF700, 0xF76F, 'Pogi'),
    (0xF770, 0xF7FF, 'PROVISIONAL_RNUR_OPEN_SLOT'),
]
POGI_RANGE = (0xF700, 0xF76F)
POGI_SIZE = 112
POGI_EMBASSY_MIRROR_RANGE = (0xF9420, 0xF948F)
PERMANENT_EMBASSY_MIRROR_STATUS = 'Permanent Allocation / RNUR Embassy Mirror'
PROVISIONAL_LEASE_STATUS = 'Provisional Lease / Pending Upstream Ratification'
PROVISIONAL_OPEN_STATUS = 'Provisional Allocation / Open for Submission'

# The full Set 1 areas that are or were charted as ??? territory. A named RNUR
# allocation inside one of these areas must be a provisional lease; upstream
# allocations and the remaining unallocated slots keep their own statuses.
PROVISIONAL_SET1_ZONES = [
    (0xF5C0, 0xF5FF),
    (0xF700, 0xF7FF),
    (0xF820, 0xF87F),
    (0xF1D00, 0xF1EFF),
    (0xF26B0, 0xF26FF),
    (0xF28E0, 0xF28FF),
    (0xF2960, 0xF29FF),
    (0xF3400, 0xF4DFF),
    (0xF5150, 0xF7FFF),
    (0xF81B0, 0xF8FFF),
    (0xFA000, 0xFAFFF),
    (0xFC000, 0xFDFFF),
    (0xFF200, 0xFF27F),
    (0xFF2A0, 0xFF2BF),
    (0xFFE00, 0xFFEFF),
    (0xFFF00, 0xFFFBF),
    (0x100000, 0x10FFEF),
]

# BMP provisional open slots (PROVISIONAL_RNUR_OPEN_SLOT). These are defensive
# ??? territory eligible for clean Set 2 relocation routing, so they are Tier B
# by definition (Tier A is "Non-Provisional"). The specification must never
# re-list them under Tier A, or the classification contradiction returns.
TIER_B_BMP_PROVISIONAL_RANGES = [
    (0xF5C0, 0xF5FF),
    (0xF820, 0xF87F),
]

def parse_hex(hex_str):
    """Converts a Unicode code point string (e.g., 'U+EE00', 'EE00', '0xEE00') into an integer."""
    clean_str = hex_str.upper().replace('U+', '').replace('0X', '').strip()
    return int(clean_str, 16)

def check_overlap(start1, end1, start2, end2):
    """Returns True if two code point ranges overlap."""
    return max(start1, start2) <= min(end1, end2)

def inclusive_size(start, end):
    """Inclusive code point count of a range (end - start + 1)."""
    return end - start + 1

def load_registry_rows(base_dir):
    """Loads every row from both registry CSV sheets as parsed dictionaries."""
    rows = []
    for name in ('set1_master.csv', 'set2_sandbox.csv'):
        path = os.path.join(base_dir, 'data', name)
        with open(path, 'r', encoding='utf-8') as f:
            for line_num, row in enumerate(csv.DictReader(f), start=2):
                row['_file'] = name
                row['_line'] = line_num
                row['_set'] = int(row['Set_Number'])
                row['_start'] = parse_hex(row['Start_Code_Point'])
                row['_end'] = parse_hex(row['End_Code_Point'])
                row['_name'] = row.get('Script_Name') or row.get('Project_Name') or "UNKNOWN_ITEM"
                rows.append(row)
    return rows

def load_blocks(path):
    """Parses a Blocks.txt-style file into (start, end, name) tuples."""
    blocks = []
    pattern = re.compile(r'^([0-9A-Fa-f]+)\.\.([0-9A-Fa-f]+);\s*(.+?)\s*$')
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.startswith('#'):
                continue
            m = pattern.match(line.rstrip('\n'))
            if m:
                blocks.append((int(m.group(1), 16), int(m.group(2), 16), m.group(3)))
    return blocks

def roadmap_has_range(text, name, start, end):
    """
    True when a roadmap grid charts `name` over the inclusive range start..end.
    A single label like 'Vulcan (EE00-EE2F)' matches directly; labels split
    across grid rows (e.g. 'Utopian (EEF0-EEFF)' + 'Utopian (EF00-EF0F)')
    match when consecutive lines starting at `start` chain to `end`.
    """
    if f"{name} ({start:04X}-{end:04X})" in text:
        return True
    candidates = [ln for ln in text.splitlines()
                  if name in ln and '(' in ln and '-' in ln]
    starts = f"({start:04X}-"
    ends = f"-{end:04X})"
    for i, ln in enumerate(candidates):
        if starts in ln:
            for j in range(i, min(i + 40, len(candidates))):
                if ends in candidates[j]:
                    return True
    return False

def check_migration_invariants(base_dir):
    """
    Enforces the Set 1 -> Set 2 migration and SPUCE replacement invariants:

    1.  Overlapping allocations within a registry are rejected (also covered
        by run_full_database_scan).
    2.  Inclusive range sizes (end - start + 1) match the supplied mapping.
    3.  No missing or duplicated active allocations among the required sets.
    4.  The nine SPUCE allocations cover U+EE00..U+EFFF exactly.
    5.  No stale active Set 1 allocation for the seven relocated scripts.
    6.  Set 2 destinations are exact, ordered, and contiguous, including
        Placeholder after the six scripts displaced from U+EE00..U+EFFF.
    7.  The ??? reservations are not relocated into Set 2.
    8.  Former provisional RNUR reservation records are removed.
    9.  ConstantScript and other Set 2 allocations are not disturbed.
    10. All red-square SPUCE blocks and embassy mirrors match their tables.
    11. Roadmaps, CSV files, block files, and the specification agree.
    12. The governance distinction is explicit: SPUCE supplies the incoming
        allocation definitions, while RNUR owns the Set 1 / Set 2 architecture
        (no artifact may describe SPUCE as using RNUR's sets).
    """
    errors = []

    def fail(msg):
        errors.append(msg)
        print(f"[-] MIGRATION INVARIANT VIOLATION: {msg}")

    try:
        rows = load_registry_rows(base_dir)
    except Exception as e:
        fail(f"could not load registry rows: {e}")
        return False

    s1 = [r for r in rows if r['_set'] == 1]
    s2 = [r for r in rows if r['_set'] == 2]

    # A Set 1 RNUR script in any ??? zone is provisional and must be routed
    # through the same upstream-collision policy. The embassy OPEN_SLOT ranges
    # are deliberately outside these zones.
    for row in s1:
        overlaps_provisional_zone = any(
            check_overlap(row['_start'], row['_end'], zone_start, zone_end)
            for zone_start, zone_end in PROVISIONAL_SET1_ZONES
        )
        if not overlaps_provisional_zone:
            continue
        if row['_name'] == 'PROVISIONAL_RNUR_OPEN_SLOT':
            if row.get('Status') != PROVISIONAL_OPEN_STATUS:
                fail(f"Set 1 ??? slot U+{row['_start']:04X}-U+{row['_end']:04X} "
                     f"has unexpected status {row.get('Status')!r}")
        elif row.get('Status') != 'SPUCE Allocation' \
                and row.get('Status') != PROVISIONAL_LEASE_STATUS:
            fail(f"Set 1 allocation '{row['_name']}' in ??? territory must use "
                 f"status {PROVISIONAL_LEASE_STATUS!r} unless it is an upstream SPUCE allocation")

    provisional_open_rows = [
        r for r in s1 if r['_name'] == 'PROVISIONAL_RNUR_OPEN_SLOT'
    ]
    for reserved in provisional_open_rows:
        for allocation in s1:
            if allocation is reserved or allocation['_name'] == 'PROVISIONAL_RNUR_OPEN_SLOT':
                continue
            if check_overlap(reserved['_start'], reserved['_end'],
                             allocation['_start'], allocation['_end']):
                fail(f"Set 1 ??? slot U+{reserved['_start']:04X}-"
                     f"U+{reserved['_end']:04X} overlaps registered allocation "
                     f"'{allocation['_name']}'; split the slot around the allocation")

    # --- (2)(3) SPUCE rows represented in the Set 1 CSV: exact, sized, unique ---
    for name, exp_s, exp_e, exp_size in SPUCE_REGISTRY_ALLOCATIONS:
        matches = [r for r in s1 if r['_name'] == name]
        if len(matches) != 1:
            fail(f"Set 1 must contain exactly one '{name}' allocation; found {len(matches)}")
            continue
        r = matches[0]
        if (r['_start'], r['_end']) != (exp_s, exp_e):
            fail(f"'{name}' range is {r['Start_Code_Point']}-{r['End_Code_Point']}, "
                 f"expected U+{exp_s:04X}-U+{exp_e:04X}")
        if inclusive_size(r['_start'], r['_end']) != exp_size:
            fail(f"'{name}' inclusive size is {inclusive_size(r['_start'], r['_end'])}, "
                 f"expected {exp_size}")

    # --- (4) exact coverage of U+EE00..U+EFFF ---
    lo, hi = SPUCE_INTERVAL
    covering = [r for r in s1 if check_overlap(r['_start'], r['_end'], lo, hi)]
    covered = sorted((r['_start'], r['_end']) for r in covering)
    expected = sorted((s, e) for _, s, e, _ in SPUCE_INTERVAL_ALLOCATIONS)
    if covered != expected:
        fail(f"Set 1 rows covering U+{lo:04X}-U+{hi:04X} are {[(f'{a:04X}', f'{b:04X}') for a, b in covered]}, "
             f"expected the nine SPUCE ranges {[(f'{a:04X}', f'{b:04X}') for a, b in expected]}")
    else:
        cursor = lo
        for _, s, e, _ in sorted(SPUCE_INTERVAL_ALLOCATIONS, key=lambda t: t[1]):
            if s != cursor:
                fail(f"SPUCE coverage gap/overlap at U+{cursor:04X} (next range starts U+{s:04X})")
                break
            cursor = e + 1
        if cursor - 1 != hi:
            fail(f"SPUCE coverage ends at U+{cursor - 1:04X}, expected U+{hi:04X}")

    # --- (5) no stale Set 1 record for the displaced scripts ---
    displaced = set()
    for name, old_s, old_e, _, _ in RELOCATED_SCRIPTS:
        displaced.add(name)
        displaced.update(DISPLACED_NAME_ALIASES.get(name, []))
    for r in s1:
        if r['_name'] in displaced:
            fail(f"stale Set 1 allocation for displaced script '{r['_name']}' "
                 f"({r['Start_Code_Point']}-{r['End_Code_Point']}, line {r['_line']})")

    # --- (8) former ??? reservation records removed ---
    for old_s, old_e in FORMER_PROVISIONAL_RANGES:
        for r in s1:
            looks_provisional = 'PROVISIONAL' in r['_name'].upper() or '???' in r['_name']
            if looks_provisional and check_overlap(r['_start'], r['_end'], old_s, old_e):
                fail(f"former ??? reservation U+{old_s:04X}-U+{old_e:04X} still present in "
                     f"{r['_file']} line {r['_line']} as '{r['_name']}'")

    # --- (7) ??? never migrated into Set 2 ---
    for r in s2:
        lname = r['_name'].upper()
        if '???' in r['_name'] or 'PROVISIONAL' in lname:
            fail(f"Set 2 contains a ??? / provisional reservation record: "
                 f"{r['_file']} line {r['_line']} ('{r['_name']}')")

    # --- (9) ConstantScript unchanged and unconflicted ---
    const = [r for r in s2 if r['_name'] == 'Constantscript']
    if len(const) != 1:
        fail(f"Set 2 must contain exactly one Constantscript allocation; found {len(const)}")
    else:
        c = const[0]
        if (c['_start'], c['_end']) != CONSTANTSCRIPT_RANGE:
            fail(f"Constantscript moved: {c['Start_Code_Point']}-{c['End_Code_Point']}, "
                 f"expected U+{CONSTANTSCRIPT_RANGE[0]:04X}-U+{CONSTANTSCRIPT_RANGE[1]:04X}")

    # --- (6) Set 2 relocations: exact, sized, ordered, contiguous ---
    for name, old_s, old_e, new_s, new_e in RELOCATED_SCRIPTS:
        matches = [r for r in s2 if r['_name'] == name]
        if len(matches) != 1:
            fail(f"Set 2 must contain exactly one '{name}' allocation; found {len(matches)}")
            continue
        r = matches[0]
        if (r['_start'], r['_end']) != (new_s, new_e):
            fail(f"Set 2 '{name}' range is {r['Start_Code_Point']}-{r['End_Code_Point']}, "
                 f"expected U+{new_s:04X}-U+{new_e:04X}")
            continue
        old_size = inclusive_size(old_s, old_e)
        new_size = inclusive_size(new_s, new_e)
        # Intentional size changes on relocation: Loopiform expanded 80 -> 112,
        # Sulat Hiligaynon shrunk 80 -> 48, Western Script shrunk 80 -> 43;
        # other scripts preserve size.
        expected_sizes = {'Loopiform': (80, 112), 'Sulat Hiligaynon': (80, 48),
                          'Western Script': (80, 43)}
        if name in expected_sizes:
            exp_old, exp_new = expected_sizes[name]
            if old_size != exp_old or new_size != exp_new:
                fail(f"Set 2 '{name}' expected {exp_new} (from {exp_old}), got {new_size} (from {old_size})")
        elif new_size != old_size:
            fail(f"Set 2 '{name}' inclusive size {new_size} != original {old_size}")
    relocated_rows = sorted(
        (r for r in s2 if r['_name'] in displaced),
        key=lambda r: r['_start'])
    expected_order = [name for name, *_ in RELOCATED_SCRIPTS]
    if [r['_name'] for r in relocated_rows] != expected_order:
        fail("Set 2 relocation order does not preserve the original Set 1 order: "
             f"got {[r['_name'] for r in relocated_rows]}")
    if relocated_rows:
        if relocated_rows[0]['_start'] != RELOCATION_DESTINATION[0]:
            fail(f"relocations must begin at U+{RELOCATION_DESTINATION[0]:04X}")
        prev_end = relocated_rows[0]['_end']
        for r in relocated_rows[1:]:
            if r['_start'] != prev_end + 1:
                fail(f"gap/overlap between relocations at U+{prev_end:04X}/U+{r['_start']:04X} "
                     f"('{r['_name']}')")
                break
            prev_end = r['_end']
        if prev_end != RELOCATION_DESTINATION[1]:
            fail(f"relocations must end at U+{RELOCATION_DESTINATION[1]:04X}, "
                 f"ended at U+{prev_end:04X}")
        if not all(CONSTANTSCRIPT_RANGE[1] < r['_start'] for r in relocated_rows):
            fail("a Set 2 relocation overlaps Constantscript")

    # --- Pogi provisional Set 1 allocation ---
    pogi_rows = [r for r in s1 if r['_name'] == 'Pogi']
    if len(pogi_rows) != 1:
        fail(f"Set 1 must contain exactly one 'Pogi' allocation; found {len(pogi_rows)}")
    else:
        pogi = pogi_rows[0]
        if (pogi['_start'], pogi['_end']) != POGI_RANGE:
            fail(f"Set 1 'Pogi' range is {pogi['Start_Code_Point']}-{pogi['End_Code_Point']}, "
                 f"expected U+{POGI_RANGE[0]:04X}-U+{POGI_RANGE[1]:04X}")
        if inclusive_size(pogi['_start'], pogi['_end']) != POGI_SIZE:
            fail(f"Set 1 'Pogi' inclusive size is "
                 f"{inclusive_size(pogi['_start'], pogi['_end'])}, expected {POGI_SIZE}")
        if pogi.get('Author') != 'NONE' or pogi.get('Status') != PROVISIONAL_LEASE_STATUS \
                or pogi.get('Flags') != 'NONE':
            fail("Set 1 'Pogi' metadata must use Author NONE, status "
                 f"{PROVISIONAL_LEASE_STATUS!r}, and Flags NONE")
        description = (pogi.get('Description') or '').lower()
        if 'abugida' not in description or 'indonesian' not in description \
                or 'malay' not in description:
            fail("Set 1 'Pogi' description must identify it as an abugida intended "
                 "for Indonesian and Malay")

    pogi_mirror_rows = [
        r for r in s1 if r['_name'] == 'Pogi (RNUR Embassy Mirror)'
    ]
    if len(pogi_mirror_rows) != 1:
        fail("Set 1 must contain exactly one Pogi RNUR embassy mirror")
    else:
        mirror = pogi_mirror_rows[0]
        if (mirror['_start'], mirror['_end']) != POGI_EMBASSY_MIRROR_RANGE:
            fail("Pogi RNUR embassy mirror must occupy "
                 f"U+{POGI_EMBASSY_MIRROR_RANGE[0]:04X}-"
                 f"U+{POGI_EMBASSY_MIRROR_RANGE[1]:04X}")
        if mirror.get('Author') != 'RNUR' or \
                mirror.get('Status') != PERMANENT_EMBASSY_MIRROR_STATUS or \
                mirror.get('Flags') != 'NONE':
            fail("Pogi RNUR embassy mirror must be a permanent RNUR mirror record")

    for embassy_start, embassy_end in PERMANENT_EMBASSY_RANGES:
        rows = sorted(
            (r for r in s1 if check_overlap(
                r['_start'], r['_end'], embassy_start, embassy_end)),
            key=lambda r: r['_start'])
        cursor = embassy_start
        for row in rows:
            if row['_start'] != cursor:
                fail(f"RNUR embassy range U+{embassy_start:04X}-"
                     f"U+{embassy_end:04X} has a gap or overlap at "
                     f"U+{cursor:04X}")
                break
            if row['_name'] == 'OPEN_SLOT':
                if row.get('Status') != \
                        'Permanent Allocation / Open for Submission':
                    fail("unallocated RNUR embassy space must remain permanent "
                         "and open for submission")
            elif row.get('Status') != PERMANENT_EMBASSY_MIRROR_STATUS:
                fail(f"RNUR embassy allocation '{row['_name']}' must use the "
                     "permanent embassy mirror status")
            cursor = row['_end'] + 1
        if cursor != embassy_end + 1:
            fail(f"RNUR embassy range U+{embassy_start:04X}-"
                 f"U+{embassy_end:04X} is not completely represented in "
                 "set1_master.csv")

    # Every RNUR Set 1 script entered as a provisional lease follows the same
    # upstream-collision policy, not only Pogi.
    for row in s1:
        if row.get('Status') != PROVISIONAL_LEASE_STATUS:
            continue
        description = (row.get('Description') or '').lower()
        if any(term not in description for term in
               ('upstream', 'overlapping allocation', 'set 2', 'relocat')):
            fail(f"Provisional Set 1 allocation '{row['_name']}' must document "
                 "upstream priority, overlapping-allocation eviction, and Set 2 relocation")

    # --- named Placeholder allocation: relocated from Set 1 to Set 2 ---
    ph_s2 = [r for r in s2 if r['_name'] == 'Placeholder']
    if len(ph_s2) != 1:
        fail(f"Set 2 must contain exactly one 'Placeholder' allocation; found {len(ph_s2)}")
    else:
        r = ph_s2[0]
        if (r['_start'], r['_end']) != PLACEHOLDER_SET2_RANGE:
            fail(f"Set 2 'Placeholder' range is {r['Start_Code_Point']}-{r['End_Code_Point']}, "
                 f"expected U+{PLACEHOLDER_SET2_RANGE[0]:04X}-U+{PLACEHOLDER_SET2_RANGE[1]:04X}")
        if inclusive_size(r['_start'], r['_end']) != PLACEHOLDER_SIZE:
            fail(f"Set 2 'Placeholder' inclusive size is "
                 f"{inclusive_size(r['_start'], r['_end'])}, expected {PLACEHOLDER_SIZE}")
        if inclusive_size(*PLACEHOLDER_SET1_RANGE) != PLACEHOLDER_SIZE:
            fail(f"former Set 1 'Placeholder' range size is "
                 f"{inclusive_size(*PLACEHOLDER_SET1_RANGE)}, expected {PLACEHOLDER_SIZE}")
        if r['_start'] != FOLDIAN_SET2_RANGE[1] + 1:
            fail("Set 2 'Placeholder' must begin immediately after Foldian "
                 f"(U+{FOLDIAN_SET2_RANGE[1]:04X})")
        for other in s2:
            if other is r:
                continue
            if check_overlap(r['_start'], r['_end'], other['_start'], other['_end']):
                fail(f"Set 2 'Placeholder' overlaps '{other['_name']}' "
                     f"({other['Start_Code_Point']}-{other['End_Code_Point']})")
    if any(r['_name'] == 'Placeholder' for r in s1):
        fail("'Placeholder' must not remain a Set 1 allocation after the relocation")
    for r in s1:
        if (r['_start'], r['_end']) == PLACEHOLDER_SET1_RANGE:
            fail(f"Set 1 still records the vacated 'Placeholder' range "
                 f"U+{PLACEHOLDER_SET1_RANGE[0]:04X}-U+{PLACEHOLDER_SET1_RANGE[1]:04X}")

    # --- the former Placeholder area and Pogi continuation are contiguous ---
    cursor = PLACEHOLDER_SET1_RANGE[0]
    for sub_s, sub_e, sub_name in PLACEHOLDER_AREA_LAYOUT:
        matches = [r for r in s1 if (r['_start'], r['_end']) == (sub_s, sub_e)]
        if len(matches) != 1:
            fail(f"Set 1 must contain exactly one '{sub_name}' allocation at "
                 f"U+{sub_s:04X}-U+{sub_e:04X}; found {len(matches)}")
        else:
            row = matches[0]
            if row['_name'] != sub_name:
                fail(f"Set 1 range U+{sub_s:04X}-U+{sub_e:04X} is named "
                     f"'{row['_name']}', expected '{sub_name}'")
            if sub_name == 'PROVISIONAL_RNUR_OPEN_SLOT':
                if row.get('Status') != 'Provisional Allocation / Open for Submission':
                    fail(f"Set 1 '???' range U+{sub_s:04X}-U+{sub_e:04X} has status "
                         f"'{row.get('Status')}', expected 'Provisional Allocation / Open for Submission'")
                if 'Placeholder' in (row.get('Description') or ''):
                    fail(f"Set 1 '???' range U+{sub_s:04X}-U+{sub_e:04X} still carries "
                         "the former Placeholder description")
            elif sub_name == 'Miscellaneous Symbols Extended-I':
                if row.get('Author') != 'SPUCE' or row.get('Status') != 'SPUCE Allocation' \
                        or row.get('Flags') != 'SPUCE':
                    fail(f"Set 1 range U+{sub_s:04X}-U+{sub_e:04X} ('{sub_name}') is not "
                         f"recorded as a SPUCE allocation (author/status/flags: "
                         f"{row.get('Author')!r}/{row.get('Status')!r}/{row.get('Flags')!r})")
        if sub_s != cursor:
            fail(f"Set 1 subdivision gap/overlap at U+{cursor:04X} "
                 f"(next range starts U+{sub_s:04X})")
        cursor = sub_e + 1
    if cursor - 1 != PLACEHOLDER_AREA_LAYOUT[-1][1]:
        fail(f"Set 1 layout ends at U+{cursor - 1:04X}, expected "
             f"U+{PLACEHOLDER_AREA_LAYOUT[-1][1]:04X}")

    # --- (10) block files consistent with the CSV registries ---
    s1_blocks_path = os.path.join(base_dir, 'UNIDATA', 'S1', 'Blocks.txt')
    s2_blocks_path = os.path.join(base_dir, 'UNIDATA', 'S2', 'Blocks.txt')
    try:
        s1_blocks = load_blocks(s1_blocks_path)
        s2_blocks = load_blocks(s2_blocks_path)
    except Exception as e:
        fail(f"could not parse block files: {e}")
        return False

    for name, exp_s, exp_e, exp_size in SPUCE_ALLOCATIONS:
        if inclusive_size(exp_s, exp_e) != exp_size:
            fail(f"SPUCE mapping '{name}' has incorrect inclusive size")
        if (exp_s, exp_e, name) not in s1_blocks:
            fail(f"UNIDATA/S1/Blocks.txt missing block '{name}' "
                 f"({exp_s:04X}..{exp_e:04X})")
    for name, old_s, old_e, new_s, new_e in RELOCATED_SCRIPTS:
        if any(s <= old_e and old_s <= e and n == name for s, e, n in s1_blocks):
            fail(f"UNIDATA/S1/Blocks.txt still maps displaced '{name}' "
                 f"({old_s:04X}..{old_e:04X}) in Set 1")
        if (new_s, new_e, name) not in s2_blocks:
            fail(f"UNIDATA/S2/Blocks.txt missing block '{name}' "
                 f"({new_s:04X}..{new_e:04X})")
    for old_s, old_e in FORMER_PROVISIONAL_RANGES:
        for s, e, n in s1_blocks:
            if (s, e) == (old_s, old_e) and 'PROVISIONAL' in n.upper():
                fail(f"UNIDATA/S1/Blocks.txt still carries the former ??? reservation "
                     f"{old_s:04X}..{old_e:04X}")
        for s, e, n in s2_blocks:
            if 'PROVISIONAL' in n.upper() and check_overlap(s, e, old_s, old_e) \
                    and not check_overlap(s, e, lo, hi):
                fail(f"UNIDATA/S2/Blocks.txt carries a provisional record derived from "
                     f"the former ??? reservation {old_s:04X}..{old_e:04X}")
    if (CONSTANTSCRIPT_RANGE[0], CONSTANTSCRIPT_RANGE[1], 'Constantscript') not in s2_blocks:
        fail("UNIDATA/S2/Blocks.txt missing the Constantscript block")
    if any(n == 'OPEN_SLOT' and s == 0xE820 for s, e, n in s2_blocks):
        fail("UNIDATA/S2/Blocks.txt still reports U+E820.. as open space")
    if (0xEADB, 0xF8FF, 'OPEN_SLOT') not in s2_blocks:
        fail("UNIDATA/S2/Blocks.txt should keep U+EADB..U+F8FF as OPEN_SLOT")
    if (PLACEHOLDER_SET2_RANGE[0], PLACEHOLDER_SET2_RANGE[1], 'Placeholder') not in s2_blocks:
        fail("UNIDATA/S2/Blocks.txt missing the relocated 'Placeholder' block "
             f"({PLACEHOLDER_SET2_RANGE[0]:04X}..{PLACEHOLDER_SET2_RANGE[1]:04X})")
    for s, e, n in s1_blocks:
        if n == 'Placeholder' and check_overlap(s, e, *PLACEHOLDER_SET1_RANGE):
            fail("UNIDATA/S1/Blocks.txt still maps a named 'Placeholder' block over "
                 f"the vacated range ({s:04X}..{e:04X})")
    if any(s == PLACEHOLDER_SET1_RANGE[0] and e == PLACEHOLDER_SET1_RANGE[1]
           for s, e, n in s1_blocks):
        fail("UNIDATA/S1/Blocks.txt still maps the vacated Placeholder range "
             f"{PLACEHOLDER_SET1_RANGE[0]:04X}..{PLACEHOLDER_SET1_RANGE[1]:04X}")
    for sub_s, sub_e, sub_name in PLACEHOLDER_AREA_LAYOUT:
        if (sub_s, sub_e, sub_name) not in s1_blocks:
            fail(f"UNIDATA/S1/Blocks.txt missing the current Set 1 layout block '{sub_name}' "
                 f"({sub_s:04X}..{sub_e:04X})")
    for row in s1:
        if row.get('Status') == PROVISIONAL_LEASE_STATUS \
                and (row['_start'], row['_end'], row['_name']) not in s1_blocks:
            fail(f"UNIDATA/S1/Blocks.txt missing provisional Set 1 allocation "
                 f"'{row['_name']}' ({row['_start']:04X}..{row['_end']:04X})")

    mirror_relocations = {
        (name, set2_start, set2_end)
        for name, set2_start, set2_end, _, _ in EMBASSY_MIRRORS
    }
    relocated_destinations = {
        (name, set2_start, set2_end)
        for name, _, _, set2_start, set2_end in RELOCATED_SCRIPTS
    }
    if mirror_relocations != relocated_destinations:
        fail("embassy mirror table must cover every relocated Set 2 allocation exactly")
    embassy_ranges = []
    for name, set2_start, set2_end, embassy_start, embassy_end in EMBASSY_MIRRORS:
        if inclusive_size(set2_start, set2_end) != inclusive_size(embassy_start, embassy_end):
            fail(f"embassy mirror for '{name}' does not preserve its Set 2 range size")
        if not (0xF9000 <= embassy_start <= embassy_end <= 0xF9FFF
                or 0xFB000 <= embassy_start <= embassy_end <= 0xFBFFF):
            fail(f"embassy mirror for '{name}' is outside RNUR embassy space")
        block_name = name if name == 'Placeholder' else \
            f"{name} (RNUR Embassy Space in SPUCE)"
        if (embassy_start, embassy_end, block_name) not in s1_blocks:
            fail(f"UNIDATA/S1/Blocks.txt missing embassy mirror for '{name}' "
                 f"({embassy_start:04X}..{embassy_end:04X})")
        embassy_ranges.append((embassy_start, embassy_end, name))
        registry_name = block_name if name != 'Placeholder' else \
            'Placeholder (RNUR Embassy Mirror)'
        registry_rows = [
            row for row in s1
            if row['_name'] == registry_name
            and (row['_start'], row['_end']) == (embassy_start, embassy_end)
        ]
        if len(registry_rows) != 1 or registry_rows[0].get('Status') != \
                PERMANENT_EMBASSY_MIRROR_STATUS:
            fail(f"data/set1_master.csv missing permanent embassy mirror for "
                 f"'{name}' ({embassy_start:04X}..{embassy_end:04X})")

    pogi_mirror_name = 'Pogi (RNUR Embassy Mirror)'
    if (POGI_EMBASSY_MIRROR_RANGE[0], POGI_EMBASSY_MIRROR_RANGE[1],
            pogi_mirror_name) not in s1_blocks:
        fail("UNIDATA/S1/Blocks.txt missing the Pogi RNUR embassy mirror")
    if inclusive_size(*POGI_RANGE) != \
            inclusive_size(*POGI_EMBASSY_MIRROR_RANGE):
        fail("Pogi RNUR embassy mirror does not preserve the allocation size")
    embassy_ranges.append((*POGI_EMBASSY_MIRROR_RANGE, 'Pogi'))
    if not any(
        row['_name'] == pogi_mirror_name
        and (row['_start'], row['_end']) == POGI_EMBASSY_MIRROR_RANGE
        for row in s1
    ):
        fail("data/set1_master.csv missing the Pogi RNUR embassy mirror")

    for previous, current in zip(sorted(embassy_ranges), sorted(embassy_ranges)[1:]):
        if check_overlap(previous[0], previous[1], current[0], current[1]):
            fail(f"embassy mirror ranges for '{previous[2]}' and '{current[2]}' overlap")

    # --- (10) roadmaps and specification consistent with the registries ---
    def read_text(rel_path):
        with open(os.path.join(base_dir, rel_path), 'r', encoding='utf-8') as f:
            return f.read()

    try:
        s1_roadmap = read_text(os.path.join('S1', 'Roadmap', 'bmp_pua_roadmap.md'))
        plane15_roadmap = read_text(os.path.join('S1', 'Roadmap', 'spua-a_roadmap.md'))
        s2_roadmap = read_text(os.path.join('S2', 'Roadmap', 'bmp_pua_roadmap.md'))
        spec = read_text(os.path.join('core', 'SPECIFICATION.md'))
    except Exception as e:
        fail(f"could not read roadmap/specification files: {e}")
        return False

    for name, exp_s, exp_e, _ in SPUCE_INTERVAL_ALLOCATIONS:
        if not roadmap_has_range(s1_roadmap, name, exp_s, exp_e):
            fail(f"S1 roadmap missing SPUCE entry '{name} ({exp_s:04X}-{exp_e:04X})'")
        range_str = f"`U+{exp_s:04X}`–`U+{exp_e:04X}`"
        if range_str not in spec:
            fail(f"core/SPECIFICATION.md missing SPUCE range {range_str}")

    if f"??? (EE60-EE8F)" in s1_roadmap or f"??? (EFB0-EFFF)" in s1_roadmap:
        fail("S1 roadmap still charts a dissolved ??? reservation in U+EE00-U+EFFF")
    for name, old_s, old_e, _, _ in RELOCATED_SCRIPTS:
        stale = f"{name} ({old_s:04X}-{old_e:04X})"
        if stale in s1_roadmap:
            fail(f"S1 roadmap still charts displaced script '{stale}'")

    for name, _, _, new_s, new_e in RELOCATED_SCRIPTS:
        if not roadmap_has_range(s2_roadmap, name, new_s, new_e):
            fail(f"S2 roadmap missing relocation entry '{name} ({new_s:04X}-{new_e:04X})'")
        range_str = f"`U+{new_s:04X}`–`U+{new_e:04X}`"
        if range_str not in spec:
            fail(f"core/SPECIFICATION.md missing Set 2 range {range_str}")
    for name, set2_start, set2_end, mirror_start, mirror_end in EMBASSY_MIRRORS:
        table_row = (
            f"| {name} | Set 2 `U+{set2_start:04X}`–`U+{set2_end:04X}` | "
            f"`U+{mirror_start:04X}`–`U+{mirror_end:04X}` |"
        )
        if table_row not in spec:
            fail(f"core/SPECIFICATION.md missing embassy mirror row for '{name}'")
    pogi_mirror_spec_row = (
        f"| Pogi | Set 1 `U+{POGI_RANGE[0]:04X}`–`U+{POGI_RANGE[1]:04X}` | "
        f"`U+{POGI_EMBASSY_MIRROR_RANGE[0]:04X}`–"
        f"`U+{POGI_EMBASSY_MIRROR_RANGE[1]:04X}` |"
    )
    if pogi_mirror_spec_row not in spec:
        fail("core/SPECIFICATION.md missing the Pogi embassy mirror row")
    if "🟧 Pogi (F9420–F948F)" not in plane15_roadmap:
        fail("S1 Plane 15 roadmap missing Pogi at U+F9420-U+F948F")
    if '??? (' in s2_roadmap:
        fail("S2 roadmap charts a ??? entry; former reservations must not migrate to Set 2")
    if not roadmap_has_range(s2_roadmap, 'Constantscript',
                             CONSTANTSCRIPT_RANGE[0], CONSTANTSCRIPT_RANGE[1]):
        fail("S2 roadmap missing the Constantscript entry at U+E000-U+E81F")
    if '**U+EE60–U+EE8F**: PROVISIONAL_RNUR_OPEN_SLOT' in spec or \
       '**U+EFB0–U+EFFF**: PROVISIONAL_RNUR_OPEN_SLOT' in spec:
        fail("core/SPECIFICATION.md still lists the former ??? reservations as active")
    if 'dissolved into permanent space' not in spec:
        fail("core/SPECIFICATION.md does not document the permanent-space migration rule")

    # --- (10a) Placeholder relocation and Pogi: roadmaps/specification agree ---
    # Placeholder now lives in Set 2; Pogi occupies U+F700-U+F76F, with
    # U+F770-U+F7FF remaining provisional RNUR open space in Set 1.
    if 'Placeholder (F5C0-F71F)' in s1_roadmap:
        fail("S1 roadmap still charts the relocated 'Placeholder (F5C0-F71F)' cell")
    if "??? (F5C0-F5FF)" not in s1_roadmap:
        fail("S1 roadmap is missing the ??? cell '??? (F5C0-F5FF)'")
    if not roadmap_has_range(s1_roadmap, 'Miscellaneous Symbols Extended-I',
                             0xF600, 0xF6FF):
        fail("S1 roadmap missing SPUCE entry "
             "'Miscellaneous Symbols Extended-I (F600-F6FF)'")
    if not roadmap_has_range(s1_roadmap, 'Pogi', *POGI_RANGE):
        fail("S1 roadmap missing Pogi at U+F700-U+F76F")
    if not roadmap_has_range(s2_roadmap, 'Placeholder',
                             PLACEHOLDER_SET2_RANGE[0], PLACEHOLDER_SET2_RANGE[1]):
        fail("S2 roadmap missing the relocated entry "
             f"'Placeholder ({PLACEHOLDER_SET2_RANGE[0]:04X}-"
             f"{PLACEHOLDER_SET2_RANGE[1]:04X})'")
    if 'Placeholder (F5C0-F71F)' in s2_roadmap:
        fail("S2 roadmap still charts the former Set 1 'Placeholder (F5C0-F71F)' cell")
    for exp_s, exp_e in (PLACEHOLDER_SET2_RANGE, (0xF5C0, 0xF5FF),
                         (0xF600, 0xF6FF), POGI_RANGE):
        range_str = f"`U+{exp_s:04X}`–`U+{exp_e:04X}`"
        if range_str not in spec:
            fail(f"core/SPECIFICATION.md missing range {range_str}")
    if not any(f"Pogi" in line and f"`U+{POGI_RANGE[0]:04X}`–`U+{POGI_RANGE[1]:04X}`" in line
               for line in spec.splitlines()):
        fail("core/SPECIFICATION.md missing Pogi's exact range")

    # --- (10b) Tier A/B classification of the BMP ??? gaps ---
    # Tier A covers non-provisional ranges only. The BMP PROVISIONAL_RNUR_OPEN_SLOT
    # gaps are provisional ??? territory (Tier B) and must never be claimed by
    # Tier A; otherwise the specification silently contradicts the CSV/Blocks data.
    if '##### 3.5.3.1' in spec and '##### 3.5.3.2' in spec:
        tier_a_sec = spec.split('##### 3.5.3.1', 1)[1].split('##### 3.5.3.2', 1)[0]
        tier_b_sec = spec.split('##### 3.5.3.2', 1)[1].split('##### 3.5.4', 1)[0]
    else:
        fail("core/SPECIFICATION.md is missing the §3.5.3.1/§3.5.3.2 tier sections")
        tier_a_sec = tier_b_sec = ''
    for prov_s, prov_e in TIER_B_BMP_PROVISIONAL_RANGES:
        if f"{prov_s:04X}" in tier_a_sec:
            fail(f"core/SPECIFICATION.md Tier A (§3.5.3.1) wrongly claims the "
                 f"Tier B provisional range U+{prov_s:04X}-U+{prov_e:04X}")
        if f"U+{prov_s:04X}" not in tier_b_sec:
            fail(f"core/SPECIFICATION.md Tier B (§3.5.3.2) does not name the "
                 f"provisional range U+{prov_s:04X}-U+{prov_e:04X}")
    for row in s1:
        if row.get('Status') != PROVISIONAL_LEASE_STATUS:
            continue
        start = f"U+{row['_start']:04X}"
        end = f"U+{row['_end']:04X}"
        if start in tier_a_sec:
            fail(f"core/SPECIFICATION.md Tier A wrongly claims provisional "
                 f"Set 1 allocation '{row['_name']}'")
        if row['_name'] not in tier_b_sec or start not in tier_b_sec \
                or end not in tier_b_sec:
            fail(f"core/SPECIFICATION.md Tier B does not document provisional "
                 f"Set 1 allocation '{row['_name']}' at {start}-{end}")

    # --- (10c) ??? markers on the provisional BMP roadmap cells ---
    # Each Tier B (provisional) BMP gap must be rendered as ??? territory in the
    # Set 1 BMP roadmap. A bare "(F820-F87F)" cell reads like a finalised gap and
    # hides the provisional status of the range.
    for (s, e) in TIER_B_BMP_PROVISIONAL_RANGES:
        bare = f"({s:04X}-{e:04X})"
        if f"??? {bare}" not in s1_roadmap and f"???{bare}" not in s1_roadmap:
            fail(f"S1 BMP roadmap cell for U+{s:04X}-U+{e:04X} is missing the ??? marker")

    # --- (11) governance distinction: SPUCE supplies definitions, RNUR owns sets ---
    if 'SPUCE does not use RNUR' not in spec:
        fail("core/SPECIFICATION.md does not state the SPUCE/RNUR governance distinction")
    governance_artifacts = {
        os.path.join('S1', 'Roadmap', 'bmp_pua_roadmap.md'): s1_roadmap,
        os.path.join('S2', 'Roadmap', 'bmp_pua_roadmap.md'): s2_roadmap,
        os.path.join('core', 'SPECIFICATION.md'): spec,
    }
    for rel in (os.path.join('data', 'set1_master.csv'),
                os.path.join('data', 'set2_sandbox.csv'),
                os.path.join('UNIDATA', 'S1', 'Blocks.txt'),
                os.path.join('UNIDATA', 'S2', 'Blocks.txt')):
        try:
            governance_artifacts[rel] = read_text(rel)
        except Exception as e:
            fail(f"could not read {rel} for governance check: {e}")
    for rel, text in governance_artifacts.items():
        for wrong in ('SPUCE Set 1', 'SPUCE Set 2'):
            if wrong in text:
                fail(f"{rel} wrongly describes SPUCE as using RNUR's set architecture ('{wrong}')")

    if errors:
        print(f"\n[-] MIGRATION VALIDATION FAILED: {len(errors)} violation(s).")
        return False
    print("[+] SUCCESS: Set 1 -> Set 2 migration invariants all hold.")
    return True

def run_full_database_scan(base_dir):
    """
    Scans the entire existing repository data files (master and sandbox) 
    to ensure internal consistency within each parallel set layer.
    """
    paths = [
        os.path.join(base_dir, 'data', 'set1_master.csv'),
        os.path.join(base_dir, 'data', 'set2_sandbox.csv')
    ]
    allocated = []
    has_errors = False
    
    print("\nExecuting comprehensive RNUR matrix validation scan...")
    
    for path in paths:
        if not os.path.exists(path):
            print(f"[-] CRITICAL ERROR: {path} does not exist.")
            return False
            
        print(f"Analyzing {os.path.basename(path)} for integrity...")
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for line_num, row in enumerate(reader, start=2):
                # Skip checking against open/empty sandbox slots
                if row.get('Status') in ['Waiting for Submissions', 'Provisional Allocation / Open for Submission', 'Permanent Allocation / Open for Submission']:
                    continue
                try:
                    s_set = int(row['Set_Number'])
                    start = parse_hex(row['Start_Code_Point'])
                    end = parse_hex(row['End_Code_Point'])

                    # Inclusive range integrity (end - start + 1)
                    if start > end:
                        print(f"[-] INVALID RANGE in {os.path.basename(path)}, Line {line_num}: "
                              f"{row['Start_Code_Point']} > {row['End_Code_Point']}")
                        has_errors = True
                        continue

                    # Dynamically key the project/script name due to differing headers
                    script_name = row.get('Script_Name') or row.get('Project_Name') or "UNKNOWN_ITEM"
                    
                    # Parallel Isolation Collision Check
                    for c_file, c_set, c_start, c_end, c_name, c_line in allocated:
                        if s_set == c_set and check_overlap(start, end, c_start, c_end):
                            print(f"[-] CRITICAL COLLISION DETECTED IN SET {s_set}!")
                            print(f"    -> Current:  {os.path.basename(path)}, Line {line_num} ({script_name}) [{hex(start)}-{hex(end)}]")
                            print(f"    -> Existing: {os.path.basename(c_file)}, Line {c_line} ({c_name}) [{hex(c_start)}-{hex(c_end)}]")
                            has_errors = True
                            
                    allocated.append((path, s_set, start, end, script_name, line_num))
                except Exception as e:
                    print(f"[-] Malformed data in {os.path.basename(path)} on line {line_num}: {e}")
                    has_errors = True
                    
        print(f"[+] {os.path.basename(path)} internal verification complete.")
        
    if has_errors:
        print("\n[-] SCAN FAILED: Matrix conflicts or malformed entries detected.")
        return False
        
    print("\n[+] SUCCESS: Entire RNUR matrix verified cleanly with zero internal overlaps.")
    return True

def validate_single_submission(set_number, start_hex, end_hex, base_dir):
    """Checks a single new script proposal against the appropriate target layer sheet."""
    # Dynamic Routing Protocol based on Target Environment Layer
    if int(set_number) == 1:
        target_csv_path = os.path.join(base_dir, 'data', 'set1_master.csv')
    elif int(set_number) == 2:
        target_csv_path = os.path.join(base_dir, 'data', 'set2_sandbox.csv')
    else:
        print(f"[-] Error: Set {set_number} configuration file does not exist locally.")
        return False

    if not os.path.exists(target_csv_path):
        print(f"[-] Error: Target registry file not found at {target_csv_path}")
        return False

    try:
        new_start = parse_hex(start_hex)
        new_end = parse_hex(end_hex)
    except ValueError:
        print("[-] Error: Invalid hexadecimal format provided.")
        return False

    if new_start > new_end:
        print("[-] Error: Start code point cannot be greater than the end code point.")
        return False

    collisions = []

    with open(target_csv_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['Status'] in ['Waiting for Submissions', 'Provisional Allocation / Open for Submission', 'Permanent Allocation / Open for Submission']:
                continue            
            try:
                current_set = int(row['Set_Number'])
                if current_set == int(set_number):
                    curr_start = parse_hex(row['Start_Code_Point'])
                    curr_end = parse_hex(row['End_Code_Point'])
                    
                    if check_overlap(new_start, new_end, curr_start, curr_end):
                        collisions.append(row)
            except (ValueError, KeyError):
                continue

    if collisions:
        print(f"\n[!] COLLISION DETECTED in Set {set_number}!")
        for item in collisions:
            name = item.get('Script_Name') or item.get('Project_Name') or "Unknown"
            author = item.get('Author') or item.get('Owner') or "Unknown"
            print(f"  - Script: {name} ({item['Start_Code_Point']} to {item['End_Code_Point']}) by {author}")
        return False

    print(f"\n[+] SUCCESS: Range {start_hex} to {end_hex} in Set {set_number} is valid for entry!")
    return True

if __name__ == "__main__":
    print("=== RNUR Allocation Validator ===")
    
    # Calculate base repository directories
    tools_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(tools_dir)
    
    # If passed explicit parameters, perform a precision check for a single input
    if len(sys.argv) == 4:
        target_set = sys.argv[1]
        start_pt = sys.argv[2]
        end_pt = sys.argv[3]
        success = validate_single_submission(target_set, start_pt, end_pt, base_dir)
        sys.exit(0 if success else 1)
        
    # Default behavior: run the complete automated sweep across all registry
    # sheets, then verify the Set 1 -> Set 2 migration invariants.
    else:
        print("No input coordinates provided. Shifting to global repository integrity check...")
        matrix_ok = run_full_database_scan(base_dir)
        migration_ok = check_migration_invariants(base_dir)
        sys.exit(0 if (matrix_ok and migration_ok) else 1)
