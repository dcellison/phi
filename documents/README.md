# Phi documents

This directory holds current documentation about Phi itself. Operational records and release manifests live in [`project/`](../project/), while historical material lives in [`archive/`](../archive/). [`canon.md`](../canon.md) defines the authority order; an assessment or profile does not override the grammar, lexicon, or settled canon.

## Grammar

The [grammar index](grammar/) leads to the authoritative machinery references and the separate guide to conversational repair.

## Reference

| Resource | Purpose |
|---|---|
| [Language guide](reference/language_guide.md) | Compact overview of Phi's grammar and use. |
| [Phonology rules](reference/phonology_rules.md) and [phonetics](reference/phonetics.md) | Word-form rules, pronunciation, stress, and boundary behaviour. |
| [Compound registry](reference/compounds.md) | Established compositions and their documented interpretations. |
| [Taught patterns](reference/taught_patterns.md) | Indexed inventory of constructions taught across the learning materials. |
| [Finding the particle](reference/particle_finder.md) | The thirty-nine particles indexed by what a speaker wants to say rather than by slot. |
| [Saying which you mean](reference/saying_which_you_mean.md) | Sentences that divide two ways by the reach of a negation, a reason, an "or", or a comparison, and the form that says each reading. |
| [Finding the small word](reference/small_words.md) | The registry for again, still, already, even, except, when, until, and their kin, indexed by what a speaker wants to say. |
| [The voice, for models](reference/voice_for_models.md) | Writing reference for Phi's register, mechanics, Humanizer pass, and final audit. |
| [What certified means](reference/translation_certification.md) | Public explanation of the mark on completed translations, what the process checks, and why a certified text may still contain errors. |
| [How a Phi translation is made](reference/translation_process.md) | Reader's account of the isolated source-to-Phi and Phi-to-English process, its restart rule, and its evidence. |
| [Tengwar mode](../tengwar/mode.md) | Current mapping, hiatus rule, punctuation, and implementation reference for Phi's second writing mode. |

## Design rationale

| Resource | Purpose |
|---|---|
| [Modifier-first philosophy](design/modifier_first_philosophy.md) | Full argument for Phi's organising principle and its typological limits. |
| [Psychological violence of measurement](design/psychological_violence_of_measurement.md) | Argument behind the numeral design and the limits of its evidence. |
| [Word shape and external boundaries](design/word_shape_and_external_boundaries.md) | Current rationale for the lexical syllable ceiling and Phi's treatment of outside material. |
| [The word proposal form](design/word_proposal_form.md) | Specification for a public coinage proposal channel, and the division between what a machine can check and what the maintainer must. |

## Evaluation

| Resource | Purpose |
|---|---|
| [Language assessment](evaluation/language_assessment.md) | Current assessment of learnability, expressive coverage, comparisons, and remaining risks. |
| [Active text corpus review](evaluation/active_text_corpus_review.md) | Review method, completed decisions, narrow dependency repairs, and status for each work on the literary shelf. |
| [Isolated translation certification](evaluation/translation_process_status.md) | Complete machine-checked queue showing which translations have passed the isolated process. |
| [Source-blind derivation ledger](evaluation/derivation_ledger.md) | Every finding a source-blind reader has exposed, sorted by cause, with a rate for each run. Generated from `project/derivation_findings.json`. |
| [Active teaching corpus review](evaluation/active_teaching_corpus_review.md) | Contextual review method and file-by-file status for the manual, primer, pamphlets, and current project documents. |
| [Lexicon expansion survey](evaluation/lexicon_expansion_survey.md) | Current vocabulary coverage review and corpus-led admission priorities. |
| [Content vocabulary scenario tests](evaluation/content_vocabulary_scenario_tests.md) | Practical tests for unresolved content distinctions before a decision to compose, coin, or defer them. |
| [Peace linguistics vocabulary audit](evaluation/peace_linguistics_vocabulary_audit.md) | Full-lexicon review of violent vocabulary, harm-reporting language, combat metaphors, institutional power terms, and follow-up boundaries. |
| [Work, Craft, and Repair vocabulary audit](evaluation/work_craft_repair_vocabulary_audit.md) | Before-state review of concrete craft coverage, work relations, semantic pressure, and source-material handling. |
| [Philosophical capability matrix](evaluation/philosophical_capability_matrix.md) | Operation-level classification of demonstrated abilities, compositions, source-material bridges, and gaps. |
| [Philosophical test corpus](evaluation/philosophical_test_corpus.md) | Validated regression dialogues and gap logs for the established profile domains. |
| [Narrative test corpus](evaluation/narrative_test_corpus.md) | Validated physical-action passages written to strain, with gap logs separating what the grammar already covers from what wants roots. |
| [Philosophical transformation prompts](evaluation/philosophical_reasoning_transformation_prompts.md) and [key](evaluation/philosophical_reasoning_transformation_key.md) | Phi-only premise and conclusion transformations with separate comparison material. |
| [Solo evaluation tasks](evaluation/solo_evaluation_tasks.md) | Reproducible choice, paraphrase, transformation, and repair tasks. |

## Practice profiles

[Phi profiles](modules/) organise shared resources, transparent compounds, and optional domain vocabulary without adding grammar or parser modes. The [profile catalogue](modules/README.md) records active profiles and vocabulary status, while [Potential Profile Explorations](modules/potential_profile_explorations.md) preserves future ideas. Speaker-facing established modules live in the manual's [Domain Modules](../manual/part7_reference/modules/) section.

## Validation evidence

| Resource | Purpose |
|---|---|
| [Minimal-pair baseline](validation/minimal_pairs_baseline.txt) | Grandfathered content-word pairs one sound or one letter apart, used by the validator's collision ratchet. |
| [Phonetic-neighbour baseline](validation/phonetic_neighbors_baseline.txt) | Reproducible ranked output from the phonetic-neighbour audit. |
| [Four-syllable migration ledger](validation/four_syllable_migration.tsv) | Verified record of the completed lexical replacements. |
| [Retired forms](validation/retired_forms.txt) | Shorter forms barred from lexical reassignment without restricting productive names. |
| [Sentence validator](validation/sentence_validator.md) | Executable full-utterance grammar, diagnostic contract, commands, and known limits. |
| [Phrase-reading ledger](validation/phrase_readings_baseline.txt) | For each file: sentences that divide into phrases in more than one way, clauses with an open role, and contested uses of `shia`. |
| [Sentence-order ledger](validation/sentence_order_baseline.txt) | Every sentence that parses but may hold a manner word outside the Slot 1 block or an object before a prepositional phrase; CI compares it. |

The [project index](../project/) holds the records that govern work around these materials.
