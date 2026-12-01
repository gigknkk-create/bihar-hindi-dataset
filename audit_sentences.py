#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit all 428 rows of bihar_sentences.csv. Read-only."""
import csv, re, json, unicodedata
from collections import Counter, defaultdict

SRC = 'bihar_sentences.csv'
rows = []
with open(SRC, newline='', encoding='utf-8') as f:
    r = csv.DictReader(f)
    fields = r.fieldnames
    for row in r:
        rows.append(row)

print('total rows:', len(rows), 'fields:', fields)

BANNED = ['बा', 'बानी', 'हऽ', 'आमा', 'माई', 'सुतना', 'रउआ', 'मिलले', 'गे']
BHOJ_FUTURE_VERBS = {'मिलब', 'लेब', 'देब', 'चलब', 'करब', 'पढ़ब', 'उतरब', 'सकब', 'लाब', 'जाब', 'खाइब', 'पीब', 'देखब', 'बोलब', 'सुनब', 'आइब', 'कहब', 'खाब'}

flagged = defaultdict(list)  # id -> list of issue dicts

def add(row, issue, problem, fix):
    flagged[row['id']].append({'issue': issue, 'problem': problem, 'fix': fix})

# ---- Check 1: Bhojpuri forms (token-aware) ----
# word boundaries via splitting on non-letter
def tokens(s):
    return re.findall(r'[\u0900-\u097F]+', s)

bhoj_hits = []
for row in rows:
    t = tokens(row['bihari'])
    for b in BANNED:
        if b in t:
            bhoj_hits.append((row['id'], b))
            add(row, 'Bhojpuri leak', f'Banned token {b!r} in bihari', 'Replace with Bihari Hindi form')
    for w in t:
        if (w.endswith('इब') and len(w) > 2) or w in BHOJ_FUTURE_VERBS:
            bhoj_hits.append((row['id'], 'future:'+w))
            add(row, 'Bhojpuri leak', f'Bhojpuri future verb {w!r} in bihari', 'Use Standard Hindi verb inflection')
for h in bhoj_hits:
    print('BHOJPURI HIT', h)

# ---- Check 4: control labeling ----
control_mis = []
for row in rows:
    is_same = row['standard'].strip() == row['bihari'].strip()
    has_ctrl = 'control' in row['features'].lower()
    if is_same and not has_ctrl:
        control_mis.append(row['id'])
        add(row, 'Control mislabel',
            'bihari==standard but features=%r (not tagged control)' % row['features'],
            'Retag features as "control"')
    elif not is_same and has_ctrl:
        control_mis.append(row['id'])
        add(row, 'Control mislabel',
            'bihari!=standard but tagged control',
            'Replace "control" with actual feature code(s)')

# ---- Check 6: duplicate ids & duplicate sentences ----
idc = Counter(r['id'] for r in rows)
dups = {k: v for k, v in idc.items() if v > 1}
print('duplicate ids:', dups)

pair_map = defaultdict(list)
for row in rows:
    pair_map[(row['standard'].strip(), row['bihari'].strip())].append(row['id'])
dup_pairs = {k: v for k, v in pair_map.items() if len(v) > 1}
for k, v in dup_pairs.items():
    for rid in v[1:]:
        row = next(r for r in rows if r['id'] == rid)
        add(row, 'Duplicate sentence', f'Duplicate of id {v[0]}', 'Replace with unique sentence')
print('duplicate sentence pairs:', len(dup_pairs))

# ---- Check 5: Unicode integrity ----
uni = []
for row in rows:
    for col in ['standard', 'bihari', 'romanized', 'notes']:
        v = row[col] or ''
        if '\ufffd' in v or '\x00' in v:
            uni.append((row['id'], col, 'replacement/NUL char'))
        if unicodedata.category(v[0]) == 'Co' if v else False:
            uni.append((row['id'], col, 'private use char'))
print('unicode issues:', uni)

# ---- Romanization ----
# key: Devanagari token -> expected roman
ROMAN_MAP = {
    'हम': 'hum', 'तो': 'to', 'का': 'ka', 'की': 'ki', 'के': 'ke', 'को': 'ko',
    'ई': 'e', 'ऊ': 'oo', 'कहई': 'kahai', 'कहाँ': 'kahaan',
    'है': 'hai', 'हैं': 'hain', 'हूँ': 'hoon',
}
roman_issues = []
empty_roman = []
for row in rows:
    rom = (row['romanized'] or '').strip()
    if not rom:
        empty_roman.append(row['id'])
        add(row, 'Missing romanization', 'romanized field is empty',
            'Add romanization for: ' + row['bihari'])
        continue
    # check कहई -> kahai and no Devanagari in romanized
    if re.search(r'[\u0900-\u097F]', rom):
        roman_issues.append((row['id'], 'devanagari_in_roman', rom, 'ascii'))
        add(row, 'Devanagari in romanized', 'romanized contains Devanagari characters', 'Transliterate to Latin script')
    bih = row['bihari']
    if 'कहई' in bih and 'kahai' not in rom.lower():
        # find how it's romanized
        m = re.search(r'(kah\w*)', rom, re.I)
        variant = m.group(1) if m else '?'
        roman_issues.append((row['id'], 'कहई', variant, 'kahai'))
        add(row, 'Romanization inconsistency',
            'कहई romanized as %r but spec says "kahai"' % variant,
            'Change %s → kahai' % variant)

# frequency consistency of key tokens
freq = defaultdict(Counter)
for row in rows:
    rom = (row['romanized'] or '').strip().lower()
    for dev, exp in ROMAN_MAP.items():
        if re.search(r'[\u0900-\u097F]', dev):
            continue
    # token based
    bt = tokens(row['bihari'])
    rt = re.findall(r"[a-zA-Z]+", rom)
    for dev, exp in [('हम','hum'),('तो','to'),('कहई','kahai'),('का','ka'),('ई','e'),('ऊ','oo')]:
        pass
print('\nempty roman rows:', empty_roman)
print('\nroman kahai inconsistencies:')
for x in roman_issues:
    print('  ', x)

# ---- Check 2: feature code correctness ----
VALID = set('F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12 F13 F14 F17 F18 F19 F20 F21'.split())
feat_bad = []
for row in rows:
    f = (row['features'] or '').strip()
    for code in re.findall(r'F\d+', f):
        if code not in VALID:
            feat_bad.append((row['id'], code))
            add(row, 'Invalid feature code', f'Unknown code {code}', 'Use documented F1-F21 code')
print('\ninvalid feature codes:', feat_bad)

# F20 should be on rows where bihari uses ई/ऊ as demonstrative and standard uses यह/वह
def has_yah_vah(s):
    return bool(re.search(r'यह|वह|यहाँ|वहाँ|यहीं|वहीं|इसी|इस|उन|वे|ये', s))

# F5 misuse: F5 tagged but no diphthong change (ऐ/औ preserved in bihari or no अइ/अउ)
f5_misuse = []
f20_misuse = []
for row in rows:
    f = (row['features'] or '').strip()
    codes = set(re.findall(r'F\d+', f))
    std, bih = row['standard'], row['bihari']
    # F20 correctness: standard has यह/वह family and bihari has ई/ऊ token
    # F5: diphthong breaking — bihari should contain अइ or अउ, OR standard ऐ/औ changed
    if 'F5' in codes:
        broken = ('अइ' in bih) or ('अउ' in bih)
        if not broken:
            f5_misuse.append(row)
            add(row, 'Feature code misuse (F5)',
                'F5=ऐ→अइ/औ→अउ (diphthong breaking) but bihari has no अइ/अउ',
                'Verify transformation; retag (e.g. F20 if यह→ई)')
    if 'F20' in codes:
        if not has_yah_vah(std):
            f20_misuse.append(row)
            add(row, 'Feature code misuse (F20)',
                'F20=यह→ई/वह→ऊ but standard has no यह/वह family word',
                'Verify transformation; retag')

# F9 misuse: F9=आप→तो but standard lacks आप
f9_misuse = []
for row in rows:
    f = (row['features'] or '').strip()
    if 'F9' in set(re.findall(r'F\d+', f)):
        if 'आप' not in row['standard']:
            f9_misuse.append(row)
            add(row, 'Feature code misuse (F9)',
                'F9=आप→तो but standard lacks आप (uses तुम/तूने)',
                'Use F21 for तुम→तू or retag')

# F8 misuse: F8=मैं→हम but standard lacks मैं/मुझ/मेरा/मेरी/मेरे/मैंने/हमारा/हमारी/हमारे
f8_misuse = []
for row in rows:
    f = (row['features'] or '').strip()
    if 'F8' in set(re.findall(r'F\d+', f)):
        if not re.search(r'मैं|मुझ|मेरा|मेरी|मेरे|मैंने|हमारा|हमारी|हमारे', row['standard']):
            f8_misuse.append(row)
            add(row, 'Feature code misuse (F8)',
                'F8=मैं→हम but standard lacks 1sg pronoun',
                'Verify transformation; retag')

# rows with no features at all and not control
nofeat = []
for row in rows:
    f = (row['features'] or '').strip()
    if not f:
        nofeat.append(row['id'])
print('\nrows w/ empty features:', nofeat)

print('\n=== FLAGGED ===')
print('distinct rows flagged:', len(flagged))
print('total issue entries:', sum(len(v) for v in flagged.values()))
issue_counts = Counter()
for v in flagged.values():
    for i in v:
        issue_counts[i['issue']] += 1
for k, c in issue_counts.most_common():
    print('  %-40s %d' % (k, c))

# dump flagged to json for report build
with open('audit_flagged.json', 'w', encoding='utf-8') as f:
    json.dump(flagged, f, ensure_ascii=False, indent=1)
print('saved audit_flagged.json')
