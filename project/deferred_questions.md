# Deferred questions and parked work

This ledger contains only questions and work that remain deliberately open or parked after maintainer review. Each entry records where the matter stands and what would bring it back into active work. Completed work belongs in the [development log](development_log.md), not here. This file is a memory aid, not a source of language law; [`canon.md`](../canon.md) remains authoritative until a new decision changes it.

## Design and language questions

### Sexual and reproductive anatomy

Status: Queued as a separate scenario-led vocabulary effort.

Phi needs ordinary, respectful language for sexual and reproductive anatomy. Consent and self-description come first. Daily care, reproduction, and injury supply the other tests, none of which should require a person to make a clinical claim before naming part of their body.

The effort will inventory existing body, birth, consent, and Medical vocabulary, then decide which distinctions belong in base vocabulary, an optional module, a registered compound, or separately preserved source terminology. Anatomy cannot be assigned to gender by default, and one common body cannot become the standard against which others are treated as deviations. Bodily sex in animals and plants no longer waits for this effort: D205 coined `thinela` and `rohame` for it.

## Open work the maintainer asked to have tracked (2026-12-11)

After the ten leading recommendations of the December 2026 assessment were done or decided (D192 to D202), the maintainer asked that four items be kept in view and worked in this order. The assessment is `build/phi_language_assessment_2026_12.md`, which is untracked; each item names its section there.

1. **The remaining recommendations of its section 9.** Done since: the search terms and the two entry sentences (D203); the rulings on figurative extension, giving off, about, an adjective state before `phaelo`, and the authority order on grammar (D204, recommendations 10, 11, and 19). Done also: a decision for each of the twelve gaps of Appendix C, with five words coined (D205, recommendation 12); and the reference page on scope and the written standard for entries (D206, recommendations 16 and 17). Nothing of section 9 is open except recommendation 22, a recording and a listening test, which is recorded and is not to be proposed again. The maintainer ruled on 2026-12-11 that `tusoe pelui` (bitter cold) is not a compound, and its entry no longer calls it an established phrase (D209).
2. **The rule edges still open from D195.** Done (D207): a command carries no tense, `ko` does not stand before `mo`, and the other five are settled as wording in canon.
3. **The seventeen sentences that canon forbids and the parser accepts.** Done for the structural ones (D208): the parser now refuses a tense in a `lila` clause, `miso` or `riso` as a subject and `lo riso`, `li` on a quantity, a classifier with no numeral, `misa` ahead of an explicit subject, `ko` before a numeral, and a relative clause that leaves its head no role, and it advises on a pronoun standing as a second bare phrase before an intransitive verb. By the maintainer's ruling an honorific may stand without `ne`, so that case is lawful. The rest were enforced in D209 at the maintainer's word: malformed numerals and two quantities with no `nela`, `riso` with a lone singular pronoun as subject, `hi` beside `so`, a person predicated with `nai` on a noun that is felt, and an advisory for a noun after a fronted time phrase.
4. **The sweep of texts and teaching pages**, which is his to open. The lists below are its scope, and *What the primer is for* is its plan for the primer.

On 2026-12-12 the maintainer asked whether the language was ready for the sweep. A reading of the log found four items that D196 had left "for a ruling or a later pass" and that this ledger had never held. Three were ruled that day (D210): a person's living parts take `himo`, `he` is the speaker's stance, and the interjection entries say nothing about length. The fourth is *Reference pages for the class rules, valency, and the interjections*, below. Two further steps were proposed before the sweep. The first, a fresh reading of what changed in D192 to D210, was run on 2026-12-12 at his word, and *The independent check of 2026-12-12* below holds what it found. The second, opening the sweep with a pilot of one certified text and one manual chapter, waits for his word.

## The independent check of 2026-12-12

On 2026-12-12 the maintainer said "run the check". Seven reviewers who had not seen the project each read one part of what D192 to D210 changed, and four source-blind readers read the newest forms. None was given a conclusion to test. Every finding is listed here so that none is lost; a line leaves this section when a decision closes it, and D211 records the check. "Verified" means the finding was reproduced afterwards against the files or the parser; the rest stand as reported.

What the check found sound: canon's cross-references, inventory counts, and numeral arithmetic; every example of the function-word entries, the changed content entries, and twelve reference pages, each of which parses and none of which has a wrong tense, number, negation, or evidential; the gloss lines of the reference pages; and the five words of D205 apart from one sentence. The source-blind readers took `lu he` against plain `lu`, `so ho`, `ta powhea mua tomi nai`, and `mia ri himo shonui phelu` as meant.

### The parser

Four structural causes, all verified. None needs a ruling.

- **Under `lao` or `shai` every check is off.** When the clause under either word fails to parse, the same words are retried as a noun phrase, and any span holding one nominal word passes. `lao mia ma to nila thia whepu.` is accepted with its Slot 1 particles out of order, as is `shai pheralu so hi lepa mia so thalo.` The same clause under `pheo`, `phoe`, `whau`, or `tei` is refused.
- **A command, a wish, or a question keeps its bars only in the simplest sentence.** The Slot 0 word is read, and then each half of a coordination or each part after a fronted phrase or clause is parsed without it. `no pheo teku shemu so whepu.` is accepted, which is canon's own example with a barred tense added; so are an evidential or `tu` in such a command, and `re` with a gap-word after a fronted clause. The same cause refuses lawful commands: `no pheo teku shemu miso sawha.`
- **An error in one half of a coordination vanishes or is misreported.** When a half fails, the split is dropped and the whole string is retried as one clause. With no Slot 1 particle the retry passes (`mia shua nela riso whepu.`, `lopia hola nela mia kipona nai.`); with one it fails as PHS101 or PHS102, which name the wrong fault (`shia to shua nela miso whomu to nila.`, a lawful sentence).
- **The noun-phrase path takes the earliest split.** `lao whalo lohau mia whepu` is cut after `whalo`, which draws a false PHL006, and `pheo mia lopia thimu …` is cut after `lopia`.

Lawful sentences refused:

- Verified. PHS132 fires on a tense inside a relative clause that stands inside a `lila` clause (`lila mia whu thia to kealo shelu theo mia so shua.`). Canon lets a relative clause keep its own marking. `texts/velveteen_rabbit.md:2242` is such a line and is lawful; D208 listed it for repair in error, and it is taken off the list below.
- Verified. A clause after `nela`, `thona`, or `sola` that shares its subject and opens with `miso` or `riso` is refused when the clauses are tensed.
- Verified. PHS140 refuses `tu kipona nai.` and `lo kipona nai.`, which say that there is pain.
- Verified. PHS136 refuses `misa nosa nulae.`, where a bare time noun follows `misa` and the subject is unsaid.
- The fragment licence refuses canon's own `sha lia sho phelui nela sha mea sho phelui`, and `lo ha.`, `lo ra.`, and `riso lo remo.` as phrases.
- PHS137 (reported as PHS090) refuses a relative clause with `tu` whose stranded preposition is followed by another adjunct (`whu tu mia mua nua melu to thalo shelira mioru nai.`); the same clause without `tu` is accepted.
- False advisories. PHL004 fires in commands (`no mua sherome shelu theo.`) and on a time phrase of two nouns with the subject unsaid (`mua mia lopia thimu mua ha whomu to menui.`), which is about eight of the text sentences D209 added to the order ledger; the parser's set of time nouns also holds `lopia`, `wheo`, `lioru`, and `thalume`. PHL006 fires on `lao whalo lohau mia whepu.`

Barred shapes accepted, beyond the four causes:

- PHS117, PHS134, and PHS135 do not run on a fragment, in a vocative, in a sentence-opening `pheo` or `phoe` phrase, or on a `lao` or `shai` noun phrase (`pheo ta ri philo so shua.`, `himo melu.` as a fragment). After `kona` anything holding one nominal word passes (`kona to melu.`).
- Verified. PHS140 is defeated by any word between the person and the felt noun: `mia ru nuhe nai.`, the likeliest real error, and `mia ku kipona nai.`
- PHS136 sees only a bare noun or pronoun after `misa` (`misa lo mia whepu.`, `misa ne sulae ma shua.` pass).
- PHS139 is defeated by an adjunct after the pronoun (`shia nosa riso lothea.`), by a command (`no thia riso naphe.`), and by a name.
- PHS133 is defeated by a particle or describer before `miso` (`li miso shua.`).
- The quotation fragment accepts a describer, a particle, or a name after `sho` (`sha lia sho mioru phelui.`, `sha lia sho ne lopia.`), each refused in a clause.
- PHS137 misses a passive with a marked subject, and `whu mia to thalo shelira mioru nai.` passes with its preposition dropped.
- Smaller: `mia ko shao shelu phelu.` (`ko` before a bare scale); `shia phe no whepu pho to thilou.` (a command inside `phe … pho`); `sa sa sulae shua.`; the parser reads `kona melu mia whepu.` as one vocative, so a missing period goes unseen.

### Canon

- Verified. **The honorific ruling contradicts two older bullets.** *`ne` licenses a name atom* says since D208 that an honorific may stand without `ne` (`kona ni moli.`). *Name register and source names* still says that machine-validated Phi keeps `ne` at every mention, *Productive Phi-form onyms* names it as the bullet that governs omission, and *A person named by a `she` frame* still places an honorific after `ne`. D208 is the ruling; the three were not amended.
- Verified. *Manner is a descriptor before the verb* glosses `thia ma mioru nila` as "see you as unbeautiful". By *The lone phrase is the subject* `thia` is the subject, and by *Slot 1 scope* `ma` denies the event.
- Verified. *`ku` opens the object* says the particle "is needed in one place", and the next bullet gives a second. Left by D197.
- Verified. *The same-rank particle pairs stand* gives `ku` before the one made to act as the remedy for `ka` against `ke` with no limit; it holds only for a verb with no object. The particle reference and the entry for `ka` state the limit. D194's row says canon carries it.
- *Main-clause tense* cites *Adverbial clauses carry their own tense* for the opposite of that bullet's rule, and the tense of embedded clauses is spread over three bullets. Left by D197.
- *A new word leans toward the sounds with room* says `t` and `h` have the most room at the front of a word. The neighbours command now reports `p`, `h`, `r`, and `sh` with fewer words than `t`.
- *What stands in place of a doubled word* prints `whu tu whu mia lothea miona`, which is incomplete and has no gloss.
- *Things do not name their deeds* gives `thema nai` as "is a guardian"; by *`ku` opens the complement of `nai` or `kelu`* the bare form says that there is one.
- *`ku` opens the object* says everything from `ku` to the Slot 1 stack is the object, with no word on a verb-scoped `me` or `li` or on `mo`, which stand between.
- *The bracketing words are fricative monosyllables* says `whu` opens what only a head noun can close, and canon uses headless relatives; no bullet licenses one, though the complementizer reference does.
- *The function-word shape charter* uses "plain" in two senses, never lists the frame conjunctions, and does not mention the interjections.
- *The seven gap-words* says `ria` stands before a classifier "as a quantifier does", and quantifiers take no classifier.
- "The nouns-describe rule" is cited three times and is no bullet; several other rules are cited by description and not by title. Left by D197.
- "A time noun" is not defined; the parser uses the `temporal` domain of the entry.
- Canon never says that a call is a sentence of its own, though the entry for `kona` and the complementizer reference do.
- *Where `ku` does not stand* says a place complement begins with its preposition, and bare `ha` and `ra` are place complements without one.
- *The source in an embedded question, a condition, and a frame of no one's speech* prints the lone condition `lu shia to ke whepu.` as a sentence.
- *Death is named plainly* glosses `shia to lumeo.` as "she died".
- Canon uses "stack", "block", and "cluster" for the Slot 1 particles and defines none; *sentence*, *describer* and *descriptor*, and the three slots are also undefined in canon. Left by D197; the December assessment's section 8.2.

### Entries behind canon

Function words and interjections:

- Verified. `kona` says a name after it keeps `ne`, against D208. `ni`, `sa`, and `le` let the honorific stand without `ne` only once conversation has established the referent, and `ne` says published Phi keeps it at every mention.
- Verified. `me` says it stands at the outer edge of its phrase; `ku`, `li`, and canon put `ku` or `tu` outside it. D196 corrected `li` and not `me`.
- `hi` says the source inside `phe … pho` is the one the question is put to; canon adds that with a verb of knowing or wondering nobody is asked and it is the subject's own.
- `hia` says that before a noun the word is the adjective `tasa`, which reads as a bar on its own example `hia whomu`.
- `whau`'s example translates `moloi nia phelasi sheraki` as "searches the shelf"; the Phi says on the shelf. `ho`'s example is translated "probably", which is a likelihood and not a source. `henoi` says `henoi.` is a complete response, and the parser refuses every bare fragment answer.
- `kona` states the period after a call as a requirement; canon has no such rule and the parser accepts the call without it.
- Rulings missing from the entry of the word they govern: `lila` (no tense, no evidential, the three modal adjectives, `kelu` closing the frame); `whu` (a possessor is not a gap; how whose is said); `su` (no evidential, not inside `tha … tho`, no `pi su`); `pi` (its two pairs are the only ones); `no` (no evidential, not inside `tha … tho`, `ku` on an object who is the one addressed); `sha`, `sho`, and `she` (one quotation names one noun, none before a name after `ne`, `sho` cannot be quoted, an event noun may be named, a `she` frame holds at least one word, no honorific on a quoted name); `so`, `ke`, and `ti` (a future event has no witness); `lu` (nothing between condition and consequence, no second `lu`); `lue` (a passive names no doer); `hia` (a subject at hand who is not a third person); `theula` (both is the numeral with a deictic); `lao` and `shai` (`tu` may mark where the main clause begins); and `tu`, `ku`, `hu`, `whu`, and `miso` (the repair for a doubled word).
- `lia`, `mea`, and `hoi` recommend repetition without saying that each copy is an utterance of its own (`lia lia.` is barred, `lia. lia.` is not); `mea` and `pao` say a name may accompany them without the period that parts them.
- Entries whose examples show one construction where canon gives the word a second use, lowest priority: `mo`, `ko`, `ru`, `me`, `li`, `lo`, `ha`, `ra`, `ni`, `sa`, `le`, `ne`, `kona`, `no`, `ka`, `se`, `hi`, `ho`, `ke`, `ti`, `ki`, `na`, `lao`, `lila`, `whu`, `miso`, `riso`, `hia`, `nela`, `hina`, `ria`, `himo`, `seu`, `lu`, `pi`, `tha`, `tho`, `phe`, `pho`.

Content words:

- Verified. `sulime` calls `moeli` "the open place where a fire burns"; the entry for `moeli` says a hearth may be an enclosure. The module chapter repeats it.
- Verified. `monelu`'s usage note cites bare `mia monelu phaelo`, and `towhe`'s cites `mia towhe phaelo`; D204 gave these `ku`.
- Verified. `siora` and `phaelo` translate `mia ku siora phaelo.` as "I feel joy"; canon and the usage note of `phaelo` say gladness. D192's row says the entry was corrected.
- Verified. Four sound notes name a second word under the three-sound floor: `philima` with `phirae`, `whemura` with `wheiru`, `tukiro` with `turema`, `soneho` with `holume`. The validator passes a note when any one named word reaches the floor.
- `parelu`'s example sets evidence from the case under `ho`; `sowheri`'s uses `kau`, which promises the arrival the verb leaves open; `thiwhera`'s renders `kerui` (bright) as "light"; `korua`'s only example shows the anger compound; `kokapi`'s renders the bare word as "The hen", which now names a sex the Phi does not.
- Search terms: "expose" on `perawhi` (to reveal is `sirelu`); "microbe" on `tenuhi` is wider than the definition.
- The sound notes of `sukaro` and `sumeri` name the thermal set without `sulime`.
- `thepalu` and `melu`: one string is read two ways in neighbouring entries, and nothing in either says that context supplies the owner. The December assessment's section 5.3.
- Seven entries a reader reported in the December assessment's Appendix B.1 and nobody verified: `keloi` (`ru` dropped in the English), `helolu` (adjective `peloma` as a noun), `ruemi` (example lacks the `pa` its note requires), `sewharo` (example against definition), `whema` (usage says `seu`, example has `mua`), `whenuha` (definition a state, domain an act), `mipi` (place phrase before the subject).

### Reference pages behind canon

- Verified. Four examples put an adjective state bare before `phaelo`: `documents/grammar/particle_reference.md` lines 50 and 318, `documents/grammar/complementizer_reference.md` line 194, and `manual/part7_reference/quick_reference_grammar.md` line 22. No page states D204's rule.
- Verified. `complementizer_reference.md` line 176 translates `shelomu` (understand) as "know".
- Verified. `complementizer_reference.md` line 240 says a name in a call takes `ne` before any honorific; `particle_reference.md` line 730 lets the honorific stand alone only in the established conversational register; `documents/reference/particle_finder.md` shows the honorifics only after `ne`.
- Verified. `particle_finder.md` line 29 says bare `te` means the rain stopped; canon, `small_words.md`, and the particle reference say it is the stopping while it happens.
- Verified. `documents/reference/language_guide.md` line 53 renders `mia tiu whomu na turema` as "I must return home"; `tiu` promises no arrival.
- Rules on no reference page: how whose is said (D207); the spoken one addressed in a command and `ku` on an object who is that one (D194); what may stand around a condition (D184, D195); the limits on a quotation before a noun (D195); five rules of the `she … sho` frame (at least one word, a period inside, the person so named, a clock time or price, the source after the sentence in speech); how tense is counted inside a frame; the sentence before, around a quotation (D195); that the numeral counts the noun after the classifier (D210); the modal adjective frame itself, which the particle reference uses and never defines; and the possessor moved into a relative clause as a repair for a doubled word.
- `hia` has no section on any reference page.
- `quick_reference_grammar.md` line 69 gives `himo` people and `lipha` non-human living with no word on living parts; line 78 omits `tei` over a clause.
- `documents/reference/compounds.md` has no row for loneliness (`sonu` with `nuhe`), which canon says the registry settles, and its row for `korua therona` does not mention hatred.
- `particle_reference.md` line 219 says the original subject becomes the object under `ka`, true only of a verb with no object; line 373 lists one particle for each rank but the evidentials.
- `documents/grammar/preposition_reference.md` line 24 gives `roa` its about sense with speaking or knowing; canon adds asking and warning.
- `documents/reference/phonology_rules.md` does not say that the duplicate-syllable rule binds names, and illustrates with forms that are not words without saying so. `documents/reference/phonetics.md` lists voiced [w] for `wh` among the habits to lose and not [hw].
- `documents/reference/saying_which_you_mean.md` line 89 cites a canon bullet for the reach of `lu`, which the page does not treat.
- The manual glossary explains most gloss labels and not FOREIGN.COMP, SBJ, or PRED. The December assessment's section 7.2.
- The two module chapters of Part VII say their chapter table "introduces 30 roots", and the two module guides say "30 roots coined here"; D205 added `sulime` to one module and `tenuhi` to the other, and whether that figure should count them is unverified. The membership figures were corrected on 2026-12-12.
- `site/app.js` lines 390 and 396 still read the retired fields `concept` and `grammatical_notes`; D192's row says the site script no longer reads them.

### Questions for the maintainer

Each needs a ruling and is to be put singly, with its evidence.

1. **Several sentences inside `tha … tho`.** Canon rules them only for `sha … sho` and for a `lu` pair inside any frame. The parser accepts `shia tha pheralu so lepa. lo mia so thalo tho to haolu.` Two reviewers found this independently; the December assessment's section 4.4 asked it.
2. **The passive of a causative whose verb has an object.** `lopia shelu se ka theo.` (the child is made to read the book) sets two bare phrases before the verb, the parser refuses `ku` there (PHS119), and canon says a passive clause has no object to mark.
3. **What a command may carry.** Canon says aspect particles and `hu` may stand and gives no negative command. The parser accepts `no ma whepu.`, `no po whepu.`, and a caused command. Whether a wish with `su` carries tense is also unsaid.
4. **Which felt nouns take `nai`.** Canon refuses `mia kipona nai` and itself prints `thia shea ho nai`. The difference lives in the entries and in the rule PHS140 reads from them.
5. **Where the registries stand in the authority order.** Canon names `phonology_rules.md`, `small_words.md`, the compound registry, and the modules README as the complete set or the registry for a rule, and none has a rank.
6. **Joy or gladness for `siora` as a quality noun.** The entry says joy and canon says gladness.
7. **Edges the parser test could not decide from canon:** `so` beside `hi` in a relative clause under a past verb; a `tei` clause, which carries its own tense, inside a `lila` clause, which carries none; `riso` pointing back to the one made to act or to a recipient; a name before a felt noun and `nai`; `kelu` with a felt noun; `ko` before `ru mo` or `la mo`; `misa thia nila.`; a bare noun or a singular possessed noun as the subject of `riso`; a numeral standing with no noun (`ha ri shua.`); `li` before a deictic and a count (`li ha ri shelu`); the one made to act as the head of a relative clause; a stranded preposition before a manner word with no Slot 1 particle; `sha lia sho remo` as a phrase; a command as the consequence of a condition inside `tha … tho`; `ko` before a quantifier or `ria`.
8. **Judgement calls recorded as flagged and never confirmed:** the gloss "again" for `ture` (D131); the condition under which `hia` was added (D135); important, early and late, and the `no` sentence (D138); loose beside `ralu` (D141); `hi` with one's own feeling (D157); the "may have" row of the scope table (D158); a translation carrying the gender its source names (D173). Each stands in the files and was merged; none is an open task unless he reopens it.

### Work lost from earlier rows, needing the maintainer's word

- From D187, three things "still possible without the sweep": a core word list by frequency with a study deck (the November assessment's recommendation 33); the illustration of the sound system that needs no recording, which is consonant and vowel charts, a word list for every sound, and *The North Wind and the Sun* transcribed (the second half of its recommendation 5); and new Phi-first writing, a graded reader and one Phi-first text for each module (recommendation 34 and the text half of 29). The bridge of D202 and "one more sustained original Phi work" hold part of the last.
- From the December assessment's section 5, noted in passing and never taken up: usage notes that fence off an English homonym, near-synonyms found from the gloss list, a run of the reading test for the ledger, and a periodic reading of the dictionary.

### What the source-blind readers found

Two readers of one model took `phao ri himo manuwhe sawha.` as the two parents washing their hands, where the parent washing two hands was meant, and made the same error on `lohau ri lipha shonui phelu.` The two readers of the other model read both as meant and used the classifier to tell a person's part from an animal's. The sentences left the seam between subject and object open; `ku` closes it. The run is in `project/derivation_findings.json`.

## Parked corpus and tooling work

### Teaching pages that do not yet know `ku`

Status: Parked with the rest of the teaching pass, by the maintainer's instruction of 2026-11-24 that the structural questions come first.

D134 added a thirty-ninth particle. Canon, the references, and the manual teach it. These pages still say thirty-eight or give a particle inventory without it: `short_road.md` (the section heading "Thirty-eight particles keep their places", which `scripts/build_site.py` also pins), `primer/30_this_one_only_this_one.md` and `primer/README.md`, the Three Slots pamphlet (`00_title.md`, the Slot 2 pages, and `12_appendix.md`), `pamphlets/README.md`, and `pamphlets/catalogue.json`. The primer teaches no lesson on `ku`, and the Pronouns and Relative Clauses pamphlets do not mention it.

D185 and D186 add a fortieth and a forty-first particle, the subject opener `tu` and the verb opener `hu`. Canon, the entries, the particle reference, the particle finder, and the quick reference teach them. No teaching page shows either yet, and every page listed above that counts particles is now three behind. The manual's chapter on building sentences is where the three openers (`tu`, `ku`, `hu`) would be taught together.

### Teaching pages that do not yet know `hia`

Status: Parked with the rest of the teaching pass, by the maintainer's instruction of 2026-11-24 that the structural questions come first.

D135 added a fourth core pronoun and stated that an unsaid subject is the subject of the sentence before. Canon, the entry, and the manual's pronoun chapter teach both. The Pronouns and Topic-Drop pamphlet still teaches three pronouns (`00_title.md`, `01_three_words_one_shape.md`, `07_the_dropped_subject.md`, the exercises, and the appendix), and the primer and the Short Road do not mention `hia`.

### Text lines awaiting the reference sweep

Status: Parked by the maintainer's instruction of 2026-11-24 that the language is settled first and the texts are swept once afterwards.

D128 and D135 settle how Phi keeps third persons apart: `miso` for the subject's own, an unsaid subject for the same one continuing, `hia` for the other of two, and a name for anything else. The texts were written before those rulings. Nothing in them was changed. The study in `archive/reference_study.md` holds the measurements.

- Two `shia` in one clause, 38 clauses, 25 of them in `velveteen_rabbit`: 29 are the same person twice and take `miso` (`shia shia nophae hisae`, `shia muo shia pelio`); three are two different persons (`shia shia to ru kema lothea`, `shia seu shia shonui to whishela` in `news_from_nowhere/chapter_06`, `shia nua shia muo shelira to whapi`) and may take `hia`; five set a singular against a plural and stand.
- `velveteen_rabbit` 224, `shia roa shia to pa rato. shia to pa rotiku.`, where the source-blind English has the wrong rabbit whirl and dance. The source's "whirl round" is the wild rabbit turning on itself.
- Two improvised forms in `velveteen_rabbit`: `ha shia` for "this one" (218) and `phirae shia` for "the other".
- Names said where the source has only a pronoun: 75 in `velveteen_rabbit` by a word match on the source line. Some can become `hia`, `miso`, or an unsaid subject; each needs reading in place, and a text is free to keep its names.

`velveteen_rabbit` is certified, so a changed unit there needs fresh source-blind derivation under D102. What brings this back: the maintainer's word that the language-level items of the November 2026 assessment are settled.

### Text lines awaiting the roles sweep

Status: Parked by the maintainer's instruction of 2026-11-24 that the language is settled first and the texts are swept once afterwards.

D136 rules that a lone bare phrase before a verb is its subject and that an object standing alone takes `ku`, and it gives every verb entry a valency. The texts were written before both. Nothing in them was changed. The study is `archive/roles_study.md`. Unit numbers count the aligned blocks of each file in order.

- A lone object with its subject unsaid, which now takes `ku`: `news_from_nowhere/chapter_02` 9 (`whethalu lomare`); `chapter_05` 107 (`serao miona ma thumela`) and 117 (`whisola lokue thela thiranu`). These three came from reading 214 clauses once; the sweep should read the role column of the phrase-reading ledger again, file by file.
- A lone object after `nela`, `thona`, or `sola`, where `ku` stays optional and each line needs judging for whether a reader could take the phrase for a new subject: `news_from_nowhere/chapter_04` 99 (`sola mioru nai menoa nila`); `chapter_06` 62 (`nela sheloi thena po phelu`) and 63 (`nela sio mia shia to thinu`); `solarpunk_manifesto` 13; `the_report_at_dusk` 10 (`nela repha po nilaki`).
- `velveteen_rabbit` 215, `shia tha lo phirae tupiwha so ma nila tho to soliru`. The Phi is right under the rule (the other rabbits are the subject). Its derived English, "it would not see the other rabbits", is the misreading the rule answers and needs fresh source-blind derivation under D102.
- An intransitive verb given a bare object against its own entry: `news_from_nowhere/chapter_03` 67 (`hasi`, which takes `seu`), 206 (`lonae`, which takes `seu`), and 233 (`roke`, which takes `ka`); `chapter_05` 80 (`lonae`).
- `news_from_nowhere/chapter_06` 106 has a `tha` frame before `peshu`, which its entry calls intransitive while allowing reported content. The entry and the line should be read together.

What brings this back: the maintainer's word that the language-level items of the November 2026 assessment are settled.

### Lines and pages awaiting the repeated-word sweep

Status: Parked with the rest of the sweep. Ruled on 2026-12-10 (D190): no word stands beside itself.

The order ledger lists every sentence in the texts under PHL007, 24 when ruled, and may only shrink.

- A pronoun twice, 15 sentences: *The Velveteen Rabbit* (eight with `shia shia`, one each with `thia thia` and `mia mia`), *News from Nowhere* chapters 2, 3, and 6, and Gibran's *On Giving*. Most are a subject and its own possessor and take `miso`; where the two are different persons the second is `hia`. Each needs reading in place.
- Kinship, 8 sentences in *News from Nowhere* chapters 3 to 6: `phao phao phao` becomes `phao tenere` (D189).
- A name beside the same noun, 1 sentence: *The Velveteen Rabbit*, `ne tupiwha tupiwha`, which takes `ku` or a recast.
- The Relative Clauses pamphlet teaches the pattern and is outside the ledger: `04_headless_relatives.md` lines 84, 158, 164, 184, and 234 (`whu naphe naphe howhela`, `whu kealo kealo nila`, `whu thuroa thuroa`), `05_advanced_patterns.md` lines 12, 41, 58, and 70 (`whu whu`), and `07_exercises.md` lines 61, 118, 166, 239, and 243. Each takes an opener.

*The Velveteen Rabbit*, *On Giving*, and chapter 1 are certified, so a changed unit there needs fresh source-blind derivation under D102. PHL007 becomes a hard error once the texts are swept.

### A certified line that reads "long ago" as "before long"

Status: Parked with the rest of the sweep.

*The Velveteen Rabbit* line 898, `lo shia phoe laeno thimu to te kerui loa`, renders Williams's "that had long ago lost their polish", and its source-blind English says "Before long, they stopped shining." The Phi agrees with the registry row D187 added (`phoe laeno thimu` with `to` is long ago). The English is the misreading, and the unit needs a fresh source-blind derivation under D102 with the registry in the reader's packet.

### Lines and pages awaiting the condition's reach

Status: Parked with the rest of the sweep.

D184 rules that a `lu` condition governs exactly the sentence after it. Canon, the entry, and the two grammar references say so, and the parser already read it that way. Two things wait. In the texts, a consequence that the source carries over several sentences now needs its parts joined with `nela` or the condition said again; the lines are not counted, because only the meaning shows them, and each text is read for it at the sweep (*The Velveteen Rabbit* has the most conditions inside a frame, twelve). In the teaching pages, manual chapter 10 (`05_questions_requests_conditions.md`) teaches the pair without saying where it ends or that it may stand inside a frame.

### Teaching pages that state the old source boundary

Status: Parked with the rest of the teaching pass. These pages say that foreign words, quotations, or unadapted names cannot stand in a Phi sentence. Since D179 and D180 they can, inside `she … sho`. Canon, the protocol, the handoff, the references, and the entries are current.

- The manual: chapter 23, `01_where_source_material_lives.md` line 3 and `02_names_across_languages.md` lines 11, 13, and 17; chapter 19, `03_speech.md` line 39; `appendix_a_glossary.md` line 15. Chapter 23 teaches the whole boundary and needs a section on the frame; it does not yet show the spoken practice of D174 either.
- The Source Material pamphlet: `00_title.md` 7, `01_four_choices.md` 10 (the four choices become five), `02_names_and_adaptation.md` 11 and 13, `04_reference_without_an_atom.md`, `07_exercises.md` 7, `08_answers.md` 5, `09_quick_reference.md` 9.
- The Naming pamphlet: `00_title.md` 7 and 20; `01_a_name_is_a_word.md` 53 and 57; `02_the_announcing_ne.md` 7; `06_the_spoken_capital.md` 9; `09_exercises.md` 119; `10_appendix.md` 19.
- The Spoken Punctuation pamphlet: `01_one_silent_mark.md` 38, `03_the_quotation_marks.md` 39, `10_common_errors.md` 33, `12_appendix.md` 28 and 51. The Complementizers pamphlet: `01_understanding_embedded_clauses.md`, `05_quotative_sha_sho.md`, and `07_common_errors.md`, which teach `sha … sho` as the only quotation and do not know `she`.
- The book: `05_what_it_will_not_say.md` lines 19, 35, 37, and 69. Line 19 holds the sentence the maintainer doubted on 2026-07-13, and line 37 says `sha ... sho` gives no route around the rule.
- The source-material paragraph in each of the eight module chapters under `manual/part7_reference/modules/` and their guides under `documents/modules/`.

Pages that keep exact values outside are still right and need no change: the numbers chapter and the Ternary Numerals pamphlet (integers above 242), the words of time, the words of the exchange, the journaling page, the Short Road, and book chapter 11. They may gain one sentence saying that a figure someone spoke can be quoted.

### Teaching pages that do not yet know the naming quotation

Status: Parked with the rest of the teaching pass.

D178 lets `sha … sho` stand directly before a noun and describe it, and D179 adds `she … sho` for words that are not Phi. Canon, the entries, the complementizer reference, and the quick reference teach both. None of these pages shows either construction yet: manual chapter 19 (`03_speech.md`), the Spoken Punctuation pamphlet (`03_the_quotation_marks.md`, whose line 15 speaks of the matrix predicate as what follows `sho`), the Naming pamphlet, and the primer lesson that introduces quotation (`21_the_elders_story.md`).

### Teaching pages that do not yet know the lone-phrase rule

Status: Parked with the rest of the teaching pass, by the maintainer's instruction of 2026-11-24.

Canon and the manual's page on building sentences teach the rule and the three kinds of verb. The primer, the Short Road, and the Three Slots, Relative Clauses, and Pronouns pamphlets do not. Where one of them shows `ku` before a lone phrase as a free choice, it now understates the rule.

D145 lets `ku` open the complement of `nai` or `kelu`. Canon, the particle reference, the particle finder, and three manual pages teach it (Slot 2 particles, building sentences, and expressing possession). The primer, the Short Road, and the pamphlets do not. `ku` stays optional, so no text is wrong for lacking it, but the texts hold 271 clauses on `nai` or `kelu` that divide in more than one way, to be read for it in the sweep. Per text: `a_second_way_for_water` 5; `babel_text` 4; `care_and_coercion` 4; `gibran/on_children` 3; `gibran/on_giving` 9; `gibran/on_love` 4; `gibran/on_work` 3; `heart_sutra` 7; `little_prince_excerpts` 1; `metta_sutta` 1; `news_from_nowhere/chapter_01` 15; `chapter_02` 31; `chapter_03` 43; `chapter_04` 20; `chapter_05` 21; `chapter_06` 25; `north_wind_and_sun` 1; `schleicher_fable` 1; `solarpunk_manifesto` 13; `the_mended_wall` 2; `the_report_at_dusk` 1; `the_worth_of_a_fallen_branch` 8; `velveteen_rabbit` 49. The count is structural and an upper bound: most of these a reader divides rightly by sense. The twenty-two units that open on a pronoun and a noun, the shape readers found hardest, come first: `gibran/on_children` 6; `gibran/on_giving` 11, 29; `gibran/on_work` 27; `little_prince_excerpts` 2; `news_from_nowhere/chapter_02` 8, 156, 211; `chapter_03` 119, 176, 211; `chapter_04` 63; `chapter_05` 205, 244; `chapter_06` 9, 25; `velveteen_rabbit` 6, 36, 95, 167, 324, 367. Several of these works are certified, and a changed unit there needs fresh source-blind derivation under D102. D145 also settles how a causative with three bare phrases is said when the one who causes and the one made to act could run together: the caused event takes a clause of its own under `pilewha`. The texts hold 54 such causatives, and 26 of them divide in more than one way, to be read in the sweep: `a_second_way_for_water` 17, 73; `babel_text` 9; `care_and_coercion` 38; `gibran/on_giving` 9, 26; `gibran/on_work` 27; `heart_sutra` 29; `news_from_nowhere/chapter_01` 38; `chapter_02` 39, 118, 225; `chapter_03` 92, 119, 216, 217; `chapter_05` 108, 226; `chapter_06` 14, 63; `north_wind_and_sun` 6; `schleicher_fable` 3; `solarpunk_manifesto` 18; `the_worth_of_a_fallen_branch` 28; `velveteen_rabbit` 60, 95. Most are causatives of a state (`hiso ka kelu`), where sense divides them.

### Teaching-page lines found by the December 2026 assessment

Status: Parked with the rest of the sweep. Found on 2026-12-10 by the readers of `build/phi_language_assessment_2026_12.md`; D192 corrected the entries, canon, and the reference pages and left these.

Left behind by the renames of D183 and D191, where the word was replaced and what stood beside it was not:

- `primer/03_big_and_small.md:43` says that `peloru` and `pelare` "differ only in their final vowel", which was true of the older form. (The six wrong syllable breakdowns that stood in this list were corrected in D201 by the maintainer's ruling.)

Older slips that no ruling waits on:

- `primer/30_this_one_only_this_one.md:30` has the preposition after its object (`wheo li thia seu nophi loa.`).
- `primer/24_the_news.md:47` and `:54` explain `sulae ti sano. wheo ke sano. phao ho sano.` as three other people's sources; by D157 each names the speaker's.
- `primer/14_the_rules_of_the_house.md:57` translates `ruela` (path) as "rule"; `primer/27_the_wish.md:7` uses `whelao` (good) for "well"; `primer/15_at_the_market.md:55` asks about tomorrow with no `so`.
- `short_road.md:124`, `book/00_the_boatman.md:24`, which is the same sentence, and `texts/news_from_nowhere/chapter_02.md:779` have a period before `sho`. `short_road.md:151` and `texts/care_and_coercion.md:1` give a title with the question word `wheno`.
- `manual/part4_grammar/ch09_particle_system/05_slot_2_word_level.md:97` has the heading "we and li"; the particle is `me`.
- `manual/part4_grammar/ch11_nouns/08_the_words_of_place.md:38` has `keruko kuri` with no `ne`, as canon did until D192.
- `manual/part4_grammar/ch12_numbers/05_conscious_calculation.md:33` uses `therilu` (rest) for what remains; the word is `manolu`.
- `manual/part5_complex/ch20_relative_clauses/03_headed_relative_clauses.md:90` relativizes the object of intransitive `thalo`, and `:96` glosses a clause that has its own subject `shia` as "The person who told"; `04_headless_relative_clauses.md:56` has "created" with no `to`.
- `manual/part6_mastery/ch22_living_in_phi/01_daily_practice.md:15` uses `phelole` (light in weight) of a morning.
- Translations that follow the entries D192 corrected: `siora` rendered "joyful" in `manual/part4_grammar/ch11_nouns/10_the_words_of_the_heart.md:36`.

### The readers' fuller lists for the primer, the manual, and the entry pages

Status: Parked with the rest of the sweep. These are the notes of the readers behind the December 2026 assessment's sections 6.1 and 6.2, as they reported them on 2026-12-10 against the files of that day. Until 2026-12-12 they stood only in an untracked report and in session scratch. Lines listed in the section above are not repeated. A line the maintainer has since corrected is left out (the six syllable breakdowns of D201 and `primer/30_this_one_only_this_one.md:29`). The line numbers want checking against the file before any edit.

The primer, Kia, and the Short Road, where canon now says otherwise:

- "Thirty-eight particles": `short_road.md` lines 25 and 27; `primer/README.md` line 85; primer chapter 30 line 47 ("That is the last of the particles. Thirty-eight small words"); chapter 31 line 7 ("every particle in the language"). The ladder teaches 38 of 41.
- Primer chapters 7 (lines 3, 38), 8 (3, 64), 9 (3), and 13 (3) say the small words stand immediately before the verb and that time is the modifier closest to the doing. Canon puts manner between the Slot 1 block and the verb, and chapters 14 (line 40, `na ma sonu whishe`) and 18 (line 49, `po nuawhe thuroa`) do so without comment.
- Chapter 9 lines 15 and 43 gloss `si` as "still happening"; still is `tei nosa` with `si`.
- Names without `ne`: 22 lines in chapters 17 to 24. Chapter 16 line 17 teaches `ne` before every name and the conversational omission is never taught. `sulae` is warm and `siora` is glad, so the parser reads four as adjectives (PHL001 at 19:49, 20:21, 20:22, 24:47), and `sulae shua.` (24:19) is "warmth comes".
- Chapter 20 line 22, `nosa lopia tha siora so shua tho sano.`: an adjunct before an explicit subject.
- Past events with `hi` and no `to`: chapter 24 lines 8, 20, 47, 48, and `manual/part6_mastery/ch22_living_in_phi/01_daily_practice.md:26` and `02` line 14 (`mia norawhi hi nila.`, "I saw the dusk").
- Chapter 27 line 31, `su thia whomu whireo turema`: a goal takes `kau`, and `whireo` stands bare as an adverb.
- `kia.md:23`: "The opening lo leans toward lothea, love; the final a · u falls away like a howl", a picture of meaning with no kinship recorded.
- `short_road.md` lines 141 to 143: "`ne sulae`, a person called Warm" and "A content-word name retains its lexical association"; canon says a name gains no dictionary meaning.
- `manual/part3_phonology/ch08_music_of_phi`: `02` line 24 says a particle begins on a closure and a bracket on a breath (ten particles begin with `h` or `s`); `06` line 7 says quotations use `sha` and `sho` only.
- `manual/part6_mastery/ch21_social_context/04_register_and_formality.md:23` lists `hi`, `ti`, and `ho` and omits `ke`.

The primer's English against its Phi:

- Chapter 15 lines 33 and 65: `silawho` (village) as "market". Chapter 16 line 48: "May we" with no `po`. Chapter 17 line 7, `ne siora me shua`: the place of `me`; also line 46. Chapter 19 line 24. Chapter 21 line 9: `nophi luera philo nai` as "the story concerns past days". Chapter 22 line 44: `whu mia loami to loa miona` as "The one who gave me a gift", with no `seu`. Chapter 24 line 20: `siora mia shane`, no `seu`. Chapter 25 line 44: a past rendered as present. `manual/part3_phonology/ch08_music_of_phi/05` line 86: `lo mioru shiro` as "(the beautiful tree)".
- Chapter 25 line 31 uses the passive of a causative (`whonepa hiso to se ka kelu`) one chapter before `ka` is taught.

The primer's path, for the plan of D202:

- The signposts that say the course ends at chapter 24: 18:59, 23:48, 24:3, 24:58. The pointers to the wrong manual chapter: 6:75 and 17:56 (to chapter 21), 12:77 (to chapter 23), 16:75 (to chapter 9).
- What a finisher has never met, in the reader's order: content questions (none of the seven gap-words is taught); `ku`, `tu`, `hu` and the lone-phrase and unsaid-subject rules; `lao`, `pheo`, `phoe`, `whau`, `shai`, `lila`, `tei`; 21 of the 27 prepositions (taught: `mua`, `nia`, `lue`, `seu`, `kau`, `sheo`); a name that is not Phi-shaped, `she … sho`, and forming one's own name; `hia`, `miso`, `riso`, the owner from context, and having with `phelu`; evidentials beyond the main clause and the Slot 1 order; `ha` and `ra` as this and that; `ture`, still, already, not yet, `thona`, often, sometimes, never; need not, `naseme`, `tiale`, may not, permit, forbid; quantifiers, numerals above eight, `mepe`; the two conversion rules as rules, `kelu`, the feeling patterns; colours, body parts, kin, and the discourse markers other than `whekai`.
- Chapters 1 to 13 run smoothly. Chapter 15 adds sixteen items and chapter 16 seven function words; chapters 19 to 22 each add an embedding device with no consolidation. In *The North Wind and the Sun* the primer covers about 63 percent of running words and fourteen function words are untaught. The primer has no exercises, answer key, or cumulative word list.
- What to keep: one household and one running joke; one sentence shape for each chapter, taught by contrast; every page says what grammar cannot do; the complement stands before the stack in every sentence.

The manual's Parts IV and V, where canon now says otherwise:

- "Thirty-nine" particles in `ch09_particle_system/01_introduction` lines 13 and 23, `ch16_evidentiality/06` line 54, and `ch20_relative_clauses/04` line 65, while Part III already says forty-one.
- The closed Slot 1 list lacks `hu` (`ch09` `02` lines 23 to 30, `04` lines 9 to 11), and the Slot 2 nest lacks `tu` (`ch09` `05` line 153).
- A source name "stays outside the Phi passage" (`ch09` `05` line 129) and "the original remains outside the Phi sentence" (`ch19` `03` line 39); both are now `she … sho`. `ch20` `02` line 39 lists three frames where there are four.
- `ch09` `04` line 19 says embedded clauses carry their tense relative to the main clause, against canon's rule for adverbial clauses and against `ch19` `04` line 29.
- `ch10` `04_building_sentences` line 78 says four places fall outside the lone-phrase rule; canon has five, and the fifth is at line 88 uncounted.
- `ch13` `02` line 36, "Three singular forms"; `ch13` `03_reflexive_miso` line 35, "A plain shia in that place would point at someone else's home", which is now `hia`. `shia` is glossed "other friend" or "another being or thing" at `ch11` `06` line 26 and `ch13` `01` line 38 and `02` line 9.
- `ch16` says "the speaker" throughout; whose source an evidential names is taught only for the matrix case at `ch19` `03` lines 63 to 71.

Rulings in canon that Parts IV and V never teach: `hu`; `tu`; a describer before `ne`; a condition governs the next sentence; adjunct order as a rule; the complement before the Slot 1 stack and manner between stack and verb, shown and never stated; the details of `ku`; context supplies the owner; `hune`, `somo`, `lahi`; the prepositions `roe`, `nua`, `phea`, `whuo`; `kamo` takes `mua`; `kimopa`, `kepuno`, `tenere`; no word beside itself; an unsaid subject continuing `hia`; the layers of Slot 1 scope and `ma` with aspect; the modal adjectives under `lila`, `saluhe`, `hinoma`; `ku` as the remedy for `ka` against `ke`; whose source; `she … sho`; a quotation naming its noun; the list of quotative verbs with `manushi`; the source after the sentence in speech; the rest of the "when" family; that a `lila` clause carries no tense.

The manual's examples:

- `ch19` `02` line 82, `shia phe thela peloru thuroa pho shelomu.`: `thela` before the subject, against the manual's own rule.
- `ch19` `04` line 80: `moloi nia phelasi sheraki` as "searches the shelf".
- `pheralu to nai` as "It rained" at `ch18` `02` lines 10 and 52 and `ch19` `04` lines 112 and 166, against the manual's own `pheralu lepa`.
- `ch12` `04` line 17: `ta noa`, "first position", breaks the ordinal rule taught just above, and the manual gives no reason; the entry backs the form.
- `ch13` `01` line 42 and `02` line 18: `shua` as "arrive", which is `kamo`.

The manual's order and clarity: the seam passage of `ch10` section 4 (lines 50 to 90) stands in the first sentence lesson and leans on chapters 15, 17, 19, and 20; frames are used before chapter 19; existential `nai` is used and never taught; `seu` is never introduced; relative tense has no example; chapter 20 gives no way to tell the role of the head; `shia whelao thumela` is taught as plain "They teach well" at `ch18` `03` line 40 after `ch10` `04` line 60 used it as the model of two readings; name atom, onym, gap-word, matrix, the registry, depictive, and the nature-now rule are used undefined; and five rules have no example (two unknowns, `misa` after a dropped subject, caused refraining, `henoi ma nai`, dropping `ne` in conversation). The manual also keeps mnemonics that picture a meaning in the mouth (`ch14` `04` lines 21, 31, 41, 57; `ch15` `05` line 88); D162 binds the entries and not the manual.

The reader's verdict on the manual: no chapter needs rewriting whole. Rewrite `ch19` section 3, `ch10` section 4, `ch9` section 2 and the tail of section 5; add sections in chapters 16, 15, 13, 11, and 20; chapter 17 is sound. What to keep: `ch10` `04` lines 50 to 76; `ch13` `01` lines 50 to 84; `ch15` `05` lines 70 to 82; `ch19` `04` lines 95 to 105; `ch14` `07` lines 146 to 188; `ch11` `09` lines 84 to 154; `ch09` `05` lines 65 to 95; `ch16` `06` lines 16 to 42; `ch12` `05` lines 13 to 17.

Measured by the December assessment's section 8.5 and listed nowhere else: em dashes remain in older reader-facing prose, about three hundred in the manual, about forty in the pamphlets, and four in the book. The primer and the lexicon have none.

Two teaching pages still carry a sentence that D198 replaced in an entry (`manual/part4_grammar/ch16_evidentiality/04_reportative_ti.md:9` and `pamphlets/evidentiality/02_witness_hi.md:26`). Each is lawful where it stands.

### Text lines the order ledger holds and this ledger had not named

Status: Parked with the rest of the sweep. Found by the records audit of 2026-12-12.

`documents/validation/sentence_order_baseline.txt` is generated, and continuous integration checks it. It lists every sentence that parses and has a reading against canon's order, by advisory code, and the sweep reads all of it. The lists in this ledger named only part:

- **PHL003, a period before `sho`:** about thirty rows, nearly all in chapters 2 and 3 of *News from Nowhere*, with `short_road.md:124` and `book/00_the_boatman.md:24`. Every row is a fault: D128 rules one frame for one speech.
- **PHL004, an adjunct before an explicit subject:** about ninety rows, most in chapters 3, 5, and 2 of the novel and in *The Velveteen Rabbit*. D128 says the texts are repaired as each is certified. Some rows are false: the check of 2026-12-12 found the advisory firing on a time phrase of two nouns with the subject unsaid and in commands, and the parser is to be corrected before these are read.
- **PHL001, a manner word outside the Slot 1 block, and PHL002, an object before a prepositional phrase:** about eighty and about forty rows, most in chapters 2, 3, 5, and 6 of the novel and in *The Velveteen Rabbit*. Some are accepted readings, such as a quality noun that is the verb's object, and nobody has recorded which.
- **PHL005, PHL006, and PHL007** are named in the sections above.

Text errata that D187 said this ledger listed, and it did not:

- `texts/news_from_nowhere/chapter_02.md` lines 250 and 265: `mia ru to whakomi` and `ru to ki tiwha`, a degree particle before the tense where every other line has `to ru`. The parser refuses the first when the sentence stands alone (PHS113); the full run does not report it.
- `texts/gibran/on_work.md` line 56: `thia shewho lioru lothea`, where the descriptor stands before the object and reads "you love true life".
- Three reports of the November assessment's Appendix B that nobody has verified: a stray `to` in present-tense speech in chapter 4 of the novel; notes to *The Velveteen Rabbit* that cite forms no longer in the text; unframed speech in the *Heart Sutra*.

### Teaching pages that state the classifier and the irrealis as they stood before D210

Status: Parked with the rest of the sweep. D210 changed canon, the entries, and the references, and left these.

A person's living parts take `himo`, and `lipha` is for non-human life:

- `manual/part4_grammar/ch11_nouns/04_classifier_system.md`: the table row for `lipha`; "Animals, plants, fungi, living body parts, seeds, and eggs can take `lipha`"; and "A living ear takes `lipha`" under the nature-now rule.
- `pamphlets/ternary_numerals/03_the_four_natures.md`: "Living parts of living beings take `lipha`" with `ri lipha shonui` as the ears of a living listener, and the scope given for `lipha` in the opening paragraph.
- `pamphlets/ternary_numerals/10_appendix.md`: the row that gives `lipha` "living beings, living parts" with the ear among its examples.
- `manual/part2_soul/ch03_five_pillars/05_pre_industrial_wisdom.md` and `manual/appendices/appendix_a_glossary.md`: "`lipha` for non-human living beings and living parts" is right as far as it goes and does not say where a person's parts belong.

`he` is the speaker's stance, and an imagined condition takes `lu he`:

- `primer/23_weather_plans.md`: "`lu he` marks conditions treated as counterfactual or impossible".
- `manual/appendices/appendix_a_glossary.md`: "for a condition that did not or cannot hold".

Noted and left: `pamphlets/spoken_punctuation/07_twenty_complete_utterances.md` says of `nuo` that either vowel may lengthen to match the wait. D210 took the sentences about length out of the entries and did not bar the practice, so the line is lawful. Whether a teaching page should say what the entries no longer say is the maintainer's to decide at the sweep.

### Reference pages for the class rules, valency, and the interjections

Status: Open, needing the maintainer's word. Left by D196 on 2026-12-10 and entered here on 2026-12-12.

D196 brought the reference pages level with canon and noted three that do not exist: a page on the class rules (which words may stand as noun, verb, or adjective, and what each derives), a page on valency (the four values and what each verb takes), and a page on the interjections. Canon holds every rule concerned, so this is a gap in the references and not in the language. Five lexicon readers who had only the quick reference reported lawful sentences as errors for want of the first two.

### What the primer is for (decided 2026-12-11, D202)

The primer was built to teach every particle and no longer does. The December 2026 assessment (section 6.2) found that a learner who finishes it has never met a content question, a name that is not Phi-shaped, the openers `ku`, `tu`, and `hu`, the clause relators, or `hia` and `miso`, and it set out three courses. The maintainer chose on 2026-12-11. No primer work starts until he opens the sweep; this is the plan the sweep follows when he does.

- **Into the ladder:** the question words (`sua`, `hina`, `wheno`, `kua`, `misa`, `thela`, `ria`) and names, with `she … sho` and how to say one's own name. A beginner needs these on the first day.
- **The rest of the ladder stays as it is**, corrected by the sweep: the lines listed in this file, the four signposts that still say the course ends at chapter 24, and the four pointers to the wrong manual chapter.
- **A graded bridge from chapter 30 to the first text** carries what the ladder does not teach: the openers with their two reading rules, the clause relators (because, after, before, while, although, in order to, until), `hia`, `miso`, and `riso`. The assessment noted that *The Mended Wall* already opens with the primer's own storm, wall, parent, and cat in sentences under five words, and that the primer never mentions it.

Not decided: where in the thirty chapters the question words and names go, whether the bridge is a new part of the primer or a separate page, and whether the primer gains exercises or a cumulative word list.

### Text lines the parser checks of D208 report

The checks added in D208 refuse shapes that canon already barred. They report these lines in a full `--docs` run. Each waits for the sweep, and a certified text needs fresh source-blind derivation under D102 when its line changes.

- A tense inside a `lila` clause: `texts/babel_text.md:44` (`so`). `texts/velveteen_rabbit.md:2242` is reported too and is lawful: its `to ki` stands in a relative clause inside the `lila` clause, which canon allows, and the parser is wrong to refuse it. The line is not to be changed.
- `li` on a quantity: `texts/gibran/on_love.md:119` (twice), `texts/news_from_nowhere/chapter_01.md:244`, `texts/news_from_nowhere/chapter_05.md:1153`, `texts/solarpunk_manifesto.md:130`, `texts/velveteen_rabbit.md:233`.
- `miso` as a lone object with no `ku`, which reads as a subject: `texts/gibran/on_love.md:155`, `texts/news_from_nowhere/chapter_03.md:1147`.
- `lo riso` for `riso lo`: `texts/news_from_nowhere/chapter_02.md:647`.
- Advisory only: `texts/news_from_nowhere/chapter_03.md`, `shia mia lo haolu to la therua hasi.`, an object before intransitive `hasi`, which takes the awaited thing after `seu`.
- `hi` beside `so` (D209): `texts/a_second_way_for_water.md:162`.
- Advisory only (D209): twelve text sentences where a noun subject follows a time or place phrase that opens the clause; the order ledger lists them under `PHL004`.

### Text lines awaiting the ordinary-words sweep

Status: Parked by the maintainer's instruction of 2026-11-24 that the language is settled first and the texts are swept once afterwards.

D137 coins `tasa` (other), `sute` (happen), `pumi` (use), `seme` (easy), `teoki` (warn), and `soaru` (apologize). The texts were written before them and keep their earlier devices. Nothing in them was changed. Each list is a word match on the source line, so every unit needs reading against its source: many lines with "other" rightly keep `phirae` where the sense is different, and many with "use" are "used to", which is habit. Unit numbers count the aligned blocks of each file in order.

- `phirae` where the source says other, another, or else, some of which are now `tasa`: `babel_text` 7; `gibran/on_giving` 25; `gibran/on_work` 6, 17; `heart_sutra` 33; `metta_sutta` 9, 22, 23, 24; `news_from_nowhere/chapter_01` 21, 77; `chapter_02` 209; `chapter_03` 1, 44, 119, 120, 161, 175, 183; `chapter_04` 72; `chapter_05` 4, 22, 75, 144, 147, 152, 167, 213, 250, 258, 273; `chapter_06` 5, 20, 26, 72, 74, 98, 113; `solarpunk_manifesto` 32; `velveteen_rabbit` 12, 29, 46, 57, 215, 263, 327, 345, 409, 413, 420. One line already improvises `phirae shia` for "the other", which is now `hia`.
- `nai`, `kelu`, `phoa`, or `shua` where the source says happen, now `sute`: `news_from_nowhere/chapter_01` 2; `chapter_02` 119; `chapter_06` 14, 43; `solarpunk_manifesto` 38; `velveteen_rabbit` 63, 69, 70, 72, 85, 90, 160, 356.
- `kethua ma`, `reshi`, or another device where the source says easy or easily, now `seme`: `metta_sutta` 4; `news_from_nowhere/chapter_01` 77; `chapter_02` 103, 189; `chapter_05` 136, 164, 268; `chapter_06` 97; `tao_te_ching` 36, 38, 42, 43; `velveteen_rabbit` 72, 204.
- Use as a verb, to be read for `pumi`: `news_from_nowhere/chapter_01` 19; `chapter_02` 88; `chapter_03` 20, 156, 159, 169, 187; `chapter_05` 99, 135, 181, 189, 199, 232, 242, 272; `chapter_06` 72; `solarpunk_manifesto` 32, 33; `tao_te_ching` 16, 18, 20; `velveteen_rabbit` 352, 407.
- Warn and sorry: `news_from_nowhere/chapter_05` 76; `chapter_06` 74; `solarpunk_manifesto` 3.

Several of these texts are certified. A changed unit there needs fresh source-blind derivation under D102. The primer, the pamphlets, and the Short Road do not teach the six words. What brings this back: the maintainer's word that the language-level items of the November 2026 assessment are settled.

D138 coins `rese` (sort), `kothe` (problem), `hanelo` (avoid), `tetaru` (opposite), `hatura` (urgent), and `sekuna` (accuse), and records how ten other words are already said. The same parking applies and nothing in the texts was changed. Each list is again a word match on the source line, so every unit needs reading against its source. No source line says problem, urgent, blame, or accuse.

- Kind of or sort of, to be read for `rese`; several of these use `kire`, and a hedging "a kind of" rightly keeps `phea`: `news_from_nowhere/chapter_02` 163; `chapter_03` 157, 159, 162, 168, 195; `chapter_04` 83, 98; `chapter_05` 243, 257; `chapter_06` 4, 11, 51, 65; `velveteen_rabbit` 198, 284.
- Opposite or contrary, to be read for `tetaru`: `news_from_nowhere/chapter_01` 63; `chapter_03` 12; `chapter_04` 62; `tao_te_ching` 4.
- Avoid, now `hanelo`: `solarpunk_manifesto` 13.
- False, to be read for `phelira` before the noun; the Heart Sutra line is the relative-clause chain the assessment quoted: `heart_sutra` 30; `solarpunk_manifesto` 4.
- Early and late, to be read against `phoe theali thimu`, `pheo theali thimu`, `thorui`, and `lumae`: `news_from_nowhere/chapter_01` 35; `chapter_02` 16, 25, 62, 176, 181; `chapter_03` 83, 165; `chapter_04` 69, 97; `chapter_05` 132, 186, 187; `chapter_06` 46, 98; `tao_te_ching` 46; `velveteen_rabbit` 321.
- Expect and guess, to be read against `ho`, `remo` with `so`, `hasi`, and `hirune`: `news_from_nowhere/chapter_01` 6; `chapter_02` 33, 58; `chapter_04` 3, 82, 83, 106; `chapter_06` 4.
- Remind, similar, succeed, survive, and important, which the texts already render by the recorded devices and which need only a confirming read: `news_from_nowhere/chapter_03` 16, 102, 209; `chapter_06` 112; `tao_te_ching` 28, 29.

The primer, the pamphlets, and the Short Road do not teach these six words either.

D139 coins `mipi` (baby) and records how nine other words for people and places are already said. No source line says baby or infant, so the word leaves no text line behind. The texts already render the other nine by the recorded devices; a confirming read of `news_from_nowhere/chapter_04` 51 and `chapter_06` 7 (crowd) is all that is owed. The teaching documents do not teach `mipi`.

D140 coins `hopu` (hole), `riti` (line), `lakari` (map), `ripati` (ladder), `mepe` (half), `kitenu` (corner), and `sikuno` (list). The same parking applies and nothing in the texts was changed. Each list is a word match on the source line. No source line says map, list, ladder, fence, or ore.

- Line or row, where three units stretch `sima` (thread) and are now `riti`: `news_from_nowhere/chapter_01` 53; `chapter_02` 123; `chapter_03` 137, 229.
- Half, to be read for `mepe`; half as a degree (half awake, a half smile) rightly keeps `la` or `kesho`: `gibran/on_work` 30; `news_from_nowhere/chapter_02` 5, 40, 48, 136; `velveteen_rabbit` 285.
- Steps let down into a boat, written `kalei thena`, to be read for `ripati`: `news_from_nowhere/chapter_02` 51.
- Burrow, which keeps `nowhu` (cave) and needs only a confirming read against `hopu`: `velveteen_rabbit` 122, 147.
- Corner, where the texts write `shuna` (edge) or `phanoi` (portion) and are now to be read for `kitenu`: `news_from_nowhere/chapter_03` 37, 217; `velveteen_rabbit` 150, 329.
- Gate, which the texts already render by the registered compound or a temple phrase and which needs only a confirming read: `gibran/on_work` 29; `news_from_nowhere/chapter_04` 96.

The teaching documents do not teach these seven words.

D141 coins `tumana` (bend), `sotira` (hang), `rikina` (twist), `supili` (wrap), `teneki` (tight), `mohula` (loose), `soleki` (follow), `narine` (blind), and `mihonu` (deaf). The same parking applies and nothing in the texts was changed. Each list is a word match on the source line. No source line says twist, bury as a verb of its own, or deaf.

- Bend, where the texts write `luwhi ka kelu`, and bow as a greeting, written `koma mulu kiroa loa`, to be read for `tumana` and `mulu tumana`: `gibran/on_children` 16, 17; `news_from_nowhere/chapter_03` 189, 205, 232.
- Hang, written `ka ruemi`, `leo ... nai`, or `ka ralu manolu`, now `sotira`: `news_from_nowhere/chapter_03` 186; `chapter_05` 54; `north_wind_and_sun` 11.
- Follow, written `noe` with a motion verb or `ruela thalo`, to be read for `soleki`: `gibran/on_giving` 6; `gibran/on_love` 3; `news_from_nowhere/chapter_02` 141; `chapter_06` 35.
- Wrap, where `se lomare` for a body in a cloak may rightly stay, to be read against `supili`: `north_wind_and_sun` 2, 6; `velveteen_rabbit` 295.
- Tight and loose, written `mo noshi`, `kema`, and `ralu`, to be read for `teneki` and `mohula`: `north_wind_and_sun` 7, 11; `velveteen_rabbit` 74, 112.
- Translate, written `solae` (explain), to be read for `shoraku`: `news_from_nowhere/chapter_05` 121.
- Fill, lift, and shine, which the texts already render by the recorded devices and which need only a confirming read: `gibran/on_giving` 26; `news_from_nowhere/chapter_02` 3; `chapter_03` 44; `chapter_06` 55; `north_wind_and_sun` 10; `tao_te_ching` 50; `velveteen_rabbit` 385, 400, 403.
- Blind as a figure, in Gibran's all urge is blind, which rightly keeps `mawha keiro nila` and is not `narine`: `gibran/on_work` 14.

Several of these units are in certified works and need fresh source-blind derivation under D102 if they change. The teaching documents do not teach these nine words or `manushi` (sign). Two parked pamphlet pages name the quotative frame verbs as four and now understate canon, which lists `manushi` as a fifth: `pamphlets/spoken_punctuation/03_the_quotation_marks.md` and `pamphlets/complementizers/05_quotative_sha_sho.md`.

D142 coins `pemuki` (pig), `kokapi` (chicken), `tamoha` (thigh), `nesile` (eyebrow), and `tariki` (fox), and registers `kaelo kirae` (sugar), `nuore phiene` (vegetable), `whila nireku` (louse), and `mirae whila` (eyelash). The same parking applies and nothing in the texts was changed. No source line says sugar, spice, pig, fox, lizard, turtle, louse, or thigh.

- The fowl-house, written `pelare whomu` (bird house), now `kokapi whomu`: `velveteen_rabbit` 317, 329.
- Knit his brows, written with `komeri` (forehead), to be read for `nesile`: `news_from_nowhere/chapter_04` 102. The brow that is mopped or written upon is the forehead and rightly keeps `komeri`: `gibran/on_work` 11; `north_wind_and_sun` 13.
- Cabbages and turnips, written `kosha nuore` (field food), to be read against `nuore phiene`: `news_from_nowhere/chapter_06` 11.

The teaching documents do not teach these five words or the four compounds.

D143 coins `tiliku` (bicycle), `kepuno` (shop), `kimopa` (photograph), and `sinaro` (internet), and registers ten compounds, among them `silawho ruela` (street), `sorila lokue` (farm), and `newhu shane` (news). The same parking applies and nothing in the texts was changed. Each list is a word match on the source line. No source line says compost, hospital, battery, turbine, windmill, photograph, camera, or film, and the one match for internet is a false one.

- Shop and shops, written `whisola whomu`, `loa nela pilu whomu`, or `whisola lokue`, now `kepuno`; this is the whole of the shopping scene in chapter 6: `news_from_nowhere/chapter_02` 105; `chapter_05` 117; `chapter_06` 1, 10, 12, 30, 47, 53, 61, 87, 99. Market rightly keeps `whisola lokue`.
- Street, written bare `ruela` or `whomu ruela`, to be read against `silawho ruela`: `news_from_nowhere/chapter_04` 4, 99; `chapter_05` 8, 194; `chapter_06` 1, 3.
- Bicycles, described as transport devices with two wheels, now `tiliku`: `solarpunk_manifesto` 24. The work is certified.
- Farmhouse and farm, written `telo whomu` and by a description, to be read against `sorila lokue`: `news_from_nowhere/chapter_03` 53; `chapter_05` 96.
- Good news, written with `haolu`, to be read against `newhu shane`: `news_from_nowhere/chapter_03` 93.
- Machine and engine, which the texts already render with `keli` and which need only a confirming read: `news_from_nowhere/chapter_02` 97; `chapter_03` 159, 160; `velveteen_rabbit` 14.
- Picture and picture book, which rightly keep `kire` because nothing says they are photographs: `news_from_nowhere/chapter_02` 71; `chapter_03` 162; `velveteen_rabbit` 289, 316, 329.

The teaching documents do not teach these four words or the ten compounds.

### Text lines awaiting the small-words sweep

Status: Parked by the maintainer's instruction of 2026-11-24 that the language is settled first and the texts are swept once afterwards.

D130 and D131 settle how Phi says again, still, already, not yet, no longer, even, at once, and when. The texts were written before those rulings and keep their earlier devices. Nothing in them was changed. Unit numbers count the aligned blocks of each file in order.

- `me` where the source says again or once more, now `ture`: `news_from_nowhere/chapter_01` 63, 72, 73; `chapter_02` 43, 46, 54, 92, 140; `chapter_03` 42, 122, 136, 142, 143, 223; `chapter_05` 229; `chapter_06` 120. Five more units leave again unsaid.
- `me` where the source says even, now `me ko`: `gibran/on_children` 11; `news_from_nowhere/chapter_01` 64; `chapter_02` 26, 40, 101; `chapter_05` 30, 146; `chapter_06` 43, 118; `velveteen_rabbit` 40, 170, 258.
- Still, yet, already, and no longer by other means (`si` alone, `nosa`, `mawha thimu`, present `te`, or nothing): `gibran/on_children` 6; `news_from_nowhere/chapter_01` 27, 32; `chapter_02` 17, 62, 145, 155, 207; `chapter_03` 195; `chapter_04` 7, 29, 47; `chapter_05` 232; `chapter_06` 9, 24, 82, 109; `schleicher_fable` 3; `solarpunk_manifesto` 16, 33; `velveteen_rabbit` 88, 161, 259, 315, 337, 378, 422. Some of these already say the right thing (`to te` in *The Velveteen Rabbit* 161 and 337); each needs reading against its source.
- `nosa` or `reshi` where the source says at once, now `pheo mu thimu`: `news_from_nowhere/chapter_02` 57, 226, 231; `chapter_03` 9, 84; `chapter_04` 1, 6; `chapter_05` 27; `velveteen_rabbit` 313.
- A past `lu` sentence where the source says when: the review ledger lists these under `PHL005`.
- Until with a clause that was dropped: `news_from_nowhere/chapter_01` 68 and `velveteen_rabbit` 225. The noun forms elsewhere (`tei thia luwhi`) remain grammatical.

Three of these texts are certified. A changed unit there needs fresh source-blind derivation under D102, and the sweep is the place for it. What brings this back: the maintainer's word that the language-level items of the November 2026 assessment are settled.

### Lines and pages awaiting the evidential, scope, and modal-words sweep

Status: Parked by the maintainer's instruction of 2026-11-24 that the language is settled first and the texts and teaching pages are swept once afterwards.

D157, D158, and D159 changed canon and the particle reference and left the texts and the teaching pages as they were, since none teaches the opposite.

- D157, whose source an evidential names. `texts/a_second_way_for_water.md` line 162 has `so hi nila`, a claim of witness on a future event. Manual chapter 16 says nothing about evidentials in questions; chapter 19, section 3, teaches the evidential before the main verb of a speech sentence and not the one inside the frame; part 6 of the evidentiality pamphlet does not say whose source a question names and translates `re suliwha ti nai` as "Is there a report that a snake is present?".
- D158, Slot 1 scope. `texts/news_from_nowhere/chapter_03.md` line 629 uses `ro ma shane` for a habit of not telling, and `chapter_02.md` line 1241 uses `to pa ma theomi` for had begun to doubt; under the ruling the first is `mawha thimu` or `phina shemu` with the plain verb and the second is `te`. No teaching page has the scope table. The *Three slots* pamphlet counts thirty-eight particles where canon counts forty-one.
- D159, the everyday modal words. The manual (chapter 19, section 4; chapter 15, sections 3 to 5), the *Adverbial clauses* and *Three slots* pamphlets, and the particle finder describe the `lila` frame as belonging to `ralu nai` alone and teach `po` and `na` without `tiale`, `naseme`, `saluhe`, or `hinoma`. The texts say can, may, must, and must not with the particles throughout; a line changes only where the new word is plainly the better one.
- D170, the metaphor splits. The older words remain words, so nothing is invalid, but these lines use one in the sense that moved, by a search of the English beside each Phi line; each needs reading in place. `kethua` as difficult: `news_from_nowhere/chapter_02` 879 and 1015, `chapter_03` 820, `tao_te_ching` 229, 239, 263, 268. `tumoa` as burdensome: `news_from_nowhere/chapter_01` 219, `schleicher_fable` 16. `tisole` as keen: `news_from_nowhere/chapter_06` 88. `kaelo` of speech: `gibran/on_work` 153, `news_from_nowhere/chapter_03` 709 and 719. `losha` of an attitude: `news_from_nowhere/chapter_05` 12, `solarpunk_manifesto` 251. `nulo` of understanding, including the old composition `nulo sano`: `heart_sutra` 162, 184, 209, 219 and its Phi title `nulo sano korua`, `gibran/on_work` 61, `news_from_nowhere/chapter_02` 854, `chapter_05` 212, `chapter_06` 244 and 563, `velveteen_rabbit` 903. `philo` as daytime: `gibran/on_work` 189, manual chapter 14, section 7, line 201, and the *Tense and aspect* pamphlet, part 8, line 35. The manual's teaching of the eight older words has not been compared with their narrowed entries.
- D166, bracketed lines. Both validators now read the words inside structural brackets, and three faults came to light that are left for the sweep. `texts/tao_te_ching.md` line 234 has `[whu so whalo kelu]`, where the complement of `kelu` must stand before the Slot 1 stack (`whu whalo so kelu`); the strict parser reports it in `--docs` mode. `texts/gibran/on_love.md` line 103 opens its second sentence with the adjunct `thue ha sano` before the subject `thia` (sentence-order ledger, PHL004); the text is certified. `texts/tao_te_ching.md` line 170 has a past `lu` condition with no `ro` (PHL005).
- D164, generated articulatory notes. Manual Part II, chapter 4, section 2 says of the dictionary's physical account that "the note may still have rhythm and warmth"; the notes are now uniform. Book chapter 4 says every content root receives a physical account of its articulation, which is still true.
- D162, sound notes. Book chapter 4 (`book/04_the_web.md`, the paragraph quoting the manual on omitting a note, and the sentence on what an entry receives) and manual Part II, chapter 4, section 2 describe sound symbolism as a mnemonic image a speaker may hear. Both remain true of speakers, but the lexicon now records only kinship and designed contrast. The *Complementizers* and *Relative clauses* pamphlets each have a section headed *Sound symbolism* about function words.
- D172, names for places and once-named figures. `texts/babel_text.md` line 77 has `thelao nomei seu whalo silawho se loa` (therefore a name is given to the large village) and gives no name; the text is certified, so the unit needs source-blind re-derivation when it changes. `texts/heart_sutra.md` renders Avalokiteshvara by description (line 23) and Sariputra as `kona miona` (O person; lines 44, 75, and 106, with the continuous reading at lines 234 to 238), and its gap table (line 253) says the names have no accepted Phi-form onyms. *News from Nowhere* renders the Thames and Hammersmith by description or by `ha lokue` (this place) throughout chapters 1 to 6; the sweep must judge whether Guest's recognition of a changed place depends on its name. Shinar in the Babel text is a setting the passage does not turn on, and a description stands. The maintainer chooses each form at the sweep.
- D173, gender as a description. `hune` (female), `somo` (male), and `lahi` (nonbinary) now let a translation carry a gender its source names in a word of its own. A search of the source lines for such words (woman, girl, mother, father, lady, boy, wife, sister, and the like) finds about a hundred: *News from Nowhere* chapter 2 (3 lines), chapter 3 (16), chapter 4 (7, among them line 120, "but especially the women"), chapter 5 (6), and chapter 6 (24); *On Children* (2, among them line 19, "a woman who held a babe"); *On Giving* (1); the Metta Sutta (2, the mother of its simile); and *The Velveteen Rabbit* (42, most of them the Boy, who already has a name). Each needs reading in place, since some are generic and some are names. The note at `texts/news_from_nowhere/chapter_03.md` line 200 says Phi has no gendered person-word for the narrator's sorting of the hall. Book chapter 2 (`book/02_what_a_refusal_is.md`, the paragraph on gendered person classes) and chapter 5 (`book/05_what_it_will_not_say.md`, the paragraph on a person's own account of identity) say that a self-description stays in the source beside the Phi and do not mention the three adjectives; both are the maintainer's prose. Several of these texts are certified.
- D174, spoken source material. No page teaches how the boundary sounds. The manual's chapter on source material (`manual/part6_mastery/ch23_source_material/`) needs a paragraph and three or four model dialogues, among them one that gives a street address and one that states a dose; the practice also needs a name a learner can use. Nothing published teaches the opposite.
- D175, praise and appearance. `tonothe` (splendid), `lisale` (charming), and `tesare` (appearance) are new; the older words remain words, so nothing is invalid. About a dozen source lines say splendid, charming, magnificent, grand, or delightful where the Phi has `ru mioru` or `ru whelao`: *News from Nowhere* chapter 3 (1 line), chapter 4 (3), chapter 5 (1), chapter 6 (1), and *The Velveteen Rabbit* (6, certified). `kire` stands on about seventy lines of *News from Nowhere* chapters 2 to 6, most often in chapter 3, and each needs reading in place: where it means looks, the look on a face, or bearing, the word is now `tesare`; where it means shape, form, or a drawing, it stays. The Heart Sutra's `kire` is form and stays.
- Two teaching recommendations of the November 2026 assessment that no page yet answers: a manual section on where one phrase ends, with the repairs of its section 4.3 (recommendation 11), and a description of default phrasing, a slight break between the major phrases of a clause and none inside a possessive chain, as an aid that never changes meaning (recommendation 12). Canon already says pauses are free; these are teaching pages and wait with the rest.

*News from Nowhere* chapter 1 and several of the other texts are certified, so a changed unit there needs fresh source-blind derivation under D102. What brings this back: the maintainer's word that the language-level items of the November 2026 assessment are settled.


### Pairs one sound apart that the letter count had not seen

Status: Parked. Raised by D146 on 2026-12-07; a first eight taken up under D183 on 2026-12-10.

Until D146 the validator's collision rule compared letters, so a fricative digraph against an unrelated consonant passed as two changes. Counting sounds brought 199 pairs into view that were already in the lexicon, such as `kelu` (become) against `phelu` (hold) and `shelu` (book). They are grandfathered in a dated section of `documents/validation/minimal_pairs_baseline.txt`, which may only shrink.

D148 removed one of them with `thelui`. D183 measured the whole set: 749 one-sound pairs among content words, 122 of them sharing a part of speech and a field of use. It separated the eight where the meanings were also near (heal and care, mindful and careful, jaw and injury, catch and coerce, authentic and warm, careless and stubborn, aware and accurate, sharp and clean). 114 pairs meeting the test remain. Most set a breath against a plain consonant or two unlike plain consonants, and their meanings are far apart.

D191 took up the two groups D183 had left. Six words were renamed by the maintainer's choice (`kelo`, `wheru`, `phelo`, `toru`, `pelori`, `shero`), and two were kept for their recorded kin (`kiro`, `thiru`). 106 pairs that share a part of speech and a field remain; the eight judged closest in meaning were separated under D183, and the largest neighbourhood is now `shelu` (book), a word used too often to move cheaply. Nothing here is waiting for a ruling.

### Lexical relations between content words

Status: Un-parked for one purpose by the maintainer's ruling of 2026-12-09 (D165); the rest stays parked.

`lexical_relations` is now an optional field with one relation, `kin`: an audible kinship that is meant, where one content word is heard whole inside another. Seventy pairs are recorded, each in both entries: 63 on the evidence of an entry that already stated the kinship and seven by the maintainer's word. The validator refuses a new containment that is not recorded, and the older pairs with no stated kinship are grandfathered in `documents/validation/contained_words_baseline.txt`, which may only shrink.

Twelve of the grandfathered pairs looked related in meaning with no entry saying so. On 2026-12-09 the maintainer confirmed seven as meant (D167), and they are recorded: `liro` and `lirowha`, `lori` and `lorika`, `lupho` and `luphore`, `remo` and `remotha`, `ture` and `turelo`, `thiru` and `thirulo`, `sepho` and `sephori`. The other five stay in the baseline as chance: `theko` and `thekopa`, `thesa` and `thesani`, `whema` and `tewhema`, `napa` and `napari`, `whemo` and `whemoa`.

Still parked: other kinds of relation (a contrast, a broader term), kinship that is not a containment (`sileta` and `silero` share an opening and neither contains the other), and related-word navigation in the lexicon explorer. Revisit them when the explorer needs that navigation or the project chooses to keep a fuller lexical graph.

### The certification queue, the novel, and the next original work

Status: Parked. Carried over from the near-term plan of 2026-08-06 when D151 archived it on 2026-12-09.

Eight translations are pending in `project/translation_process_status.json`: Gibran's *On Work*, the *Tao Te Ching* selections, the *Heart Sutra*, and chapters 2 through 6 of *News from Nowhere*. Chapter 1 was certified on 2026-11-24 (D129). The same day the maintainer turned the work from the shelf to the language: "I'm not sure why we are concentrating so much on the books and pamphlets, etc. I specifically wanted to fix the language itself." No chapter after the sixth has been begun.

The archived plan also proposed one more sustained original Phi work, a release checkpoint, and reading modes for the texts shelf (Phi only, Phi with gloss, full apparatus). None was started.

What brings this back: the maintainer's word that the language-level work is settled enough to return to the texts, or a command naming one of these items.

### Tengwar renderer verification

Status: Parked until the maintainer reopens Tengwar glyph tuning.

The renderer covers the full Phi inventory and builds every example in the Tengwar pamphlet. The gap is visual reference evidence for tehta placement. `h` has manual offsets but lacks independent confirmation; `p`, `k`, `w`, and internal `r` still rely on default bounding-box placement without preserved comparisons.

A verification pass will compare representative vowel placements against authoritative Tengwar Telcontar renders. Any justified offsets belong in `tengwar/glyphs.json`, accompanied by enough durable evidence to explain them. Temporary reference images belong under `build/` rather than among the project documents.

## Community direction

### Solarpunk community engagement

Status: Open strategic question.

Phi is not an auxiliary-language project. Solarpunk communities are the first audience Phi intends to approach, and the [Solarpunk Manifesto translation](../texts/solarpunk_manifesto.md) gives that relationship its first complete text. The [established modules](../documents/modules/README.md) cover ecology and governance directly. Work, household life, access, and shared systems carry the discussion into material practice and infrastructure.

The manner of approach is still open: which artifact should introduce Phi, what it asks of readers, how the project welcomes criticism, and what a healthy result would look like. [Book chapter 12](../book/12_a_language_for_the_commons.md) examines why solarpunk comes first, but the relationship extends beyond the book. Engagement begins when the maintainer is ready to offer Phi outside its own repository. A community will decide for itself whether any part of the language is useful.
