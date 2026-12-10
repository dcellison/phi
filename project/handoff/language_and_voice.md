# Language, values, and voice

This file collects the constraints a replacement model is most likely to violate while doing otherwise competent work. It does not replace [`canon.md`](../../canon.md) or the full [`voice guide`](../../documents/reference/voice_for_models.md).

## Governing description

Preserve this description. Daniel singled it out as an accurate statement of the language:

> Phi is a philosophical constructed language for practising mindful and compassionate speech. It asks speakers to attend to the present utterance: what they know, what they intend, and how their words may enter a relationship. Its unhurried quality is freedom from needless haste, not a prescribed speaking speed.

Phi draws openly on Buddhist mindfulness and Right Speech. Peace linguistics extends that attention to relationship, power, agency, repair, and nonviolence. None of this claims that grammar makes a speaker kind, peaceful, mindful, rational, or sustainable. Phi offers places where a speaker can practise; the speaker still chooses what to do there.

Do not dilute this into "a slow language" to avoid mentioning Buddhist roots. Fluent Phi may be quick. Learning may be slow. An emergency may require speed. The relevant question is whether needless haste displaced attention, not how many seconds the sentence took.

## Authority order

When sources disagree:

1. `vocabulary/` owns lexical form, gloss, IPA, syllables, class, and meaning.
2. Canonical grammar references own particles, complementizers, numerals, and other closed grammar inventories.
3. `manual/` teaches the language and must agree with the first two levels.
4. `texts/` and then `pamphlets/` must agree with the higher levels.
5. The language guide and design rationale explain why.
6. `archive/` records history and has no current authority.

`canon.md` records settled cross-cutting decisions and tells lower documents what to repair. The project protocol governs how changes are made. The maintainer's commands govern what work is active; `project/handoff/current_state.md` records the position and `project/deferred_questions.md` what is parked. A generated reference never outranks the JSON that generated it.

## One grammar and one organizing principle

Every element that modifies, specifies, or relates another element comes before what it affects. This gives Phi strict SOV order, modifier-before-noun order, possessor before possession, prepositions before their objects, particles before their heads, and dependent material before the clause it frames.

The grammar and particle system are complete. Do not add a particle, module-specific syntax, parser mode, adverb class, or irregular construction to solve a vocabulary problem. A genuine grammatical failure would be a separate language-design decision, not an incidental part of a module or prose batch.

Main-clause past and future meaning requires the appropriate tense particle. An unmarked verb is present. Embedded clauses carry their own tense. Slot 1 order is tense, aspect, voice, evidentiality, modality, negation, with at most one item per rank except the ruled `se ka` voice pair.

A Slot 1 evidential claims the present speaker's source for its own clause's event, and on a speech or hearing verb this bites. `ti haolu` says the speaker knows only through some further report that the saying happened, the third level of the evidentiality pamphlet's own drill, and `ti hea` claims the speaker's own hearing arrived by report, which is incoherent. When the speaker directly received the saying, the frame stands plain and does the sourcing itself; frameless retelling of another's account puts `ti` on the content verb; `hi` on one's own perception stays correct. English hear and tell carry receipt of report inside the verb, so a faithful English line often shows no particle where a drafting hand wants one: a Phi evidential marking what the English never rendered is the standard sign of this mistake.

Inside Phi, the period is the only visible punctuation and every letter is lowercase. Questions, quotations, address, clause boundaries, and names are spoken through words rather than silent marks. Pauses cannot change the grammar.

## One word, one lexical class

Phi rejected noun-to-verb and adjective-to-verb conversion. The validator enforces one scalar `pos` per entry.

- Every verb licenses an event noun with no change of form. `thalo` is walk as an act and a walk as its event.
- Every adjective licenses a quality noun with no change of form. `mioru` is beautiful and beauty through grammar.
- A noun before another noun describes it through ordinary modifier-first syntax without becoming an adjective entry.
- A quality enters a state with `kelu`; causation uses voice on an appropriate verb.
- Manner is a descriptor immediately before the verb inside the Slot 1 block. Phi has no adverb class.
- A temporary role can use a relative clause ending in `miona` rather than a permanent person noun.

Do not add an extra `pos`, describe a noun as a verb, or present a rule-derived noun as a second dictionary class.

## Word shape

Lexical words have at most three syllables without exception, including module words. Open syllables, full vowel hiatus, no VVV sequence, consonant or approved digraph onset, final vowel, and no duplicated syllable are enforced.

Content words use two or three syllables. Two-syllable space is crowded and belongs mainly to frequent daily concepts. Three syllables are normal and provide ample room. Four syllables do not signal semantic breadth and cannot enter vocabulary.

The lexicon IPA is Phi's one pronunciation: penultimate stress, separate adjacent vowels, dental `t` and `n`, unaspirated stops, the four fricative digraphs `/ɸ θ ʃ ʍ/`, and a tap or trill for `r`. No variant is accepted, and `ph` is never [f]. The July 2026 list of accepted conversational and accented variants was withdrawn on 9 December 2026 (D147) as never the maintainer's ruling; do not restore it or describe any substitution as accepted. Pace is free and is not a moral register. Plain `w` is not a sound of Phi (D154, 9 December 2026): the consonants are `h k l m n p r s t` and the digraphs `ph th sh wh`, and the letter `w` is written only inside `wh`. Never write a Phi word with a bare `w`; the small words that had one are `ri` (two), `re` (Q), `me` (ALSO), `mi` (EXC), `seu` (DAT), `tiu` (TOWARD), and `heu` (FAR).

## Productive names

`ne` announces the next Phi token as a proper designation. It may name a person, animal, place, community, institution, work, event, or artifact. The particle marks designation rather than personhood.

A productive Phi-form onym:

- is one lowercase token;
- has two, three, or four legal Phi syllables;
- keeps open syllables and the VVV limit;
- does not duplicate a syllable that has an onset;
- has no lexicon entry, gloss, part of speech, pillar claim, or module membership;
- may match a current lexicon entry only when that entry is a content word;
- may use an otherwise legal retired form without restoring its old meaning;
- may always use an otherwise legal four-syllable form without consulting migration history;
- belongs to the bearer or relevant naming community, which decides whether an adapted form represents the name.

Formal, neutral, portable, and machine-validated Phi retains `ne` at every mention. Household or conversational speech may omit it after the referent is established and while reference remains clear. Keeping `ne` is always correct.

A preferred name that is multiword, source-script dependent, five or more syllables, or otherwise non-Phi has no Phi form unless its bearer accepts a Phi-form onym. Without one it is quoted with `she … sho` before a noun: `she Zhang Wei sho miona` (the person called "Zhang Wei"). Do not force adaptation for tool convenience.

## Source material

The guest and exact frames were removed and stay removed. `she … sho` (D179) is a different thing: it quotes spoken words of another language unadapted, before a verb of speaking or the noun they name, and nothing inside it becomes Phi. Do not extend it to adapted forms or to notation.

Source-script text, exact values and records, identifiers, formulas, tables, legal and medical text, citations, and passages too long to quote remain beside or around Phi in the surrounding page, interface, or conversation. Phi may point to, describe, translate, analyse, or discuss them, and their tokens occupy no Phi syntactic position. A `she … sho` quotation may hold a personal name, a clock time, a unit, or a price as someone's words (D180); the refusals concern what Phi has words for. Translations keep their own rule: people and turning-point names take onyms, and the exact source name stays in the adjacent source line.

This boundary preserves source identity and parity between Romanization and Tengwar. It says nothing about approval, condemnation, stigma, or Phi's capacity to understand the material.

Live spoken source material and code-switching remain an open design question. The difficulty is that conversation has no obvious page margin. Until canon changes, retain the current boundary; a new frame requires an explicit language-design decision. Any solution must use the complete existing grammar and discourse practice rather than create a second parser.

`sha ... sho` instead quotes grammatical Phi as Phi and therefore remains inside the language.

## Modules

Phi has one canonical lexicon and eight optional learning paths. A word with no `modules` field is base vocabulary. A word may list several modules. Every module word follows ordinary phonology, syntax, derivation rules, and schema.

A speaker who does not know a module term may ask for a base paraphrase, transparent expression, explanation, or separately presented source form. This right appears in the module teaching and should not disappear during revision.

Module placement does not make a word less real. It limits what a general learner is expected to memorize. Core concepts needed for ordinary life, identity, consent, safety, testimony, and communication remain available outside optional study.

## Peace linguistics

Phi's peace-linguistic boundary was sharpened after a vocabulary audit found combat metaphors and a recently introduced broad impact verb. Read [`documents/evaluation/peace_linguistics_vocabulary_audit.md`](../../documents/evaluation/peace_linguistics_vocabulary_audit.md) before touching this area.

Do not coin generic conflict or direct roots centred on violence, fighting, attack, defence, hunting, killing, weapons, enemies, or war. Do not normalize domination through rule, lordship, mastery, thrones, captivity, or master-and-servant metaphor. Do not use combat vocabulary as a casual metaphor for argument, debugging, design, medicine, or governance.

This refusal does not require silence. Phi keeps direct language for danger, harm, injury, coercion, protection, warning, testimony, responsibility, accountability, redress, repair, and refusal. Faithful source material may preserve violent wording outside Phi. A translation can describe the mechanism explicitly. A source refusal may answer its direction only after the source has been heard.

Phi has no general verb for "hit." `kema palo` reports forceful contact. Movement, damage, and bodily injury receive their own claims through `pesa`, `harue`, and `kawhoru`. The retired `patore` cannot return to vocabulary, though a bearer may choose it as a valid onym.

## Measurement, time, exchange, and number

Read [`documents/design/psychological_violence_of_measurement.md`](../../documents/design/psychological_violence_of_measurement.md) before proposing a unit or translating an exact record.

Phi tells the day through eight natural stations of the sun. Hour, minute, second, and clock time are refused as unmarked core vocabulary. A required appointment time or safety record remains exact beside the Phi account.

Core Phi has no metre, mile, kilogram, litre, or other unit words, and none will be coined. Neutral nouns for size, length, distance, height, width, depth, and weight identify what is gauged. Comparison, embodied standards, travel time, and natural cycles describe ordinary scale. Exact scientific units and records stay in their source notation.

Money, coin, price, pay, buy, sell, debt, wage, wealth, and poor are refused. Giving, receiving, sharing, and mutual exchange remain explicit acts. Exact economic records stay outside the Phi passage. `rolia` is inherent worth; `sone` is the act of valuing. Do not turn a person into a scarcity category.

Phi's internal numerals are finite ternary. Exact integers run from 0 through 242. Larger exact values, negatives, fractions, units, formulas, and technical notation remain source material. A number within the range may be rendered in Phi when that rendering is adequate, while the source form remains preserved when its notation or identity matters.

The documentation must not claim that people directly perceive three, nine, or twenty-seven as unanalysed wholes. Ternary is learnable, but rare, and its cost should be stated honestly.

## Other settled refusals and compositions

- The seven coined color adjectives are the whole palette. Gray, orange, pink, violet, and other negotiated hues compose from a referent plus `whelisha`.
- Anger, hatred, contempt, envy, loneliness, and wonder keep their settled compositions where the parts matter. This does not forbid direct affect roots when they add a useful distinction.
- `thorea` is the only ceremony word. Specific rites are described rather than standardized as vocabulary.
- Death is `lumeo` and receives no softened substitute. Gentleness comes through grammar, grief, and care rather than euphemism.
- Art-form and genre roots are generally refused under "a work is its making." `melira` covers song and poem; `kire` covers shaping and drawing as an event noun; `shela` is art as the category. Further instruments may still be coined through the full protocol when actual musical life needs them.
- Gendered person classes, as nouns or pronouns, and marriage as a universal institution are currently refused. A person's stated gender is said with one of three adjectives, `hune` (female), `somo` (male), or `lahi` (nonbinary), which no sentence requires (D173). A more exact self-description and legal or cultural status may remain in source material. Consent, partnership, kinship, and bodily care remain speakable.
- Generic "bad" is refused. State whether something is harmful, broken, unwell, mistaken, cruel, unsuitable, or otherwise defective in the way that matters.
- East and west are the solar compounds `sileta thorui` and `sileta lumae`. North and south remain direct roots.

## Translation, refusal, and original work

A translation preserves the source's propositions, relations, images, and difficult material as closely as Phi permits. A missing one-word equivalent calls for composition or explicit description, not a quieter rewrite. The source citation remains adjacent and exact.

A refusal answers a source without claiming to reproduce it. It must identify itself before the Phi passage, keep the source available, and make its departures visible rather than disguising them as equivalence.

The literary shelf gives each work a declared relationship to its source. Translation carries the source's propositions, relations, images, and difficult material as faithfully as Phi permits. Original Phi writing is the proper home for arguments that belong to Phi itself. The Ring Verse remains a separately labelled refusal. *News from Nowhere* is a separately maintained 32-chapter translation project; chapters 1 through 6 have each received a translation pass, a separate fidelity sweep, and a completed cross-chapter consistency review, and chapter 7 is the next translation.

In *News from Nowhere*, the narrator and the future people share the full vocabulary, including optional modules. Any new root keeps the three-syllable lexical ceiling; only a productive name may reach four syllables. A person who recurs carries one Phi onym at every mention under canon's translation-naming rule, and a continuing speech opens one `sha ... sho` frame rather than one per sentence. Derived English is natural English translated from Phi alone. It preserves Phi's grammatical and discourse commitments without borrowing wording, gender, emphasis, or literary order from Morris. Do not render a source idiom through its metaphor's syntax: conversational entry is `koema`-shaped entry, not `hamure` breakage, and every drafted verb's argument structure is checked against its entry's own usage note, because the parser accepts a grammatical sentence that carries the wrong claim. Architectural arches use Work `toreku`; `loriphi` remains the optical rainbow and enters architecture only as an explicit comparison.

## The five pillars

The five named commitments are Solarpunk, secular Buddhist philosophy, Art Nouveau aesthetics, peace linguistics, and pre-industrial wisdom. They guide choices but do not require a `pillars` field on every word or an equal paragraph in every text.

A pillar rationale must be direct and specific. It should fail when pasted into another entry. Do not decorate neutral reference prose with general claims about mindfulness, harmony, sustainability, community, or beauty.

## Phi project voice

Run the voice protocol only for prose that Phi speakers or general readers are expected to read as project content. This includes the book, manual, primer, pamphlets, literary texts, Kia, the Short Road, public site copy, lexicon prose, commit messages, pull-request titles and bodies, and public GitHub issue prose. Handoffs, plans, roadmaps, development logs, decision records, audit notes, validation reports, temporary reports, and internal boilerplate use direct, accurate prose without Humanizer or the voice guide. A pull request remains public and therefore in scope even when it describes internal files.

For each reader-facing artifact, run all seven steps in full. Both documents apply whole, including the parts that look irrelevant to the artifact in hand, and they apply per artifact rather than once per working session.

1. Read `documents/reference/voice_for_models.md` in full.
2. Load Humanizer and read its `SKILL.md` in full.
3. Draft the complete, accurate text under canon, schema, source, and artifact requirements.
4. Apply Humanizer to the complete draft as a separate revision. Invoke the skill for this artifact even when it was already loaded for another.
5. Audit the result against every applicable voice count and the batch-stamping rules.
6. Validate Phi, structure, sources, and generated files after prose revision.
7. Report one concrete pattern found and corrected.

Two recorded failures shape step 4. A compressed loop once let one phrase stamp itself across a whole batch, and the model later audited an essay by judgment alone because the skill had been loaded hours earlier for different work. The skill's own audit question, asked of reader-facing text, catches what the writer's in-flight judgment cannot see in it. Do not spend that process on disposable operational prose.

The voice has three registers:

| Register | Practice |
|---|---|
| Teaching prose | Open on a scene, example, problem, or contrast. Let philosophy arrive after the concrete thing earns it. End on a turn, not a recap. |
| Reference prose | Stay close to the definition. Keep one useful distinction in each slot, exact language, and varied sentence shape. Human personality comes through specificity rather than chatter. |
| Boilerplate | Preserve approved shared furniture exactly across a series. Humanize it when first written, then stop varying policy sentences merely to sound original. |

Existing validated Phi blocks, gloss lines, source quotations, and protected formatting conventions are untouchable during a style pass. Humanizer may revise new English around them but cannot move lexical facts, grammar, or source wording.

## Voice prohibitions

New Phi-authored prose has no em or en dashes, curly quotes, generic uplift, brochure language, contract-style denial tails, fake depth added by comma-plus-participle, repeated rule-of-three cadence, or ornate substitutes for a plain `is`.

The banned inflation list in the voice guide is literal. Phi prose never attaches the ordinary English verb meaning "to carry" as a hyphenated adjective suffix. Daniel rejected that entire construction and does not want variants reintroduced. Avoid the stock hyphenated adjective made from `future` and `facing` as well.

Reference entries must not be stamped from a template. Compare openers, closers, repeated trigrams, and pet verbs across the entire batch. A flourish is spent after one use. Approved boilerplate is the only honest exception.

State one boundary once. The earlier generated module prose accumulated long lists of what each word did not authorize or guarantee. Those lists were factually careful and humanly unreadable. The correct move is usually one positive definition and one nearby contrast.

The no-guarantee hedge has a ruled budget: at most one full-strength statement per chapter in teaching prose, placed where its temptation is strongest, and the cap is a ceiling rather than a quota. A kept boundary must teach its own chapter's subject; the general charter is stated once, in Part I, and a chapter whose subject does not raise the temptation carries none.

Imagery is welcome under one rule: hang it on design-intent verbs (built to, asks, offers, invites), never on effect verbs that credit grammar with changing the speaker. When an older draft holds a good image on a false verb, restore the image and retire the verb. The voice guide's gallery shows the move on the real Part I restoration.

## Book voice

The book is narrative nonfiction for an intelligent general reader. It is not the manual, a sales page, or a project diary. It may discuss project history because the treatment grants the book that register; teaching prose elsewhere still describes Phi as it is now.

Warmth matters. Daniel found the early chapters too cool and asked for a light touch drawn from Jerome K. Jerome's *Three Men in a Boat*. Use the type of humour sparingly:

- allow the narrator to be mildly implicated rather than floating above the scene;
- notice the practical absurdity in laboratory apparatus, institutional habits, or human confidence;
- let one dry sentence release tension after accurate exposition;
- prefer a concrete inconvenience to a crafted punchline;
- never turn a person, community, disability, sacred practice, source tradition, or act of harm into the joke.

Read adjacent chapters before drafting so the warmth and furniture continue. Do not paste the same humorous turn into each chapter. Scientific claims stay exact, qualifications stay near the claim, and humour cannot make a weak citation look stronger.

Two register rulings from 22 July 2026 bind the book beyond the humour note. Hedging is low: the honest number, stated once where the claim is made, is the hedge, and the prose then moves on with confidence rather than stacking qualifications. A boundary or refusal appears at most once in the whole book, as a sentence in the chapter where the reader actually brings the temptation, so search the other chapters before spending one, and never restate a hedge as a paragraph closer or a chapter-ending caution. Warmth is high: the book is openly aspirational and inspirational, with imagery hung on design-intent verbs such as built to, offers, asks, and invites, and aspiration reserved for what the practice opens rather than promises of what it causes. Daniel's own words set both: "Lower the importance of hedging. It is getting in the way of a good book," and "keep it very warm, aspirational, and inspirational."

The whole-book revision read enforced the once-per-book rule across the published chapters, so the boundaries now have settled homes: the mind-effect boundary lives in chapter 4's opening statement and its rehearsal-not-rewiring landing, with chapters 11 and 14 carrying the evidence as their own subject, and the "says small" promise lives in the cold open alone. Before adding a hedge to any chapter, find the boundary's existing home first; a second spend within reach of the first is what that read removed.

## Spelling priority

Spelling normalization is explicitly out of the current work sequence. The repository contains Canadian, British, and American forms, and Daniel has ruled that another model can examine them later. Do not spend a substantive vocabulary, corpus, or renderer pass chasing that mixture.

For new prose, follow the current voice guide and the local file without turning spelling into a second commission. A small revision preserves neighbouring prose as found. A repository-wide spelling decision begins only when Daniel schedules that sweep.

## Interaction with Daniel

Daniel often asks exploratory questions and explicitly distinguishes them from commands. Answer the question without editing when he says "just discuss," "take no action," or asks what you think. Once he gives a command such as "proceed," carry it through implementation, validation, commit, push, PR, and CI unless he sets a stopping point.

He prefers direct technical explanation and will challenge decisions that hide behind process. Do not invent an audience, approval gate, or evidence burden for his personal language. At the same time, one maintainer cannot generate learner, listener, cultural, or community evidence by writing more confidently, so do not claim any.

When a correction reveals a systemic failure, repair the process as well as the immediate item. The decision register exists because possible coinages were once lost. The peace-linguistics audit exists because combat metaphors slipped into entries. The voice guide's batch count exists because individually plausible prose repeated itself across files. Use those instruments; they were paid for already.
