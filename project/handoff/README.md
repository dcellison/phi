# Phi continuation handoff

This directory is the transfer package for continuing Phi after 17 July 2026. It was first assembled from the live repository after pull request #418 merged and its account of where the work stands was last made true on 12 December 2026, after pull request #813 and decision D235. It records the current position, the working method, the tools, and the maintainer's standing instructions that are easy to lose when a conversation ends.

This package is a map, not a new authority. When anything here disagrees with a live source, follow the authority order in [`canon.md`](../../canon.md), repair this package, and record a language decision where the disagreement is substantive.

## Read this first

Before changing anything, read these sources in order:

1. [`AGENTS.md`](../../AGENTS.md) for Markdown, Humanizer, publication, and post-merge rules.
2. [`canon.md`](../../canon.md) for the authority order and settled language decisions.
3. [`documents/reference/voice_for_models.md`](../../documents/reference/voice_for_models.md) in full, then the complete Humanizer skill installed for this model, before generating reader-facing Phi project prose. Locate the skill through the active installation's own skill registry rather than a remembered absolute path.
4. [`project/development_protocol.md`](../development_protocol.md) for word creation, source material, names, semantic choices, and validation.
5. [`project/deferred_questions.md`](../deferred_questions.md) for what is deliberately open or parked.
6. [`project/content_vocabulary_coverage.md`](../content_vocabulary_coverage.md) and the generated [`project/content_vocabulary_decisions.md`](../content_vocabulary_decisions.md) for the completed migration record and any later vocabulary work.
7. The four files beside this one for the exact handoff state and operating method.

Do not use `archive/` as current evidence. It preserves history, including approaches that were deliberately retired.

## Where the work stopped

This section was last made true on 14 December 2026, after decision D235. For anything later, read [`project/development_log.md`](../development_log.md) from its newest row.

**The language.** The vocabulary migration is complete: every lexicon entry is target-shaped, all eight optional modules have complete learning paths, and the decision register has no open or accepted-but-unimplemented item. The grammar is closed, and since November 2026 the maintainer has reopened it deliberately several times. The optional openers `ku` (object), `tu` (subject), and `hu` (verb phrase) mark where a phrase begins. `hia` is a second third-person pronoun, and `miso` and `riso` reach beyond the object. `she … sho` quotes speech that is not Phi, and a quotation may stand before a noun it names. A `lu` condition governs exactly the next sentence. Canon also rules whose source an evidential names, the three layers of Slot 1 scope, a valency for every verb, and that no word stands beside itself. Plain `w` is gone, and Phi has one pronunciation. Canon holds each ruling, and the log's rows from D130 on hold the record. Since D197 canon's settled decisions are grouped by topic with one rule to a bullet, and the evidence and history that stood in canon are in a section of the log.

**The two assessments.** `build/phi_language_assessment_2026_11.md` drove that work, and D187 records what became of each of its recommendations. `build/phi_language_assessment_2026_12.md` read the language again afterwards. Both files are untracked. The second one's recommendations are proposals until the maintainer takes each up; D192 to D202 take up its ten leading recommendations: the verified errata, the sentences the parser wrongly refused, the edges of the December rulings, the entries and reference pages that had fallen behind canon, the reordering of canon, the evidential examples that copied another example, the picture sentences left inside the sound notes, the word-choice test on twelve fields, four checks of form in the example validator, and the maintainer's decision on what the primer is for. The maintainer then asked that four items be tracked and worked in order: the rest of the recommendations in its section 9, the rule edges left open by D195, the sentences canon forbids and the parser accepts, and the sweep. [`project/deferred_questions.md`](../deferred_questions.md) opens with them; the first three are done (D203 to D209). On 12 December an independent check of everything D192 to D210 changed found faults in the parser, rulings that had not reached their entries and reference pages, and items lost from earlier rows (D211); D212 repairs the parser's faults, D213 brings canon, the entries, and the reference pages level with the rulings, and D214 records the maintainer's rulings on five of its questions. D216 is the pilot of the sweep: one manual chapter is revised, and one certified text was held for four rulings its source-blind readers raised. D217 records those rulings, and D218 finishes the text under them: 32 of its 38 units are revised, derived again by source-blind contexts in four frozen rounds, and recertified. D219 rules on the ten edges the pilot's readers raised, and D220 on the seventeen older edges the parser test had left, so that none of either stays open. D221 rules that a wish with `su` carries no tense, and D222 that a wish about the past takes the verb `pula` with a tensed frame. D223 confirms ten judgement calls that had stood without a ruling and reverses one: `hi` does not stand on a feeling of one's own. D224 decides the three pieces of work D187 had left: a generated core word list with a study deck, which it builds; the sound-system illustration without a recording, which D225 builds; and eight short Phi-first pieces, one for each module, with the graded reader folded into the primer's bridge. D226 opens the collection that holds them, *Small Stories*, with the first, *A Household's Day*, and D227 adds the second, *The Elm Leg*, for Work, Craft, and Repair, and D229 the third, *Blue Water*, for Ecological Systems and Material Life, and D230 the fourth, *The Tonic and the Balm*, for Medical and Bodily Care, and D231 the fifth, *The Village Well*, for Commons and Collective Governance, and D233 the sixth, *An Evening of Stories*, for Accessibility and Participation, and D234 the seventh, *The Signal Lamp*, for Systems and Shared Infrastructure; one remains. D228 acts on three rulings its readers prompted: the stories say `ku` by canon's habit and not in every clause, and the entries for `tasa` and `tolae` each gain a sentence. The ledger's section *The independent check of 2026-12-12* lists them all, and the language is not ready for the sweep until that section is worked through.

**The pages behind the language.** By the maintainer's instruction of 24 November 2026, a ruling goes into canon, the entries, the references, and the parser, and the texts and teaching pages wait for one sweep. The sweep is parked until he opens it, and [`project/deferred_questions.md`](../deferred_questions.md) lists the waiting lines by file and, since D202, the plan for the primer: question words and names go into its ladder, and a graded bridge from chapter 30 to the first text carries the openers, the clause relators, and `hia`. Until then the primer, most of the manual's grammar chapters, the pamphlets, the book, and the texts describe or use the language as it stood before those rulings. They are not evidence against canon.

**Validation.** Both validators pass with no error on their default sets. A full `--docs` run of the sentence parser keeps known diagnostics: two lines of `documents/evaluation/narrative_test_corpus.md`, retained on purpose, and lines of the texts that wait for the sweep, one in `texts/tao_te_ching.md` and those that the checks of D208, D209, and D212 report, which [`project/deferred_questions.md`](../deferred_questions.md) lists. Do not rewrite the evaluation corpus to silence them. The ledgers in `documents/validation/` and the derivation ledger in `documents/evaluation/` are measurements and block nothing.

**The shelf.** The book, the manual, the primer, the pamphlet shelf, Kia, and the Short Road are complete as published works. The texts shelf holds translations, one labelled refusal, and original Phi compositions, and source-recasting is retired as a method (D084). Translation follows the two-phase source-blind process of D098 and D102. [`translation_process_status.md`](../../documents/evaluation/translation_process_status.md) is the exhaustive register of which works are certified and which are pending, with each frozen digest; the public shelf marks certified works (D114), and the mark does not claim that a text is free of errors. The first six chapters of *News from Nowhere* are source-faithful translations in which each recurring character keeps one Phi onym. Tengwar is Phi's sole alternative writing system; the retired native-glyph studies remain under `archive/writing_systems/`.

The book's title remains The Phi Book for now, with *A Language You Cannot Hurry* and *Announce, Then Deliver* recorded as candidates. The maintained future-work ledger remains [`project/deferred_questions.md`](../deferred_questions.md); do not turn a parked item into active work without a command.

## The maintainer's working contract

The following habits came from direct maintainer corrections. Treat them as standing instructions unless Daniel changes them.

- A question is not permission to edit. Answer questions and act on commands.
- Do not wait for outside proof before coining a useful word. Phi is a personal constructed language, not an RFC process or an auxiliary-language standards body.
- Do not turn Phi into an English relex. Test composition, semantic family, and actual conceptual need, then coin confidently when a root is the better Phi choice.
- Never let a noticed lexical gap vanish into conversation. Give it a decision ID before closing the batch, even when the decision is compositional, deferred, source-bound, or declined.
- Keep base vocabulary ordinary and broadly useful. Specialized words may belong to several modules; the `modules` field is an array for a reason.
- Modules add vocabulary only. Phi's grammar and particle system are complete, and no module may add syntax, parsing rules, or incompatible constructions.
- Lexical words have no more than three syllables, including module vocabulary. Productive names alone may use a legal four-syllable form.
- Every voice in *News from Nowhere* may use the full vocabulary, including optional modules. Module membership limits what a general learner is expected to study; it does not divide the novel's speakers into lexical registers.
- Translation has two isolated phases. Finish source to Phi before deriving English, then give the shared compact reference and bounded anonymous packets to a fresh, non-forked model context that has never seen the source or prior English. A second source-blind context checks the risk-selected queue and deterministic sample. Discard the affected English whenever Phi changes, use a unit-scoped retry, and never compare the source directly with derived English.
- Peace linguistics is a design boundary, not decoration. Do not introduce generic conflict or direct combat vocabulary, weapon-centred framing, domination terms, or combat metaphors into Phi-authored material. Phi must still name danger, harm, coercion, injury, testimony, protection, accountability, redress, and repair.
- Exact clock units, physical units, money language, and industrial measurement are settled refusals. Read [`documents/design/psychological_violence_of_measurement.md`](../../documents/design/psychological_violence_of_measurement.md) before working near time, quantity, distance, weight, or exchange.
- Point out accidental English homonyms whenever they appear in a proposed Phi form or an existing form under review.
- Never use the discarded hyphenated adjective pattern recorded in [`language_and_voice.md`](language_and_voice.md). The maintainer has ruled it out without exception.
- `sound_symbolism` is optional and records only an audible kinship or a designed contrast with another Phi word, named in the note (ruled 2026-12-09, D162). It is not hidden morphology, and it does not picture the meaning in the mouth's movement. `articulatory_notes` is the physical account of how the complete word is spoken.
- Apply the installed Humanizer skill and [`documents/reference/voice_for_models.md`](../../documents/reference/voice_for_models.md) in full only to reader-facing content. That includes the book, manual, primer, pamphlets, literary texts, Kia, the Short Road, public site copy, lexicon prose, commit messages, pull-request titles and bodies, and public GitHub issue prose. Handoffs, plans, roadmaps, development logs, decision records, audit notes, validation reports, temporary reports, and internal boilerplate need direct, accurate prose instead. A public PR remains in scope even when the repository files it describes are internal. For reader-facing work, invoke the skill per artifact, run the full protocol, and report a concrete correction; do not manufacture a Humanizer finding for an internal document.
- Keep every Markdown prose paragraph and list-item paragraph on one physical line.
- Do not spend a substantive vocabulary, corpus, or renderer pass on Canadian, British, or American spelling checks. A later sweep can settle the repository's mixture.
- Book humour should borrow the kind, not the quantity, of Jerome K. Jerome's *Three Men in a Boat*: mild self-exposure, practical absurdity, and an occasional dry turn. It must not become a string of jokes.
- Do not describe Phi merely as a "slow language." Its unhurried quality is freedom from needless haste, and the centre is mindful and compassionate speech in the present utterance.
- Warmth is never rationed downward. On every teaching-corpus and retrofit pass, and on any commission naming an additive goal such as warmth, richness, or aspiration, the additive pass runs first, file by file, before the accuracy pass. A file already judged accurate is not thereby finished; dryness is its own finding, and the latent-image hunt runs on every file whether or not anything was ever stripped from it.
- No file closes at zero additions on the model's own judgment. When a file seems genuinely saturated, the pull request flags it as claimed saturated and Daniel confirms or sends it back; only he closes a file at zero. This rule exists because the model twice judged restraint correct on an additive commission and was wrong both times.
- Every pass's pull request body carries a per-file additions ledger: every file listed, what was added to it, zeros visible. Presenting a low-addition tally as restraint, taste, or virtue is the exact failure these three rules prevent.
- Do not start a local web server for routine handoff or vocabulary work. Daniel connects to the Mac mini over SSH and cannot use a server bound only to that machine. Build the site, but leave it stopped unless a specific remote-access arrangement is requested.
- Use one coherent pull request per completed effort. Pass every PR body with `--body-file`, never as an inline shell argument.
- When Daniel reports that a PR has merged, perform the full local and remote branch cleanup without waiting for a second request.
- The manual is a standalone document. Reader-facing manual text carries no repository paths, no vocabulary field names, and no tooling instructions, because a reader has never seen a stored entry and cannot open `documents/`, `vocabulary/`, `scripts/`, or canon from the website. Point only at what the site publishes: the lexicon, the primer, the short road, the book, the pamphlets, the texts, Part VII, the colophon. Where nothing published covers the point, drop the pointer and let the sentence carry its own claim.
- Do not write an exact repository count into prose. Nothing checks it, so it goes stale silently and stays wrong for months. Use a round lower bound that survives growth, measure before writing even that, and keep an exact figure only where the arithmetic is the content. A number attached to a past event is a record: leave it alone or drop the number rather than renumbering the event.

## Package contents

| File | What it contains |
|---|---|
| [`current_state.md`](current_state.md) | Counts, latest decisions, the active corpus task, book state, and parked work. |
| [`vocabulary_migration.md`](vocabulary_migration.md) | The full batch method, prose contract, decision register, coinage checks, regeneration, validation, and failure recovery. |
| [`repository_workflow.md`](repository_workflow.md) | Repository map, utility commands, generated files, CI, branch and PR procedure, cleanup, site builds, source reconstruction, and citation audits. |
| [`language_and_voice.md`](language_and_voice.md) | Authority, governing purpose, canon constraints most likely to be violated, source and name practice, peace linguistics, writing voice, Humanizer, and book register. |

## Starting a continuation turn

A replacement model can use this opening checklist:

```text
1. Confirm the newest user request and whether it is a question or a command.
2. Read AGENTS.md and canon.md. If the request creates or revises reader-facing prose, also read the full voice guide and load the full Humanizer skill.
3. Run git status --short --branch and verify that main is clean and current.
4. Read current_state.md and project/deferred_questions.md before assuming that an older sequence is still active.
5. If revising a translation, read the translate skill and use separate source-to-Phi and Phi-to-English working views. For other corpus work, inspect the passage's declared relationship, dependencies, module vocabulary, and validated examples.
6. Create a feature branch only after the scope is understood.
7. Carry the work through drafting, any applicable Humanizer and voice audit, validation, commit, push, PR, and CI unless the user explicitly asks to pause.
```

The handoff is successful when the next model can begin from the live state without re-deriving Phi's boundaries, and without treating this snapshot as permission to ignore the repository that produced it.
