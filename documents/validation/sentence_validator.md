# The Phi sentence validator

`shia ho mua whomu nai.` contains familiar words, follows Phi phonotactics, and ends in a verb. It is still ungrammatical: the complement `mua whomu` has slipped behind Slot 1. The sentence parser reports `PHS102` at its first word. The repaired `shia mua whomu ho nai.` puts the complement back before `ho nai`.

## Two validators

Phi keeps lexical integrity and sentence structure in separate programs.

| Program | Owns |
|---|---|
| `scripts/validate_examples.py` | JSON Schema, word forms, IPA, glosses, citations, names, documentation vocabulary, generated references, and repository integrity |
| `scripts/validate_sentences.py` | Complete utterance structure, grammatical frames, predicate shape, modifier-first order, and the three particle slots |

Neither program calls the other. A word-level check cannot quietly become a sentence parser, and a syntax change cannot disturb coining or citation work.

## What a parse contains

The parser tokenizes the whole utterance before judging any local sequence. Its root node spans the entire input, with nested nodes for the structures found inside it.

| Layer | Nodes |
|---|---|
| Utterance | sequences, conditions, clauses, coordination |
| Embedded structure | complement frames, relatives, adverbial frames |
| Standalone forms | vocatives, interjections, licensed fragments |

A result is valid only when the tree accounts for the entire input.

The tree matters when a short form is ambiguous. A verb can be an event noun, and an adjective can be a quality noun, without receiving a second lexicon class. The parser tries the grammatical readings available on the surface and accepts the sentence if at least one complete canonical parse exists.

## Commands

```bash
python3 scripts/validate_sentences.py
python3 scripts/test_sentence_validator.py
python3 scripts/validate_sentences.py --sentence "thepalu thiku to nai." --show-tree
python3 scripts/validate_sentences.py --sentence "henoi." --fragment
python3 scripts/validate_sentences.py --paths primer/26_making_it_happen.md
python3 scripts/validate_sentences.py --docs
```

The default command parses every structured sentence under `vocabulary/` and every recognized complete example in canon, the grammar references, the manual, pamphlets, primer, book, Kia, and the Short Road. `--paths` checks selected active Markdown beside the lexicon, `--lexicon-only` narrows the run to structured dictionary examples, and `--docs` scans every recognized complete example in the active repository. A literal `--sentence` is treated as a complete assertion unless `--fragment` licenses a standalone response or noun phrase. The scanner never enters `archive/`.

## Enforced structure

| Area | Parser gate |
|---|---|
| Surface | Lowercase Phi words, single spaces, periods only, and a final period |
| Lexicon and names | Every token is current vocabulary or a legal name atom in the position licensed by `ne` or an honorific |
| Sentence frame | Slot 0 opens the sentence; only `pi re` and `pi no` combine; a discourse marker follows the frame and precedes the clause; a coordinator stands between equal constituents |
| Questions | `re` asks about the whole proposition and stays out of a content question; each content-question clause has one gap-word; `misa` follows an explicit subject and precedes the remaining clause material |
| Predicate | A complete assertion ends in a lexical verb; interjections, vocatives, and recognized nominal fragments have their own trees. A quotation directly before the noun it names (`sha lumeo sho phelui`) is a nominal fragment |
| Slot 1 | Tense, aspect, voice, evidentiality, modality, and negation keep their fixed order and one-per-rank limit, with `se ka` as the single paired voice |
| Object particle | `na` stands once in a clause, at the outer edge of the object phrase, or of the complement of `nai` or `kelu`, and before the Slot 1 stack; an adjunct after it, or a preposition before it, is an error (`PHS118`); it has no place in a passive clause (`PHS119`) |
| Slot 2 | Wider scope comes first, a noun phrase uses one quantity strategy, `lo` cannot double, `mo ko` keeps its fixed order, `lo ha` or `lo ra` is licensed only as a bare plural pronoun, and a deictic standing alone is a whole phrase, so `na`, `me`, `li`, or a second deictic after it opens the next one (`ha na lopia nila`, `ha ra nila`); `me` and `li` on a verb stand before the Slot 1 stack, never between it and the verb (`PHS106`) |
| Complements | `tha ... tho`, `phe ... pho`, and `sha ... sho` balance and nest; every embedded question takes `phe ... pho`; `re` stays out of that frame; quotations close on one of the four canonical speech or hearing verbs |
| Dependent material | Relative, adverbial, purpose, and conditional material precedes what it modifies; a `lu` condition is a complete sentence before its consequence; `pheo` and `phoe` stand over a clause or a time phrase and over no other noun or bare `ha` or `ra` (`PHS062`); the preposition `tei` may open a clause before the main clause, and after a subject it takes a noun phrase only |
| Being and becoming | The predicative complement precedes the Slot 1 stack and `nai` or `kelu`; manner remains immediately before the final verb |
| Relations and number | Prepositions receive an object before the predicate stack, exact numerals descend through each scale once, and classifiers appear only where the numeral system licenses them |

Diagnostic codes begin with `PHS`. They are stable enough for regression tests and direct a reader to the first word at which the rejected structure becomes determinate.

`PHS062` reads a time phrase narrowly: a time noun at the head, with nothing before it except counts, quantifiers, adjectives, Slot 2 particles, or a relative clause. Inside a clause the check stops at the first time noun it reaches, so `phoe kelua nurome` (before the morning meal) passes as `phoe kelua`; that shape still needs a reader.

`PHS085` catches the clearest missing question frame: a top-level gap-word is followed by a visibly finite inner predicate and then a matrix predicate. The diagnostic points back to `phe ... pho` without pretending that every unmarked verb has a known valency.

`PHS122` and `PHS123` hold the subject particle in its place. `si` opens the subject, and the subject is the first phrase of its clause, so `PHS122` reports a `si` with anything of its clause before it, a second `si`, or a `si` with no subject phrase after it. `PHS123` reports `si` in a command, whose subject is unsaid.

`PHS125` reports `to` or `so` in a command with `no` or a wish with `su`, neither of which carries tense; a clause inside either keeps its own. `PHS126` reports `ko` directly before `mo`, which would differ from the superlative `mo ko` by order alone.

`PHS132` to `PHS137` refuse shapes that canon bars and that no structural check caught. `PHS132` reports a tense inside a `lila` clause. `PHS133` reports `miso` or `riso` as the first phrase of a clause, where it would be the subject, and `lo riso` for `riso lea lo`; a relative clause and a command are exempt, since the gap or the one addressed is the subject there. `PHS134` reports `li` before a numeral, a quantifier, or `ria`. `PHS135` reports a classifier with no numeral or `ria` before it. `PHS136` reports `misa` ahead of a bare phrase with an intransitive verb, where the phrase can only be the subject. `PHS137` is raised inside a relative clause that marks its own subject with `si` and leaves its head no role; the sentence is then reported as `PHS090`. `ko` before a numeral or `lo` is reported as `PHS111`. The advisory `PHL006` also lists a pronoun that stands as a second bare phrase before an intransitive verb.

`PHS117` also reports any run of numeral words that is not one well-formed numeral, which catches `mu` beside a scale, two digits together, and two quantities with no `nela` between them. `PHS138` reports `hi` beside `so`, since a future event has no witness. `PHS139` reports `riso` where the whole subject is a lone `mia`, `thia`, `shia`, or `hia`. `PHS140` reports a person, said as a pronoun or a name, predicated with `nai` on a noun that is felt and not been; the set is read from the lexicon, as the nouns whose own examples stand before `phaelo` and never before `nai`. The advisory `PHL004` also lists a noun that follows a time noun in a phrase that opens the clause, as in `tei norawhi lopia whilie.`

A Slot 0 word frames its whole sentence. The halves of a coordination and the main clause after a fronted phrase or a dependent clause are read as parts of the same command, wish, or question, so `no pheo teku shemu so whepu.` is refused as `no so whepu.` is, and `no pheo teku shemu miso sawha.` is accepted as `no miso sawha.` is. A dependent clause before a command is an ordinary clause and may carry tense. A clause after `nela`, `thona`, or `sola` may share the subject of the clause before it, so `miso` or `riso` may open it as the object of a verb that takes one (`shia to shua nela miso lea whomu to nila.`). When the clause before a coordinator stands and the one after it does not, the string is read again as one clause, since the coordinator may join phrases; if that fails too, the fault of the second clause is the one reported.

Under `lao`, `shai`, `pheo`, or `phoe`, words that fail as a clause are read as a noun phrase only when they can be one: a noun phrase holds no Slot 0 or Slot 1 particle, no opener, no relator, and no verb outside a frame or a relative clause, it does not end in `miso` or `riso`, and it does not end between a describer or a count and the noun that follows. Words that are whole as a clause and that canon bars, such as a particle out of order, `riso` with one person, or a malformed numeral, are reported with that fault and are not read again as the noun of their event. A wrong split that fails does not hide a right one. The phrase checks (`PHS111`, `PHS117`, `PHS134`, `PHS135`, and the Slot 2 and quantity checks) run on every phrase that stands outside a clause: a fronted phrase under a relator, a call after `kona`, and a fragment. A call is a noun phrase and does not begin with a preposition (`PHS041`).

`PHS132` leaves a frame or a relative clause inside a `lila` clause its own tense. `PHS133` looks past a describer to the head of the first phrase, and reports `miso` or `riso` joined to the subject of a verb that takes no object. `PHS136` reports whatever follows `misa` before an intransitive verb unless it is an adjunct: a prepositional phrase, a time phrase, or a manner word. `PHS139` holds when an opener, an adjunct, or a time phrase stands between the pronoun and `riso`, and in a command that says `thia`. `PHS140` holds when `na` or a describer stands between the person and the feeling, and does not fire where no person is said (`si kipona nai.`). For `PHS136`, `PHS139`, and the advisory `PHL004`, a time noun is one whose entry has a temporal sense and no community sense, so that dusk and year count and child and elder do not. `PHL004` stays silent in a command, whose subject is the one addressed, and when the noun after a time noun is another time noun (`mia lea lopia thimu`, my childhood). As a fragment, quoted words that name their nouns may be joined (`sha lia sho phelui nela sha mea sho phelui`), each frame stands directly before its noun, and `lo ha` and `lo ra` stand alone.

`PHS141` reports a period inside `tha ... tho` or `phe ... pho`, each of which holds one statement or one question; a `lu` condition with its consequence is the one pair that stands whole there, and several sentences are quoted with `sha ... sho`. `PHS142` reports a modal in a command, which takes aspect, `te`, voice, and `ma` and no tense, evidential, or modal. `PHS119` leaves `na` alone in the passive of a causative, where the caused verb keeps its own object or complement (`lopia na shelu se ka theo.`), and still reports it in a plain passive. `PHS041` also reports `kona` anywhere but first in its utterance: a call is an utterance of its own and ends with its period before the sentence begins. The parser still reads a call that runs into a clause with no period as one long call, because a call may end in the noun of an event (`kona nulo sano.`).

`PHS143` reports a preposition directly after `lo`: the plural has opened a noun phrase and a prepositional phrase is an adjunct of its clause, so `lo pai sila keiro` is refused and `lo whu pai sila nai keiro` or `lo noshi keiro` is the form. A numeral, a quantifier, or a deictic before a preposition is left alone, since each may stand as a phrase of its own (`ha ri mua whomu nai.`). `PHS137` also holds with no `si`: where the verb of a relative clause takes no object and a pronoun, a name, or a noun that does not name a time opens the clause, the clause has said its own subject, and it must strand a preposition for its head (`whu mia mua thalo shelira`, and not `whu mia thalo shelira`). When every reading of a `whu` clause fails for this reason alone, the report is `PHS137` and not the general `PHS090`. A `tha ... tho` or `phe ... pho` frame directly before a noun is read as that noun's content and needs no check of its own.

`PHS144` reports a `tha ... tho` or `phe ... pho` frame directly before `nai` when a subject is said. Before `nai` a frame stands with no subject, as the possibility frame, and `si` directly before the opener marks the frame itself as the subject; to say what a thing is, the frame goes before the noun whose content it gives (`ha na tha lo sila liona tho porua nai.`). `PHS137` reads a preposition as stranded only directly before `na` or the verb phrase, because two prepositions side by side are a nested pair, so `whu si mia mua nua melu to thalo shelira` is refused and `whu si mia nua melu mua to thalo shelira` is the form. It also holds where a subject is said, `na` marks the object, and the verb is not causative (`whu mia na shelu theo miona`): the head has no role left.

Since D220 five checks reach further. `PHS139` asks that the subject of `riso` be said plural, with `lo`, a count above one, a quantifier, or joined nouns, and so reports a bare noun, a noun counted once, and a singular possessed noun (`shia melu riso lothea.`). `PHS140` holds with `kelu` as with `nai`. `PHS126` reports `ko` before `ru mo` and `la mo` as well as before `mo`. `PHS111` reports `ko` before a quantifier or `ria` as before a numeral. `PHS087` reports `no` or `su` inside `phe ... pho` as inside `tha ... tho`. `PHS137` no longer fires on a causative relative clause whose subject is marked with `si` and whose object is marked with `na`, where the head is the one made to act.

`PHS145` reports `hi` on `phaelo` when the one whose source it would name is the one who feels: `mia` or `lo mia` in a statement, `thia` or `lo thia` in a question. A clause inside a frame is left alone, since the source there belongs to the one whose speech or thought the frame gives.

`PHS146` reports a `lea` without a possessor or without a following nominal in the same phrase. `PHS147` catches a missing link where a pronoun and a noun must share one phrase, as in a marked direct object. A bare pair of nouns can still name a kind. The parser cannot tell whether a writer intended that compound or forgot to say whose thing it was.

The translation register identifies documents that use the grammar through D243. The validators read the six reassigned words in their earlier roles and permit bare possessors in those documents. This affects checking only. The translations, their glosses and their digests stay as printed.

`PHS101` also keeps the verb opener in its place: `te` stands where `to` or `so` would, so a stack with `te` and either of them is reported, with a message that says so. The manner advisory `PHL001` stays silent when the stack opens with `te`, because a speaker who says `te` after an adjective has put it outside the verb phrase on purpose.

`PHS081` covers both quotation frames. A `sha ... sho` or `she ... sho` frame must stand directly before a noun-class word that it names, or the clause must end in one of the five verbs of speaking, signing, or hearing. The quoted words of a `she ... sho` frame are not Phi, and the parser never sees them: `scripts/phi_foreign.py` removes them first, so the frame reaches the grammar as the bare pair `she sho`. `PHS086` reports a frame that was already bare in the source, with nothing quoted.

## Order advisories

`shia siora to phaelo.` (they felt joy) and `shia pakiro to whano.` have the same shape: an adjective directly before the Slot 1 stack. In the first, the adjective is a quality noun and the verb's object. In the second it is a manner word, and canon puts manner inside the stack: `shia to pakiro whano.` Choosing between them takes verb valency, which the lexicon does not record, so the parser accepts both.

It also reports both. An advisory marks a sentence that parses and has a second reading under which canon's order is broken. Advisories carry `PHL` codes, print as `REVIEW` lines, and never change an exit code.

| Code | Shape | The order canon asks for, if the doubtful reading is the intended one |
|---|---|---|
| `PHL001` | An adjective stands directly before the Slot 1 stack of a verb other than `nai` or `kelu` | A manner or depictive word stands inside the stack, directly before the verb |
| `PHL002` | A noun or pronoun stands between a clause-initial `mia`, `thia`, `shia`, or `hia` (or `lo` with one of them) and a phrase opened by a preposition, `pheo`, or `phoe` | A direct object follows its adjuncts: S PP O V |
| `PHL003` | A period stands before `sho` | The closer follows the last quoted word. This one has no second reading: every line is a fault awaiting repair |
| `PHL004` | A prepositional phrase opens a clause that then names a pronoun or a name, or a `pheo` or `phoe` time phrase opens a sentence and a noun phrase follows | An adjunct that is not a clause follows an explicit subject |
| `PHL005` | A `lu` condition and its consequence both carry `to`, and neither carries `ro` | `lu` states an open condition or a habit. One past occasion, the English "when", takes `pheo` for sequence or `whau` for overlap. The sentence stands when the speaker really does not know whether the condition held |
| `PHL006` | `na` or passive `se` stands with a verb entered as intransitive, and no `ka` | An intransitive verb takes an object only through `ka`. Either the clause needs `ka` or the entry's valency is wrong |
| `PHL007` | A word stands directly beside itself within a sentence | No word stands beside itself. An opener (`si`, `na`, `te`), `miso` or `hia`, a kinship word, or a recast sentence keeps the two apart. This one has no second reading: every line is a fault awaiting repair |
| `PHL008` | An adjective stands directly before `whu` | A noun's relative clause comes first, then its adjectives, then the noun. The order stands only when the adjective is a quality noun that ends the phrase before the clause |
| `PHL009` | Two adjectives are joined before a noun (`whalo nela theru whomu`) | A joiner joins whole phrases, so the first adjective stands alone as a quality. Two describers of one noun stack with no joiner (`whalo theru whomu`) |

The checks stay quiet where the surface settles the reading. For `PHL001` that means a name atom, or an adjective marked as a noun phrase by a preposition, `lo`, a numeral, a quantifier, a classifier, or coordination with a noun. For `PHL002` it means a gapped relative clause, a compound subject, and a bare time phrase such as `nosa` or `whireo philo`, which is an adjunct like the phrase after it. The cost of the last exemption is that a time noun used as a real object before an adjunct passes unseen. `PHL004` stays quiet when no subject follows the opening phrase (`mua whomu therilu.`, `no seu mia shua.`), and it does not see a fronted place phrase whose subject is an ordinary noun. Unframed speech and an untensed dependent clause leave no mark the parser can find; both need a reader.

```bash
python3 scripts/validate_sentences.py --sentence "shia pakiro to whano."
python3 scripts/validate_sentences.py --paths texts/example.md --lint
python3 scripts/audit_sentence_order.py --output documents/validation/sentence_order_baseline.txt
python3 scripts/audit_sentence_order.py --check
```

A literal `--sentence` always prints its advisories. Corpus runs print them with `--lint`.

`documents/validation/sentence_order_baseline.txt` is the review ledger. It lists every advisory in the lexicon and the active Markdown, keyed by code, flagged word, file, and sentence, with no line numbers, so unrelated edits leave it alone. CI regenerates it and fails on any difference. A new candidate therefore reaches review as one added line, and a repaired sentence as one removed line.

The ledger mixes two kinds of line: sentences whose order is right under the reading their author meant, and sentences that still need repair. Presence in the ledger means a sentence has been seen, not that it has been cleared. Lines from `texts/` wait for the two-phase translation process before any change.

## Counting readings

The parser answers whether a sentence has a canonical parse. `scripts/phi_readings.py` asks how many it has. Phi marks the edges of embedded statements, questions, and quotations with words and leaves the commoner edges unmarked: where the subject ends and the object begins, where a prepositional phrase ends, whether a quality word before the verb is manner or object, and where an adverbial or relative clause hands over to the clause around it.

A reading is one way of dividing a clause into phrases. For each core clause the counter takes the words before the Slot 1 stack, or before the verb when there is no stack, and enumerates every division that canon's order allows: subject, adjuncts, object or complement, then manner. It adds every place a dependent clause could end, using the parser to decide which ends are grammatical and its own phrase rules to discard the ones that leave an undividable clause. Readings multiply across the clauses of a sentence. Each sentence inside a quotation is counted as a sentence of its own.

`phao lopia shelu theo.` has three divisions. A boundary can follow either of the first two nouns, or all three can form one compound. For the parent's child reading the book, `phao lea lopia na shelu theo.` gives one division. For the parent reading the child's book, `phao na lopia lea shelu theo.` also gives one. The object opener fixes the boundary and `lea` identifies the relationship.

Two counts are reported. The conservative count lets a noun, pronoun, or name end a phrase anywhere and lets an adjective or verb stand as a phrase only by itself and only where nothing else can end the phrase. The full count also lets an adjective (quality noun) or a verb (event noun) head a phrase with modifiers of its own, as in `thia lea shua`, your coming. The two readings of the earlier `mia nohero to helui.` now have distinct forms. For "my belief changed" say `mia lea nohero to helui.` and for "I changed the belief" say `mia nohero to helui.`

What the figure is not:

- It is an upper bound on structural choice. The division count uses no verb valency and no meanings. A structurally possible compound may make no sense. It does not estimate how often a reader goes wrong.
- It does not count bracketing inside a phrase, the role of a clause's only bare phrase (subject or object), or which referent a pronoun picks out. The last two are where the certified texts' recorded misreadings fall, and the next section counts them.
- It follows the parser's choice for clause coordination, and a small share of sentences in the texts fall outside its clause model; the report lists them as not modelled.

```bash
python3 scripts/audit_phrase_readings.py --sentence "phao lopia shelu theo."
python3 scripts/audit_phrase_readings.py
python3 scripts/audit_phrase_readings.py --paths texts/velveteen_rabbit.md
python3 scripts/audit_phrase_readings.py --openers ha ra lo
```

The last form is a what-if. Canon lets a possessor stand before a phrase that opens with `ha` or `lo` (`lo mia lea lo manuwhe`). `--openers` counts the readings that would remain if the listed Slot 2 words always began a new phrase.

## Open roles and third persons

`scripts/phi_roles.py` counts the two things the reading count leaves out.

The role count finds clauses with one bare phrase before a transitive verb. Phi marks no case and lets a subject or an object go unsaid, so such a phrase could in principle be either. Canon settles it in a main or dependent clause: the lone phrase is the subject, and an object standing alone is opened by `na`. `lopia nuola.` is "the child eats". The count therefore lists the clauses that rule decides, which is where a writer who meant the object has to have said so. A relative clause is outside the rule: in `whu mia nila miona`, the person is the one I see or the one who sees me. A passive, a command, `na`, or a second bare phrase settles the role.

Each verb entry records its valency, and the count reads it. Only a verb entered as `transitive` leaves a lone phrase to the rule; an `intransitive` verb has only a subject, and with a verb entered as `both` the lone phrase is the affected thing on either reading. The corpus is still asked which verbs it shows with an object (in the passive, with `na`, with two bare phrases that cannot be read as one, or in a command over a noun phrase), and the report names any verb entered as intransitive that the corpus shows with one.

A contested third person is a `shia`, or an unsaid subject, at a point where two or more third persons are live. A third person here is the head of a clause-initial bare phrase that is a noun or a name, and it stays live for three further sentences. The tracker knows nothing of animacy or plausibility. It also counts clauses with two separate `shia`, where the listener has to tell them apart inside one clause.

Both counts are indicators of exposure. A first-person `mia nila.` is an open role by this definition and no reader stumbles on it, so the report also gives the open roles whose phrase is not `mia` or `thia`.

## The phrase-reading ledger

`documents/validation/phrase_readings_baseline.txt` holds one row per file: sentences, sentences with more than one division on each count, open roles, relative clauses with an open head, uses of `shia`, contested uses, and clauses with two `shia`. Every dictionary example is gathered into one `vocabulary/` row. CI regenerates the ledger and fails on any difference.

```bash
python3 scripts/audit_phrase_readings.py --output documents/validation/phrase_readings_baseline.txt
python3 scripts/audit_phrase_readings.py --check
```

The figures are for watching a trend, text by text. A row usually changes only when its file does. The role columns also move when a verb's entry changes its valency.

## Limits

The parser knows grammar, not the English translation beside it. It cannot decide whether an evidential claim is warranted, whether an honorific tells the truth about a relationship, or whether a source sentence has been translated faithfully.

Some attachment remains ambiguous on the Phi surface. A clause-initial pronoun can head a possessive phrase when later structure forces that reading, while event nouns and quality nouns retain their verb or adjective spelling. Embedded questions no longer add another uncertain boundary: `phe` opens the complete question and `pho` returns the listener to the surrounding clause. The parser accepts any legal surface parse instead of inventing semantic valency. It can enforce `misa` against a visible preposition, complement frame, or Slot 1 stack, but a bare noun chain may admit more than one legal subject-object reading. A sentence whose intended object order depends only on the English translation still needs a human reading; the order advisories above collect the two commonest cases for that reading. The machine catches determinate modifier-first failures and leaves genuine lexical ambiguity visible.

## Corpus adoption

CI parses every structured lexicon example, the maintained teaching corpus, and the grammar regression suite. Literary texts and older evaluation material predate this parser, so the broader `--docs` scan remains an audit and migration tool until each remaining corpus area has been reviewed against the new tree. A clean default run means every dictionary sentence and every recognized example in canon, the references, manual, pamphlets, primer, book, Kia, and the Short Road parses. It does not yet say the same about every literary or evaluation line.

Each reviewed corpus area can move under the mandatory command after its rejected sentences have been separated into text defects and parser defects. The text changes only after the parser defects are repaired. That order matters: an old sentence does not become grammatical merely because satisfying a mistaken diagnostic would be convenient.
