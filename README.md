# Bihari Hindi vs Standard Hindi — Phonological & Lexical Dataset

## Purpose
Comparative reference of how everyday Hindi is spoken in Bihar (Bhojpuri, Maithili,
Magahi influence zones) versus Standard Hindi (Khari Boli). Useful for:
- Dialect / sociolinguistic research
- Language learning & teaching
- TTS / ASR accent adaptation
- Actor, dubbing & voice-over preparation

## Important framing
This is **descriptive, not prescriptive**. Bihari Hindi is a legitimate regional
variety, not an "incorrect" form of Hindi. The dataset documents *differences*,
not *errors*.

## Key phonological patterns covered
Source: Wikipedia "Bihari Hindi" + r/Hindi native-speaker survey.
Bihari Hindi = Khari Boli variety spoken in Bihar (esp. urban/Patna), DISTINCT
from Bhojpuri (separate language). Key features:

| Code | Feature | Example | Notes |
|------|---------|---------|-------|
| F1 | श/ष → स | शुरू → सुरू | retroflex sibilant lost |
| F2 | क्ष → ख | क्षमा → खमा | cluster simplified |
| F3 | cluster epenthesis | विद्या → बिदया | vowel insertion |
| F4 | NO schwa fronting | बहन=bahan (not behen) | KEY differentiator from Standard |
| F5 | ऐ→अइ, औ→अउ | ऐसा→अइसा, और→अउर | diphthong breaking |
| F6 | short vowel lengthening | तीन दिन → तीन दीन | इ→ई |
| F7 | आँ→ई | कहाँ → कहई | nasal vowel shift |
| F8 | मैं → हम | मैं जाऊँगा → हम जाएँगे | MOST iconic marker |
| F9 | आप → तो | आप कैसे → तो कैसे | Bhojpuri borrow, respectful |
| F10 | local vocabulary | सुबह→भोर, क्यों→काहे | Bhojpuri/Maghahi loans |
| F11 | no gender inflection | खिड़की खुला है | inanimate = masculine default |
| F12 | no plural inflection | दो लड़का / किताब सब | periphrastic plural |
| F13 | no oblique case | लड़का का (not लड़के का) | postposition uninflected |
| F14 | no ergative ने | राम रावण को मारा | |
| F17 | hortative -लीं | चलो चलीं | "let's go" marker |
| F18 | food vocabulary | लौकी→कद्दू, चावल→भात | Bihar-specific food names |
| F19 | colloquial vocabulary | पैर→गोर, सिर→माथा, नहीं→नइखे | everyday speech |
| F20 | demonstrative shift | यह→ई, वह→ऊ, ये→ई | deictic pronoun |
| F21 | 2nd-person shift | तुम→तू, तुम्हार→तोहार | informal you |

## What this dataset is NOT
Bihari Hindi keeps **Standard Hindi grammar** (है/हूँ/हैं, आया, करता).
It is **NOT** Bhojpuri/Maghahi, which use different verb systems (बा, बानी,
हऽ, -इब futures, -ल past). Those forms were deliberately excluded.

## Files
- `bihar_daily_500.csv` — 571 core daily-life words across 20 categories. Each row
  tagged `attested` (directly sourced), `rule` (documented sound-shift), or
  `control` (identical — marks the boundary).
- `bihar_words_expansion.csv` — 69 additional words (with romanization) not in
  the core file. Categories include tools, festivals, music, professions,
  games, dishes, mental states.
- `bihar_words_expansion2.csv` — 80 additional words in underrepresented
  categories: weather detail, body parts, Bihar food, kinship, village life,
  household items, professions.
- `bihar_sentences.csv` — 226 everyday sentences (76 core + 150 expansion) with
  standard, Bihari, romanized form, feature codes and category. Covers 25+
  categories: greetings, family, food, shopping, travel, farming, festivals,
  phone talk, directions, medical, weddings, school and more.
- `bihar_dialogues.csv` — 195 lines across 27 short conversations (market,
  doctor, bus stop, wedding, phone call, tea stall, job interview, bank,
  police, barber, tailor, temple, landlord, exam, mobile shop, etc.).
- `bihar_grammar_patterns.csv` — 99 sentences organized by grammar pattern
  (हम, तो, ई/ऊ, no-gender, no-plural, no-ergative, vocab shifts) for
  linguistic analysis.
- `bihar_hindi_words.csv` — phonetic/grammar reference words.
- `quality_audit*.md` — QA reports (Bhojpuri scan, feature codes, romanization).

**Totals: 762 words + 428 sentences + 195 dialogue lines + 99 grammar
sentences = 1484 data points. 0 Bhojpuri verb forms across all files.**

## Sources / basis
Compiled from commonly documented phonological features of Bihari Hindi
(Bhojpuri–Maithili–Magahi contact variety). Validate with native speakers
for regional precision — Bihar itself varies (Patna, Muzaffarpur, Darbhanga,
Bhagalpur have distinct flavours).
