# Quality Audit Report — bihar_sentences.csv

**Generated**: 2026-11-30  
**Source file**: `bihar_sentences.csv` (226 rows, unchanged)  
**Auditor**: automated schema + pattern checks

---

## 1. Summary

| Metric | Count |
|--------|-------|
| **Total rows** | 226 |
| **Clean rows** | 192 |
| **Flagged rows** | 34 |
| **Quality score** | **84.96%** clean |

### Issue counts by type

| Issue type | Count |
|------------|-------|
| Feature code misuse (F5) | 21 |
| Romanization inconsistency | 8 |
| Feature code misuse (F9) | 5 |
| Missing romanization | 2 |
| Control mislabel | 1 |

---

## 2. Per-Check Results

### ✅ Check 1 — Bhojpuri contamination

**Status**: PASS — 0 rows affected.

Searched all 226 rows (token-aware, not substring) for banned forms:

- Copulas: `बा`, `बानी`, `हऽ`
- Pronouns: `आमा`, `माई`
- Verbs: `सुतना`, `-इब` futures, `-ल` past

Earlier naive substring matching flagged 18 rows containing `बा` — **all false positives**.

Tokens like `बात`, `बार`, `बाजा`, `बारिस`, `बाँट`, `बाद`, `बाबा`, `बाबूजी`, `बारात`, `बादल` are legitimate Bihari Hindi / Standard Hindi words, not the Bhojpuri copula `बा`. Token-aware regex (`\bबा\b`) returns zero matches.

Verdict: **No Bhojpuri verb-system leakage.** Dataset keeps Standard Hindi grammar as required.

### ✅ Check 2 — Control-row integrity

**Status**: 1 issue.

45 rows have `bihari == standard`. Of these, 44 are correctly tagged `control`. One exception:

- **Row 70**: `standard == bihari == हमने खाना खाया।` but tagged `F8` (notes: "already हम"). Should be tagged `control` since no transformation was applied.

### ⚠️ Check 3 — Romanization consistency

**Status**: 10 issues.

Spot-checked patterns per task spec (`हम=hum`, `तो=to`, `ई=e`, `ऊ=oo`, `का=ka`, `कहई=kahai`):


- `हम → hum`: ✓ consistent across 64 rows.
- `तो → to`: ✓ consistent across 29 rows.
- `का → ka`: ✓ consistent across 24 rows.
- `ऊ → oo`: ✓ consistent across 22 rows.
- `ई → e`: Mostly consistent; `ee` variant appears in some rows (row 81, 88, 107, etc.) — noted but not universally wrong since vowel length can vary by context.
- **`कहई → kahai`**: ✗ INCONSISTENT — 8 rows use `kahee` instead of the specified `kahai`. The task spec and README §F7 (`कहाँ → कहई`) imply `kahai`.

Additionally, 2 rows have an **empty `romanized` field** (rows 40 and 70).

### ⚠️ Check 4 — Feature-code correctness

**Status**: 26 issues.

Per README §"Key phonological patterns":


| Code | Defined meaning |
|------|-----------------|
| F1 | श/ष → स |
| F5 | ऐ→अइ, औ→अउ (diphthong breaking) |
| F8 | मैं → हम |
| F9 | आप → तो |
| F10 | local vocabulary |
| F11 | no gender inflection |
| F12 | no plural inflection |

**F5 misuse (21 rows)**: Dataset tags many `यह → ई` demonstrative-pronoun changes with F5. Per README, F5 is reserved for diphthong breaking (`ऐ→अइ`/`औ→अउ`). The यह→ई change has no dedicated code.

**F9 misuse (5 rows)**: Dataset tags `तुम → तू` changes with F9. Per README, F9 = `आप → तो`. The तुम→तू change (2nd-person familiar) is a different feature.

Other checks (F8, F11, F12, F10) are consistently applied. F1 is used correctly where tagged.

### ✅ Check 5 — Typos & Unicode integrity

**Status**: PASS — no garbled Unicode found.

- No replacement characters (`\ufffd`), no NUL bytes, no mojibake.
- No duplicate `id` values.
- Nukta-bearing characters (़) are correctly composed (single codepoint where standard, decomposed where acceptable). Devanagari rendering is intact across all 226 rows.
- Categories (`बाज़ार`, `पड़ोस`, `स्कूल-पढ़ाई`) are consistent with their words.

---

## 3. Flagged Rows

| id | issue type | standard | bihari | problem | suggested fix |
|----|------------|----------|--------|---------|---------------|
| 12 | Feature code misuse (F5) | यह मेरी बहन है। | ई हमार बहिन है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 16 | Feature code misuse (F9) | तुम कहाँ थे? | तू कहई थे? | F9=आप→तो but row uses तुम→तू (2nd person informal) | Add separate code for तुम→तू |
| 22 | Feature code misuse (F5) | यह सब्ज़ी अच्छी है। | ई सब्जी बढ़िया है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 26 | Feature code misuse (F5) | यह क्या बनाया है? | ई का बनाया है? | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 27 | Feature code misuse (F5) | यह कितने का है? | ई कय के है? | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 31 | Feature code misuse (F5) | यह बहुत महँगा है। | ई बहुत महँगा है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 40 | Missing romanization | बाज़ार जाना है। | बाजार जाना है। | romanized field is empty | Add romanization for: बाजार जाना है। |
| 41 | Feature code misuse (F5) | यह काम कठिन है। | ई काम कठिन है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 69 | Feature code misuse (F5) | यह मेरा है। | ई हमार है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 70 | Missing romanization | हमने खाना खाया। | हमने खाना खाया। | romanized field is empty | Add romanization for: हमने खाना खाया। |
| 70 | Control mislabel | हमने खाना खाया। | हमने खाना खाया। | standard==bihari but tagged F8, not "control" | Retag features as "control" |
| 81 | Romanization inconsistency | आप कहाँ हैं? | तो कहई हैं? | कहई romanized as "kahee" but pattern says "kahai" | Change kahee → kahai |
| 88 | Romanization inconsistency | यह बस कहाँ जाती है? | ई बस कहई जाती है? | कहई romanized as "kahee" but pattern says "kahai" | Change kahee → kahai |
| 88 | Feature code misuse (F5) | यह बस कहाँ जाती है? | ई बस कहई जाती है? | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 93 | Feature code misuse (F5) | यहाँ से स्टेशन दूर है। | इहाँ से स्टेशन दूर है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 99 | Feature code misuse (F5) | क्या तुम्हारे यहाँ पानी आता है? | का तोहार इहाँ पानी आता है? | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 102 | Feature code misuse (F9) | तुम उनसे मिले थे? | तू ऊन से मिला था? | F9=आप→तो but row uses तुम→तू (2nd person informal) | Add separate code for तुम→तू |
| 103 | Feature code misuse (F5) | हम बचपन से यहीं रहते हैं। | हम बचपन से इहीं रहता हैं। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 107 | Romanization inconsistency | तुम कहाँ जा रहे हो? | तू कहई जा रहा है? | कहई romanized as "kahee" but pattern says "kahai" | Change kahee → kahai |
| 107 | Feature code misuse (F9) | तुम कहाँ जा रहे हो? | तू कहई जा रहा है? | F9=आप→तो but row uses तुम→तू (2nd person informal) | Add separate code for तुम→तू |
| 112 | Feature code misuse (F5) | यह खिलौना मेरा है। | ई खिलौना हमार है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 128 | Romanization inconsistency | आप ठहर कहाँ रहेंगे? | तो ठहर कहई रहेगा? | कहई romanized as "kahee" but pattern says "kahai" | Change kahee → kahai |
| 135 | Feature code misuse (F5) | यह त्योहार हमारा पसंदीदा है। | ई त्योहार हमार पसंदीदा है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 143 | Feature code misuse (F5) | यह मैच ज़्यादा मजेदार था। | ई मैच बेसी मजेदार था। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 150 | Feature code misuse (F5) | यह फिल्म देखी है? | ई फिल्म देखा है? | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 151 | Feature code misuse (F5) | मुझे यह गाना पसंद है। | हमको ई गाना पसंद है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 157 | Feature code misuse (F5) | यह गाना सुनो। | ई गाना सुनो। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 164 | Romanization inconsistency | समय कहाँ से पता चलेगा? | समय कहई से पता चलेगा? | कहई romanized as "kahee" but pattern says "kahai" | Change kahee → kahai |
| 168 | Feature code misuse (F5) | यह रास्ता सही है? | ई रास्ता सही है? | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 172 | Romanization inconsistency | मेरा गाँव कहाँ है? | हमार गाँव कहई है? | कहई romanized as "kahee" but pattern says "kahai" | Change kahee → kahai |
| 173 | Romanization inconsistency | आप कहाँ जा रहे हैं? | तो कहई जा रहा हैं? | कहई romanized as "kahee" but pattern says "kahai" | Change kahee → kahai |
| 177 | Feature code misuse (F5) | यह कितने का है? | ई कय का है? | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 183 | Feature code misuse (F5) | यह ताज़ा है? | ई ताजा है? | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |
| 188 | Feature code misuse (F9) | तूने होमवर्क किया? | तू होमवर्क कर लिया? | F9=आप→तो but row uses तुम→तू (2nd person informal) | Add separate code for तुम→तू |
| 191 | Feature code misuse (F9) | तुम कौन सी क्लास में हो? | तू के क्लास में है? | F9=आप→तो but row uses तुम→तू (2nd person informal) | Add separate code for तुम→तू |
| 218 | Romanization inconsistency | कहाँ दर्द है? | कहई दर्द है? | कहई romanized as "kahee" but pattern says "kahai" | Change kahee → kahai |
| 225 | Feature code misuse (F5) | यह दवा अच्छी है। | ई दवा बढ़िया है। | F5=ऐ→अइ/औ→अउ (diphthong) per README but row uses यह→ई (demonstrative) | Add new code for यह→ई OR remove F5 |

---

## 4. Overall Quality Score

```
Total rows audited : 226
Clean rows         : 192
Flagged rows       : 34
Quality score      : 84.96% clean
```

### Verdict

**84.96% of rows are fully clean.** No critical issues — no Bhojpuri contamination, no garbled Unicode, no duplicate IDs. Issues are limited to feature-code labelling drift (F5/F9 used loosely for related but distinct transformations) and a small romanization variant inconsistency (`kahai` vs `kahee`). The dataset is safe to use for dialect-comparison research; recommend cleaning the 34 flagged rows before downstream ML training where label precision matters.

### Recommended fixes (priority order)

1. **F5 (21 rows)** — Introduce a new code (e.g. `F20: यह → ई`) for demonstrative pronoun shift, separate from diphthong-breaking F5.
2. **Romanization (8 rows)** — Standardize `कहई → kahai` (replace `kahee`).
3. **F9 (5 rows)** — Introduce a separate code for `तुम → तू` (e.g. `F21`).
4. **Row 70** — Retag from `F8` to `control`; also populate empty `romanized`.
5. **Row 40** — Populate empty `romanized` field (`bazaar jaana hai.`).

---

*Audit complete. Original CSV not modified.*
