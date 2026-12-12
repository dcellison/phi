# Phi Language: Core Phonological Rules

This document outlines the complete and formal phonological system for the Phi language. It serves as the single source of truth for all sound-related and structural rules.

These word-form rules govern every Phi lexical token and productive name-form. Canonical lexicon words have at most three syllables, with no exception; productive names have two, three, or four. A legal four-syllable name needs no lexical-retirement or migration check because four-syllable forms cannot enter the vocabulary. The quoted words of a `she ... sho` frame and source material set beside a passage are not Phi words and are not governed by this document.

## 1. Core Phonetic Inventories

### 1.1. `C` (Single Consonants)
A closed set of **9** single characters.

- `h, k, l, m, n, p, r, s, t`

### 1.2. `F` (Fricative Digraphs)
A closed set of **4** two-character units that are phonologically distinct from `C`. These function as single consonantal onsets. The letter `w` occurs only in the digraph `wh`.

- `ph, th, sh, wh`

### 1.3. `V` (Single Vowels)
A closed set of **5** single characters.

- `a, e, i, o, u`

### 1.4. `P` (Vowel Pairs)
A Vowel Pair consists of two adjacent, distinct vowels. There are **20** possible combinations.

- **From `i`**: `ia, ie, io, iu`
- **From `u`**: `ua, ue, ui, uo`
- **From `e`**: `ea, ei, eu, eo`
- **From `o`**: `oa, oi, ou, oe`
- **From `a`**: `ae, ai, au, ao`

**Fundamental Property:** All Vowel Pairs are pronounced in hiatus, meaning each vowel forms a separate syllable. For example, `au` is pronounced /ä.u/.

## 2. Syllable Structure

### 2.1. The Unified Syllable Onset Rule: `(C)CV`
This single rule defines **all** possible syllable onsets in the language.

- **Case 1: The onset is a Single Consonant `C`**
  - The optional `(C)` is **not used**.
  - The single consonant (e.g., `m`, `k`, `l`) fulfills the mandatory `C` slot.
  - *Example:* `ma`, `ke`, `la`. (Structure: `CV`)

- **Case 2: The onset is a Fricative Digraph `F`**
  - The optional `(C)` is **used** and represents the **first character** of the digraph (e.g., `p` in `ph`).
  - The mandatory `C` represents the **second character** of the digraph (e.g., `h` in `ph`).
  - This is the **only** time the optional `(C)` is ever used.
  - *Example:* `phe`, `sho`, `tho`. (Structure: `(C)CV`)

### 2.2. The Syllable Nucleus: `V` or `P`
The nucleus of a syllable (the part that follows the onset) can be either a Single Vowel (`V`) or a Vowel Pair (`P`).

- **Full Syllable Structure:** `(C)C` + (`V` or `P`)

### 2.3. Universal Syllable Constraints
- **Consonant Onset Rule:**
  - The **initial syllable** of any word must begin with a Consonant (`C`) or Fricative (`F`).
  - **Subsequent syllables** must also begin with a `C` or `F`, with one exception: a lone vowel (`V`) resulting from vowel hiatus (e.g., the `u` in `hauno` /hä.ˈu.no̞/) does not require an onset.
- **Open Syllables Only:** Every syllable must end with a vowel.
- **No Consonant Clusters:** The only multi-letter onsets are Fricative Digraphs (`F`), which are treated as a single unit under the `(C)CV` rule.

## 3. Vowel System Constraints

### 3.1. The Vowel Hiatus Rule
As stated in 1.4, all Vowel Pairs (`P`) are pronounced in hiatus. This means there is a clear syllable break between the two vowels.

### 3.2. The Three-Vowel Constraint
- **Strictly Forbidden:** A sequence of three or more consecutive vowels is not permitted anywhere in any word.
- **Formal Definition:** The sequences `VP` (a Vowel followed by a Pair) and `PV` (a Pair followed by a Vowel) are forbidden.

| Allowed Structure | Example | Forbidden Structure | Example (Invalid) |
| :--- | :--- | :--- | :--- |
| `CP` | `nau` (/ˈn̪ä.u/) | `CVP` | `maou` (`a` + `ou`) |
| `CVC` + `P` | `nelau` (/n̪e̞.ˈlä.u/) | `CPV` | `naui` (`au` + `i`) |

### 3.3. No Doubled Vowel
- **Strictly Forbidden:** A vowel never follows itself. The sequences `aa`, `ee`, `ii`, `oo`, and `uu` occur in no lexicon word and no productive name-form.
- **Reason:** Phi has no long vowels. Two adjacent syllables of one vowel quality, with no onset between them, could not be told from a single long vowel, so the twenty pairs in 1.4 are the complete set.

## 4. Word-Level Constraints

### 4.1. No Duplicate Syllables in Lexicon Words
A lexicon word cannot contain the same syllable twice, and neither can a name-form, for a syllable that has an onset. Source material outside Phi is not a Phi word and therefore creates no lexical exception. The forms below show shapes and are not words.
- **Allowed:** `kala`
- **Forbidden:** `kaka` 

### 4.2. Structural Hierarchy

The function-word shape charter is a canon ruling; this list summarizes its four tiers.

- **Single Syllable Forms:** Two families share the shortest shape and never overlap. Plain `CV` is reserved for particles and base numerals (mu, ta, ri); particles never take a fricative digraph, so that a single plain syllable is always a slot word. `FV`, a fricative digraph plus its vowel, is the bracketing shape: the eight complementizers (tha, tho, phe, pho, sha, she, sho, whu) and nothing else.
- **Hiatus Disyllables (`(C)V.V`):** The relator shape: prepositions (mua, thue, seu), the core pronouns (mia, thia, shia, hia), the clause relators (lao, pheo, phoe, shai, whau), and the scale units (shao, phoi, lau, rei).
- **Plain Disyllables (`CV.CV`):** The frame shape: the vocative kona, the four classifiers, the frame conjunctions, and the `-so` pronoun pair (miso, riso).
- **Multi-Syllable Forms:** Used for content words (nouns, verbs, descriptors); quantifiers, discourse markers, and interrogatives are content-shaped.

## 5. IPA Notation Standards

### 5.1. Standard Correspondences

**Consonants:**
- `h` = /h/, `k` = /k/, `l` = /l/, `m` = /m/, `n` = /n̪/ (dental)
- `p` = /p/, `r` = /r/, `s` = /s/, `t` = /t̪/ (dental)

**Fricative Digraphs:**
- `ph` = /ɸ/, `th` = /θ/, `sh` = /ʃ/, `wh` = /ʍ/

**Vowels:**
- `a` = /ä/ (open central), `e` = /e̞/ (true-mid), `i` = /i/
- `o` = /o̞/ (true-mid), `u` = /u/

### 5.2. Syllable Boundaries
All vowel pairs show explicit syllable boundaries: `au` = /ä.u/, `oi` = /o̞.i/

### 5.3. Stress Rules
Phi uses **penultimate stress**: primary stress falls on the second-to-last syllable.

| Word | Syllables | Stress Position | IPA |
|------|-----------|-----------------|-----|
| `mia` | mi-a | first (penultimate) | /ˈmi.ä/ |
| `haolu` | ha-o-lu | second (penultimate) | /hä.ˈo̞.lu/ |
| `mioru` | mi-o-ru | second (penultimate) | /mi.ˈo̞.ru/ |
| `mu` | mu | only syllable | /ˈmu/ |

**Single-syllable words** receive stress on their only syllable.

---
**Related Documentation:**
- Grammar references: see `documents/grammar/`; the compact grammar is `manual/part7_reference/quick_reference_grammar.md`
- Language philosophy: See `language_guide.md`
