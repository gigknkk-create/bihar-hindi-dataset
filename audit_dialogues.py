#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit all 195 rows of bihar_dialogues.csv."""
import csv
import re
import unicodedata
from collections import Counter, defaultdict

SRC = 'bihar_dialogues.csv'
with open(SRC, newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))

BANNED = {'बा', 'बानी', 'हऽ', 'आमा', 'माई', 'सुतना', 'रउआ', 'मिलले', 'गे', 'जाइ', 'होइ', 'आय'}
BHOJ_FUTURE_VERBS = {
    'मिलब', 'लेब', 'देब', 'चलब', 'करब', 'पढ़ब', 'उतरब', 'सकब',
    'लाब', 'जाब', 'खाइब', 'पीब', 'देखब', 'बोलब', 'सुनब', 'आइब', 'कहब', 'खाब',
}
STD_BIHARI_LEAKS = {
    'तोहार', 'नइखे', 'कइसन', 'अइसन', 'वइसन', 'कय', 'काहे', 'ई', 'ऊ',
    'हमार', 'भोर', 'सांझ', 'साँझ', 'बेसी', 'कछू', 'ईयाँ', 'कहई', 'रउआ', 'सहर', 'दुइ',
}
VALID_CODES = {f'F{i}' for i in range(1, 15)} | {f'F{i}' for i in range(17, 22)} | {'control'}
YAH = re.compile(r'यह|वह|ये|यहाँ|वहाँ|यहीं|वहीं|इसी|इस|उस|उन|वे')
DIPH_BROKEN = re.compile(r'[\u0905-\u0939][इउ]|अइ|अउ')

flags = defaultdict(list)


def tokens(s):
    return re.findall(r'[\u0900-\u097F]+', s)


for r in rows:
    rid = r['id']
    std = (r['standard'] or '').strip()
    bih = (r['bihari'] or '').strip()
    rom = (r['romanized'] or '').strip()
    feat = (r['features'] or '').strip()

    if not std or not bih or not rom or not feat:
        flags[rid].append(('Empty field', 'Missing required column value'))
        continue

    # Unicode checks
    for col, val in (('standard', std), ('bihari', bih), ('romanized', rom)):
        if '\ufffd' in val or '\x00' in val or (val and unicodedata.category(val[0]) == 'Co'):
            flags[rid].append(('Unicode', f'Invalid char in {col}'))

    if re.search(r'[\u0900-\u097F]', rom):
        flags[rid].append(('Devanagari in romanized', rom))

    if 'कहई' in bih and 'kahai' not in rom.lower():
        flags[rid].append(('Romanization', f'कहई not romanized as kahai: {rom}'))

    # Bhojpuri verb/pronoun leaks in bihari
    btoks = tokens(bih)
    for b in BANNED:
        if b in btoks:
            flags[rid].append(('Bhojpuri leak', f'Banned token {b!r} in bihari'))
    for w in btoks:
        if (w.endswith('इब') and len(w) > 2) or w in BHOJ_FUTURE_VERBS:
            flags[rid].append(('Bhojpuri future', f'Bhojpuri verb {w!r} in bihari'))

    # Bihari tokens leaked into standard
    stoks = tokens(std)
    leaks = [t for t in stoks if t in STD_BIHARI_LEAKS]
    if leaks:
        flags[rid].append(('Standard leak', f'Non-standard token(s) {leaks} in standard'))

    # Control integrity
    is_same = std == bih
    has_ctrl = 'control' in feat.lower()
    if is_same != has_ctrl:
        flags[rid].append(('Control mismatch', f'same={is_same}, features={feat!r}'))

    # Feature code validity & preconditions
    codes = set(re.findall(r'F\d+|control', feat))
    for c in codes:
        if c not in VALID_CODES:
            flags[rid].append(('Invalid code', c))
    if 'F5' in codes and not DIPH_BROKEN.search(bih):
        flags[rid].append(('F5 misuse', 'F5 tagged without अइ/अउ diphthong breaking'))
    if 'F20' in codes and not YAH.search(std):
        flags[rid].append(('F20 misuse', 'F20 tagged without यह/वह family in standard'))
    if 'F9' in codes and 'आप' not in std:
        flags[rid].append(('F9 misuse', 'F9 tagged without आप in standard'))
    if 'F8' in codes and not re.search(r'मैं|मुझ|मेरा|मेरी|मेरे|मैंने|हमारा|हमारी|हमारे', std):
        flags[rid].append(('F8 misuse', 'F8 tagged without 1sg pronoun in standard'))

idc = Counter(r['id'] for r in rows)
dup_ids = [k for k, v in idc.items() if v > 1]

print(f'total rows: {len(rows)} | unique ids: {len(idc)} | dup ids: {dup_ids}')
print(f'flagged rows: {len(flags)} | total issues: {sum(len(v) for v in flags.values())}')
for rid in sorted(flags, key=lambda x: int(x)):
    for typ, msg in flags[rid]:
        print(f'  id={rid} [{typ}]: {msg}')
