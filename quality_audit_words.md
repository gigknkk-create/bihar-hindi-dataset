# Bihari Hindi Dataset — Quality Audit (Words + Dialogues)

Scope: all rows of `bihar_daily_500.csv`, `bihar_words_expansion.csv`,
`bihar_words_expansion2.csv`, `bihar_dialogues.csv`. Originals untouched.
Checks: Bhojpuri banned forms (बा, बानी, हऽ, -इब futures, -ल past, आमा, माई,
सुतना), feature-code correctness, romanization ↔ Devanagari agreement,
bihari≠standard for non-control rows, Unicode integrity, duplicate
standard_hindi within a file.

Note on `bihar_daily_500.csv`: its `feature` column uses long forms
(`F1 श→स`) and `control (same)`; these were normalised to base codes
before validation — all resolved to valid codes. `bihar_dialogues.csv`
uses comma-joined codes (`F8,F10`); every member code was validated
against the valid set and all are valid.

## Per-file summary

| File | Rows | Clean | Flagged | Unicode faults | Duplicate std | Banned Bhojpuri |
|---|---|---|---|---|---|---|
| bihar_daily_500.csv | 571 | 569 | 2 | 0 | 0 | 2 |
| bihar_words_expansion.csv | 69 | 69 | 0 | 0 | 0 | 0 |
| bihar_words_expansion2.csv | 80 | 66 | 14 | 0 | 0 | 0 |
| bihar_dialogues.csv | 99 | 99 | 0 | 0 | 0 | 0 |
| **Combined** | **819** | **803** | **16** | **0** | **0** | **2** |

## Flagged rows

| file | id | issue | standard | bihari | problem | fix |
|---|---|---|---|---|---|---|
| bihar_daily_500.csv | 33 | Bhojpuri form | माता | माई/आई | माई is a banned Bhojpuri kinship term | replace with Bihari-Hindi माँ / आँचलिक माता variant, not माई |
| bihar_daily_500.csv | 51 | Bhojpuri form | सोना | सुतना | सुतना is a banned Bhojpuri verb | drop सुतना; use सोना / निद्रा लेना |
| bihar_words_expansion2.csv | 1 | feature_code error | गर्म हवा | गरम हवा | coded F4 (ज़→ज) but change is schwa restoration | recode (schwa-restoration / F6), not F4 |
| bihar_words_expansion2.csv | 2 | feature_code error | ठंडी हवा | ठंढा हवा | coded F4 but changes are ड→ढ and ई→आ | recode to vowel-lengthening F6 |
| bihar_words_expansion2.csv | 3 | feature_code error | ठिठुरना | ठिठुराना | coded F4 but change is अ→आ lengthening | recode to F6 |
| bihar_words_expansion2.csv | 4 | feature_code error | षड्यंत्र | सडयंत्र | coded F1 (श→स) but source segment is ष | recode to F2 (ष→स) |
| bihar_words_expansion2.csv | 15 | feature_code error | कलाई | कुलाई | coded F4 but change is अ→आ lengthening | recode to F6 |
| bihar_words_expansion2.csv | 18 | feature_code error | वर्षा | वरसा | coded F3 (क्ष→ख) but no क्ष present; change is ष→स | recode to F2 |
| bihar_words_expansion2.csv | 31 | feature_code error / no change | ठेकुआ | ठेकुआ | coded F6 but bihari == standard | mark control or supply a real Bihari form |
| bihar_words_expansion2.csv | 49 | feature_code error | सौतेला | सौतला | coded F4 but change is schwa/lengthening | recode (F6) |
| bihar_words_expansion2.csv | 50 | feature_code error | कनिष्ठ | कनिठ | coded F1 (श→स) but change is ष→ठ | recode to F2 / retroflex note |
| bihar_words_expansion2.csv | 54 | feature_code error | बढ़ई | बढ़हई | coded F3 (क्ष→ख) but no क्ष; hiatus insertion | annotate as epenthesis, drop F3 |
| bihar_words_expansion2.csv | 55 | feature_code error / no change | दस्तकार | दस्तकार | coded F3 but bihari == standard | mark control or supply real reflex |
| bihar_words_expansion2.csv | 56 | feature_code error | व्यापारी | ब्यापारी | coded F3 but no क्ष; change is व्य→ब्य | recode to F10/local phonology |
| bihar_words_expansion2.csv | 75 | feature_code error | मैचिस | माचिस | coded F4 but change is अ→आ lengthening | recode to F6 |
| bihar_words_expansion2.csv | 13 | romanization | गड़गड़ाहट | gadgadaahat | romanization drops the second ड़ | use gadgadahaat / gadgadahaṭ |

Minor (not counted as errors): `bihar_words_expansion2.csv` romanizes ड़
inconsistently — aadа (39), thodi (23), khopdaa (21), baadi (70) vs poori
(45) / pedaa (47). Recommend one convention (e.g. `-ṛ-` → `rd` or `r`) and
apply file-wide.

## Quality score

Score = clean rows ÷ total rows.

| File | Score |
|---|---|
| bihar_daily_500.csv | 99.6% |
| bihar_words_expansion.csv | 100.0% |
| bihar_words_expansion2.csv | 82.5% |
| bihar_dialogues.csv | 100.0% |
| **Combined** | **98.0%** |

## Findings

- No Bhojpuri banned forms except daily_500 ids 33 and 51 (माई, सुतना).
- No Unicode damage anywhere: no zero-width, private-use, or replacement
  characters in any file.
- No duplicate standard_hindi values within any file.
- Romanization broadly matches Devanagari; only one clear mismatch
  (expansion2 id 13) plus a file-wide ड़ convention inconsistency.
- The dominant defect is feature-code mislabeling in
  bihar_words_expansion2.csv: 12 rows carry a code (mostly F4, also F1/F3)
  whose transformation is not present in the row; two of those (31, 55)
  also show no change at all.
- bihar_words_expansion.csv and bihar_dialogues.csv are clean; the
  identical standard/bihari rows in dialogues are genuine `control` rows.
