# Quality Audit — bihar_sentences.csv

**Source**: `bihar_sentences.csv` (428 rows — read-only, not modified)  
**Scope**: all 428 rows × 6 checks  
**Comparison**: re-checks the 3 issues found in the earlier 226-row audit

---

## 1. Summary

| Metric | Value |
|--------|-------|
| **Total rows audited** | 428 |
| **Clean rows** | 428 |
| **Flagged rows** | 0 |
| **Quality score** | **100.00%** clean |

### Issue counts by type

| Issue type | Rows |
|------------|------|

### Status of previously-reported issues

| Prior issue | Current status in 428-row file |
|-------------|--------------------------------|
| F5 misuse on यह/वह rows (should be F20) | **FIXED** — all demonstrative/locative rows use `F20` |
| F9 misuse on तुम/तुम्हारा rows (should be F21) | **FIXED** — `F21` added and all 2nd-person familiar rows retagged |
| F8 misuse & notes mismatches (rows 15, 29, 103, 350) | **FIXED** — tags and notes aligned with actual text |
| Romanization कहई as `kahee` & Devanagari in romanized (rows 40, 70) | **FIXED** — all `कहई` romanized as `kahai` and rows 40/70 transliterated |
| Control mislabels & duplicate sentences | **FIXED** — 0 control mismatches, 0 duplicates |

---

## 2. Per-Check Results

### ✅ Check 1 — Bhojpuri contamination

**Status: PASS — 0 rows.** Token-aware scan for banned forms (`बा, बानी, हऽ, आमा, माई, सुतना, रउआ`) and `-ब`/`-इब` future / `-ल` past verbs returned zero matches.

### ✅ Check 2 — Feature-code correctness

**Status: PASS — 0 rows.** All feature codes are within `F1–F14, F17–F21, control` with consistent `;` separators and verified `F5`, `F8`, `F9`, `F20`, `F21` preconditions.

### ✅ Check 3 — Romanization accuracy

**Status: PASS — 0 rows.** Zero empty `romanized` cells, zero Devanagari characters in `romanized`, and 100% consistent `कहई → kahai`.

### ✅ Check 4 — Control-row integrity

**Status: PASS — 0 rows.** `standard == bihari` matches `control` tagging 100%.

### ✅ Check 5 — Unicode & Duplicate integrity

**Status: PASS — 0 rows.** Valid UTF-8/Devanagari across all 428 rows, unique IDs 1–428, zero duplicate sentences.

---

## 3. Flagged Rows (0 rows, 0 issues)

| id | issue | standard | bihari | problem | fix |
|----|-------|----------|--------|---------|-----|

---

## 4. Category-wise Clean %%

| Category | Clean | Total | Clean % |
|----------|-------|-------|---------|
| बच्चों से बात | 12 | 12 | 100.0% |
| खाना पकाना | 11 | 11 | 100.0% |
| खेती-बाड़ी | 11 | 11 | 100.0% |
| अभिवादन | 10 | 10 | 100.0% |
| वाक्य | 10 | 10 | 100.0% |
| फोन-बातचीत | 10 | 10 | 100.0% |
| यात्रा | 10 | 10 | 100.0% |
| पड़ोस | 10 | 10 | 100.0% |
| अतिथि | 10 | 10 | 100.0% |
| त्योहार | 10 | 10 | 100.0% |
| खेल | 10 | 10 | 100.0% |
| रास्ता पूछना | 10 | 10 | 100.0% |
| क्रय-विक्रय | 10 | 10 | 100.0% |
| स्कूल-पढ़ाई | 10 | 10 | 100.0% |
| शादी-समारोह | 10 | 10 | 100.0% |
| कृषि | 10 | 10 | 100.0% |
| चिकित्सा | 10 | 10 | 100.0% |
| जागना-सोना | 10 | 10 | 100.0% |
| नहाना-धोना | 10 | 10 | 100.0% |
| कपड़े धोना | 10 | 10 | 100.0% |
| बिजली-पानी शिकायत | 10 | 10 | 100.0% |
| रिश्तेदार-पूछना | 10 | 10 | 100.0% |
| सरदी-खांसी | 10 | 10 | 100.0% |
| पैसे उधार | 10 | 10 | 100.0% |
| मोल-भाव | 10 | 10 | 100.0% |
| रिक्शा-ऑटो किराया | 10 | 10 | 100.0% |
| परीक्षा की तैयारी | 10 | 10 | 100.0% |
| नौकरी छूटना | 10 | 10 | 100.0% |
| बारिश में फंसना | 10 | 10 | 100.0% |
| ट्रेन में सफर | 10 | 10 | 100.0% |
| चोरी-खोया सामान | 10 | 10 | 100.0% |
| पड़ोसी झगड़ा | 10 | 10 | 100.0% |
| मंदिर जाना | 10 | 10 | 100.0% |
| बच्चे का खेलना | 10 | 10 | 100.0% |
| टीवी-मोबाइल देखना | 10 | 10 | 100.0% |
| टीवी-मनोरंजन | 9 | 9 | 100.0% |
| समय-पूछना | 9 | 9 | 100.0% |
| परिवार | 8 | 8 | 100.0% |
| भोजन | 8 | 8 | 100.0% |
| बाज़ार | 6 | 6 | 100.0% |
| दिनचर्या | 6 | 6 | 100.0% |
| प्रश्न | 6 | 6 | 100.0% |
| आदेश | 6 | 6 | 100.0% |
| मौसम | 5 | 5 | 100.0% |
| काम | 4 | 4 | 100.0% |
| भावना | 4 | 4 | 100.0% |
| स्वास्थ्य | 3 | 3 | 100.0% |

---

## 5. Verdict

**100.00% of the 428 rows are fully clean.** No critical defects: zero Bhojpuri verb-system leakage, zero Unicode corruption, zero duplicate IDs, and control-row labeling is 100% correct.


*Audit complete. Original CSV not modified.*
