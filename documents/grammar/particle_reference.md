# Phi Particle Reference

This document provides a complete inventory of all particles in Phi, organized by the three-slot system. All particles follow strict CV structure and announce their grammatical function BEFORE the content they modify. The shape is chartered: one plain syllable, never a digraph onset. Phi's other one-syllable family, the eight complementizers, opens on a fricative digraph instead, so a listener can sort the two apart at the first sound.

## The Three-Slot System

Particles appear in a fixed order based on their slot:

**[Slot 0] [Subject] [Adjuncts] [Object] [Slot 1 stack] [Verb]** — Slot 2 particles attach directly before whichever word they modify; adjunct prepositional phrases stand before the direct object (S PP O V) An adjunct that is not a clause follows an explicit subject and does not open the sentence ahead of it. A clause under `lao`, `pheo`, `phoe`, `shai`, or `whau` comes first and carries its own tense, counted from the moment of speaking; so does a clause under `tei`, and a `lao` or `shai` phrase over a noun stands first as well. A `lila` clause carries no tense.

Example:
```
pi mia so ki po shelomu.
POL 1SG FUT PFV POT understand.
(Politely, I will be able to have understood.)
```

---

## Slot 0: Sentence Frame Particles

These particles appear at the **very beginning** of a sentence and announce the communicative intent of the entire utterance. They frame how the listener should receive what follows.

### `re` - Question Marker (Q)
**Function**: Announces that the sentence is a yes/no question
**Position**: Sentence-initial only
**Example**:
```
re thia lumani lothea.
Q 2SG family love.
(Do you love your family?)
```

### `no` - Imperative Marker (IMP)
**Function**: Announces that the sentence is a command or request
**Position**: Sentence-initial only
**Example**:
```
no lumani naphe.
IMP family help.
(Help the family.)
```
**Tense**: a command carries none. Neither `to` nor `so` follows `no`, and a time phrase says when: `no pheo teku shemu whepu.` (Go soon.) Aspect particles, `te`, voice, and `ma` may stand: `no ma whepu.` (Do not go.) `no lopia ka nulae.` (Put the child to sleep.) A command takes no modal: permission and need are statements (`thia po whepu.`, you may go).

**The one addressed**: usually unsaid, so a lone phrase before the verb is the object. It may be spoken, as `thia` or `lo thia` standing first, and is then the subject: `no thia theo.` (You, read.) `no lo thia whepu.` (Go, all of you.) An object who is the one addressed takes `na` (canon: *A command's lone phrase is the object*).

**Source and frames**: a command claims nothing and takes no evidential. It does not stand inside `tha ... tho`: a reported command is quoted with `sha ... sho` or restated as what it laid on someone (canon: *A command is quoted or restated*).

### `lu` - Realis Conditional (COND)
**Function**: Announces a real or likely conditional ("if")
**Position**: Sentence-initial only
**Example**:
```
lu thia naphe. mia na towhe phaelo.
COND 2SG help. 1SG OBJ well feel.
(If you help, I feel well.)
```
**Note**: with `ro` on the consequence the pair states a habit, English whenever (`lu pheralu lepa. lo mia mua whomu ro manolu.`), and a negated condition is unless. One past occasion is not a condition; English when takes `pheo` or `whau` there (canon: *"When" is sorted, not coined*).

**Reach**: the condition governs exactly the sentence after it, and the sentence after the pair stands on its own. A consequence in several parts joins them with `nela`, `thona`, or `sola`, and several conditions join the same way inside the `lu` sentence. Inside `tha ... tho`, `phe ... pho`, or `sha ... sho` the pair stands whole, with its period. The consequence may be a statement, a question, or a command. Nothing stands between the two sentences: a call or an interjection comes before the condition (`kona melu. lu pheralu lepa. no whepu.`), and a second `lu` sentence cannot follow the first (canon: *A condition governs the next sentence*, *A consequence or a condition in several parts*, *A conditional inside a frame*, *Nothing stands between a condition and its consequence*).
```
lu pheralu lepa. lo mia so thalo nela lo mia so hola.
COND rain fall. PL 1SG FUT walk COORD PL 1SG FUT laugh.
(If it rains, we will walk and we will laugh.)

shia tha lu pheralu lepa. lo mia so thalo tho to haolu.
3SG DECL.COMP COND rain fall. PL 1SG FUT walk DECL.COMP.CLOSE PST speak.
(They said that if it rains we will walk.)
```

### `lu he` - Irrealis Conditional (COND.IRR)
**Function**: Announces a condition the speaker sets apart from what they take to be so: unreal, hypothetical, or counterfactual ("if only", "if it were that"). `he` is a stance and claims no knowledge; plain `lu` is for a condition the speaker treats as one that may be met
**Position**: Sentence-initial only (two particles)
**Example**:
```
lu he mia to naphe. shia to ma whepu.
COND IRR 1SG PST help. 3SG PST NEG go.
(If I had helped [but I didn't], they would not have left.)
```

### `su` - Optative Marker (OPT)
**Function**: Announces a wish, hope, or prayer
**Position**: Sentence-initial only
**Tense**: none. A wish carries no `to` or `so`, as a command carries none; a time phrase says when (`su pheralu pheo teku shemu lepa.`, may rain fall soon). Aspect, voice, and `ma` stand, and a wish takes no evidential. A wish that the past had been otherwise takes the verb `pula` with a tensed frame: `mia tha mia to whepu tho pula.` (I wish I had gone.)
**Example**:
```
su sila towhe nai.
OPT community well be.
(May the community be well / I hope the community is well.)
```

### `pi` - Politeness Marker (POL)
**Function**: Announces that the entire utterance is polite/respectful
**Position**: Sentence-initial only. It combines with `re` and with `no` and with no other Slot 0 particle: `pi re`, `pi no`.
**Example**:
```
pi no lumani naphe.
POL IMP family help.
(Please help the family.)

pi re thia po naphe.
POL Q 2SG POT help.
(Could you please help?)
```

---

## Slot 1: Verb Phrase Particles

These particles appear **before the verb** and announce temporal, aspectual, evidential, and modal information about the action. When multiple Slot 1 particles appear together, they **must follow this order**:

**Tense > Aspect > Voice > Evidentiality > Modality > Negation**

Each rank admits at most one particle per clause; the single ruled pairing is voice's `se ka`, the passive of a causative (canon, *One per rank*). The optional opener `te` may take the tense place instead of `to` or `so`.

### The verb opener

#### `te` - Verb Phrase Opener (PRED)
**Function**: Announces that the verb phrase begins here; claims no time
**Usage**: Optional. `te` takes the first place in the Slot 1 stack, where `to` or `so` would stand, and never stands with either. Other Slot 1 particles follow it in their ranks. A word before it is an argument or an adjunct; an adjective after it gives the manner of the act.
**Example**:
```
shia whelao te thumela.
3SG good PRED teach.
(They teach goodness.)
```
```
shia te whelao thumela.
3SG PRED good teach.
(They teach well.)
```
After a relative clause it keeps two verbs apart, and because it claims no time it also stands in a command or a purpose clause:
```
mia whu thia to kealo te theo.
1SG REL 2SG PST create PRED read.
(I read what you created.)
```
Listen for the vowel in `te` beside past `to`. Only `to` places the event in the past.

### Tense Particles

#### `to` - Past Tense (PST)
**Function**: Announces action occurred in the past
**Example**:
```
mia to shelomu.
1SG PST understand.
(I understood.)
```

#### `so` - Future Tense (FUT)
**Function**: Announces action will occur in the future
**Example**:
```
mia so shelomu.
1SG FUT understand.
(I will understand.)
```

**Note**: Present tense is unmarked (zero particle).

### Aspect Particles

#### `ki` - Perfective Aspect (PFV)
**Function**: Announces completion at the tense's reference time: `ki` have done, `to ki` had done, `so ki` will have done
**Example**:
```
mia to ki shelomu.
1SG PST PFV understand.
(I had understood.)
```

#### `hu` - Imperfective Aspect (IPFV)
**Function**: Announces ongoing, progressive action — in mid-flow; habits take `ro`
**Example**:
```
mia hu shelomu.
1SG IPFV understand.
(I am understanding.)
```

#### `pa` - Inchoative Aspect (INCH)
**Function**: Announces the beginning of an action
**Example**:
```
mia pa shelomu.
1SG INCH understand.
(I begin to understand / I am starting to understand.)
```

#### `tu` - Cessative Aspect (CESS)
**Function**: Announces the ending of an action
**Example**:
```
mia tu shelomu.
1SG CESS understand.
(I stop understanding / I cease to understand.)
```
**Note**: unmarked `tu` is the stopping itself. A state that has ended, English no longer, has its stop in the past and takes `to tu`: `lopia mua ha whomu to tu menui.` (canon: *The small words compose*).

#### `ro` - Habitual Aspect (HAB)
**Function**: Announces that the action recurs regularly or characteristically
**Example**:
```
mia ro theo.
1SG HAB read.
(I read regularly / I habitually read.)
```

### Voice Particles

#### `se` - Passive Voice (PASS)
**Function**: Announces that the subject receives the action (promotes object to subject)
**Structure**: `[Patient] se [Verb]`
**Example**:
```
Active:  mia nophi kealo.    (I create the story.)
Passive: nophi se kealo.     (The story is created.)
```
**Note**: a passive names no doer. When the doer is said the sentence is active, with `ko` on the thing affected where that is the point: `lopia ko shelu to theo.` (It was the book the child read.) A `lue` phrase in a passive clause gives where something comes from, never who did it (canon: *A passive names no doer*).

#### `ka` - Causative Voice (CAUS)
**Function**: Announces that the subject causes someone/something else to do the action — a voice particle: like `se`, it restructures who acts and claims nothing about certainty or obligation
**Structure**: Changes sentence structure. The causer becomes the subject and the one made to act stands after it: as the causative's object when the verb takes none, and as a bare phrase before the verb's own object when it takes one
**Examples**:
```
Base:      lopia nulae.           (The child sleeps.)
Causative: mia lopia ka nulae.    (I make the child sleep.)

Base:      thia nophi shelomu.      (You understand the story.)
Causative: mia thia nophi ka shelomu. (I make you understand the story.)
```
**Edges**: with three bare phrases before the verb, `na` opens only the last. Where the causer and the one made to act are hard to tell apart, the caused event is said as a clause under `pilewha`: `phao tha lopia lea melu na shelu theo tho pilewha.` (The parent has the child's friend read the book.) With a verb that takes no object, the one made to act takes `na`: `wheo na melu lea lopia ka nulae.` (The elder puts the friend's child to sleep.)
**Manner**: a manner word after `ka` describes the verb it stands before, which is what the one made to act does: `mia na lopia to ka sheramu whepu.` (I made the child go slowly.) How the causing was done goes outside the verb phrase: `mia roe sheramu keiro na lopia to ka whepu.` (By a slow way I made the child go.)
**Combinations**: the voice pair is fixed `se ka` (`lopia se ka nulae.`, the child is made to sleep). Under it the caused verb keeps its own object or complement, which `na` may open (`lopia na shelu se ka theo.`, the child is made to read the book); with modals, voice precedes modality (`ka ku` must make, `ka po` can make); `ka ma` denies the causation itself.

### Evidentiality Particles

Evidential particles mark the claimed source of a statement: what the speaker offers as where it came from, not proof that it is known, true, or reliable. They are optional — an unmarked sentence is a plain assertion, claiming no source — and marking one makes the claimed source an audible part of the message.

#### `hi` - Direct Evidence (DIR)
**Function**: Announces that the speaker directly witnessed the event through their own senses
**Position**: After voice, before modality (optional; `hi` adds the witness claim explicitly)
**Example**:
```
mia hi nila.
1SG DIR see.
(I see [I directly witness this].)
```

#### `ke` - Inferential Evidence (INFER)
**Function**: Announces that the speaker inferred the information from evidence
**Example**:
```
shia to ke whepu.
3SG PST INFER go.
(They left [I infer from evidence].)
```

#### `ti` - Reportative Evidence (REP)
**Function**: Announces that the speaker received this information from another source
**Example**:
```
lo miona to ti naphe.
PL person PST REP help.
(People helped [I was told].)
```

#### `ho` - Assumptive Evidence (ASSUM)
**Function**: Announces that the speaker is assuming or supposing rather than knowing
**Example**:
```
thia ho shelomu.
2SG ASSUM understand.
(You understand [I assume].)
```

#### Whose source

An evidential gives the source for the clause whose verb it stands before. In a statement that source is the present speaker's. Two positions shift it.

In a question the source is the hearer's. The asker claims none and asks for an answer from the one named:

```
re shia to hi whepu.
Q 3SG PST DIR go.
(Did they leave, as far as you saw?)
```

The answer may carry a different particle, or none.

Inside a `tha … tho` frame the source belongs to the person whose speech or thought the frame gives. Before the main verb it is the present speaker's again, a source for the saying or knowing itself:

```
ne sulae tha lopia to ke whepu tho to haolu.
NAME sulae DECL.COMP child PST INFER go DECL.COMP.CLOSE PST speak.
(sulae said that the child had left, which sulae inferred.)

ne sulae tha lopia to whepu tho to ti haolu.
NAME sulae DECL.COMP child PST go DECL.COMP.CLOSE PST REP speak.
(sulae reportedly said that the child had left.)
```

When the subject is the speaker, the two are one person: `mia tha pheralu to lepa tho ke sano.` says that the speaker knows of the rain by inference.

Inside an embedded question the source belongs to the one the question is put to, as in the direct question it reports. With a verb of knowing or wondering nobody is asked, and it is the subject's own:

```
mia phe shia to hi whepu pho to thilou.
1SG INT.COMP 3SG PST DIR go INT.COMP.CLOSE PST inquire.
(I asked whether they left, as far as the one I asked had seen.)

shia phe melu to hi kamo pho sano.
3SG INT.COMP friend PST DIR arrive INT.COMP.CLOSE know.
(They know, having seen it, whether the friend arrived.)
```

In a `lu` condition the source is the speaker's: `lu shia to ke whepu.` is if they left, as I infer. A frame that gives no one's speech or thought, as before `po nai`, leaves it with the speaker.

An evidential gives the source of a claim, so it does not stand where nothing is claimed. A command, a wish with `su`, and a `lila` clause take none.

A future event has not yet been witnessed, so `hi` has no source to claim beside `so`. A prediction from present signs takes `ke`, a forecast received from someone takes `ti`, and an expectation from the usual pattern takes `ho`: `pheralu so ho lepa.` (Rain will fall, I expect.)

A speaker's own feeling is ordinarily unmarked: `mia na siora phaelo.` (I feel joy.) An adjective state felt as its quality noun takes `na`, since a bare adjective directly before the verb can be heard as manner (canon: *An adjective state may be felt as its quality noun*). `ke` or `ti` fits when the speaker reasons from bodily signs or repeats what someone else said about them. `hi` does not stand there: a feeling of one's own is felt and not witnessed, and the plain sentence already speaks at first hand. The same holds in a question put to the one who feels (`re thia kipona phaelo.`, do you feel pain?). `hi` stands for what a speaker saw of someone else: `shia kipona hi phaelo.`

### Modality Particles

#### `po` - Possibility/Ability Modal (POT)
**Function**: Announces that the action is possible or that the subject has ability
**Example**:
```
mia po shelomu.
1SG POT understand.
(I can understand / I am able to understand.)
```

#### `ku` - Necessity Modal (NEC)
**Function**: Announces that the action is necessary or obligatory
**Example**:
```
mia ku naphe.
1SG NEC help.
(I must help / I have to help.)
```

### Negation

#### `ma` - Negation (NEG)
**Function**: Announces that the action does NOT occur
**Position**: After all other Slot 1 particles
**Example**:
```
mia ma shelomu.
1SG NEG understand.
(I do not understand.)

mia so ki po ma shelomu.
1SG FUT PFV POT NEG understand.
(I will not be able to have understood.)
```

`ma` negates a predicate, so it never enters a noun phrase to negate a descriptor. A negative attribute uses the ordinary prenominal relative clause: `whu mioru ma nai thekiro`, writing that is not beautiful.

**Modal negation conventions** (order is always modal-then-`ma`):
- `po ma V` — cannot (the possibility is denied)
- `ku ma V` — must not (the necessity is to refrain)
- `ka ma V` — the causation is denied (I did not make them V); making someone refrain takes its own verb or two clauses.
- "Need not" (absence of obligation) is never expressed by reordering. Use the freedom periphrasis: `S lila V ralu nai` — "S is free as to V-ing": `thia lila whepu ralu nai` (you need not go).
- "May not" (the negative is possible; also "not necessarily") is never expressed by reordering, and `ma po` is not licensed. Use the possibility frame: the negated clause inside `tha ... tho`, with `po` on the outer `nai`: `tha shia so ma shua tho po nai` (they may not come). English "may not" as refused permission is `po ma`.

### Stacking Example

When multiple Slot 1 particles combine, they follow strict ordering:
```
mia to hu ke po ma shelomu.
1SG PST IPFV INFER POT NEG understand.
(I was not able to be understanding [I infer].)
```
Order: Tense (`to`/`so`) > Aspect (`ki`/`hu`/`pa`/`tu`/`ro`) > Voice (`se`/`ka`) > Evidentiality (`hi`/`ke`/`ti`/`ho`) > Modality (`po`/`ku`) > Negation (`ma`)

### Pairs that a mishearing reverses

Four pairs of Slot 1 particles can make opposite claims from the same place, so a mishearing changes what was said. Each entry names its partner.

| Pair | Claims | What tells them apart |
|---|---|---|
| `to` / `so` | past / future | the first sound: a stop against a hiss |
| `ki` / `hu` | complete / in progress | both the onset and the vowel |
| `hi` / `ho` | witnessed / assumed | the vowel: front and unrounded against back and rounded |
| `ka` / `ke` | causative / inferential | the vowel: `a` against `e` |

The three forms at the head of the stack are `te`, `to` and `so`. Only one can appear there.

The difference between `ka` and `ke` is one vowel. In the next three sentences listen for the child. With `lea` the child is part of the subject. With `na` the child is the one I put to sleep.
```
mia lopia to ka nulae.
1SG child PST CAUS sleep.
(I made the child sleep.)

mia lea lopia to ke nulae.
1SG GEN child PST INFER sleep.
(My child evidently slept.)

mia na lopia to ka nulae.
1SG OBJ child PST CAUS sleep.
(I made the child sleep.)
```

### Scope inside Slot 1

The order of Slot 1 is fixed, and it is not a map of scope. Scope runs in three layers. The evidential gives the source for the whole tensed clause, wherever it stands. Tense, aspect, and voice shape the event in the order they stand. Modality and negation stand last and apply to the event as aspect and voice have shaped it, inside tense.

| Pair | Example | Reading | Wider |
|---|---|---|---|
| tense, aspect | `mia to ki theo.` | I had read. | tense |
| tense, voice | `shelu to se theo.` | The book was read. | tense |
| tense, evidential | `shia to ke whepu.` | They left, I infer. | evidential |
| tense, modal | `mia to po naphe.` | I was able to help. | tense |
| tense, negation | `mia to ma theo.` | I did not read. | tense |
| aspect, voice | `mia na lopia ro ka nulae.` | I regularly put the child to sleep. | aspect |
| aspect, evidential | `shia to hu ke whepu.` | They were leaving, I infer. | evidential |
| aspect, modal | `thia tu po hola.` | You can stop laughing. | modal |
| aspect, negation | `mia ki ma theo.` | I have not read. | negation |
| voice, evidential | `shelu to se ti theo.` | The book was read, by report. | evidential |
| voice, modal | `mia na lopia ka ku nulae.` | I must put the child to sleep. | modal |
| voice, negation | `mia na lopia ka ma nulae.` | I do not make the child sleep. | negation |
| evidential, modal | `thia ho po naphe.` | You can help, I assume. | evidential |
| evidential, negation | `shia to hi ma whepu.` | They did not leave, and I saw as much. | evidential |
| modal, negation | `mia po ma thalo.` `thia ku ma whepu.` | I cannot walk. You must not go. | negation over `po`, `ku` over negation |

`ma` denies the event as the aspect before it has shaped it. That holds for all five aspects:

| Form | Reading |
|---|---|
| `ki ma V` | has not done |
| `hu ma V` | is not doing |
| `pa ma V` | does not begin to |
| `tu ma V` | does not stop |
| `ro ma V` | it is not the habit to |

Some meanings want a scope the stack does not give. Each has a settled way of being said:

| Meaning | How it is said |
|---|---|
| need not | the freedom periphrasis: `thia lila whepu ralu nai.` (You need not go.) |
| may not, not necessarily | the possibility frame: `tha shia so ma shua tho po nai.` (They may not come.) |
| may have | the same frame over a past clause: `tha shia to whepu tho po nai.` (They may have left.) |
| free, obliged, or able to act | the modal adjective frame, `S lila V` before `ralu` (free), `naseme` (obliged), or `tiale` (able) and `nai`: `mia lila whepu naseme nai.` (I am obliged to go.) With any other adjective a `lila` clause is a purpose and stands before a main clause |
| begin to be able, become free or obliged | the modal adjective frame closed by `kelu`: `mia lila theo tiale kelu.` (I am becoming able to read.) |
| used to be able, an aspect over a modality | the same frame with the aspect before `nai`: `mia lila thalo tiale to ro nai.` (I used to be able to walk.) |
| make someone able, free, or obliged | the same frame with `ka nai`: `mia lopia lila nulae tiale ka nai.` (I made the child able to sleep.) |
| make someone not do | a verb of its own, or two clauses |
| a habit that belongs to the ones made to act | the aspect goes into a clause of its own (canon, *Aspect under `ka` describes the causing*) |
| never or seldom, as a habit of not doing | a quantifier over time with the plain verb: `mia mawha thimu ha shane.` (I never tell this.) |
| begin not to | `tu`, since beginning not to do is stopping |
| stop not doing | `pa`, since that is beginning |
| not yet | `tei nosa` with `ma`: `melu tei nosa ma kamo.` (The friend has not yet arrived.) |
| no longer | `to tu`: `lopia mua ha whomu to tu menui.` (The child no longer lives in this house.) |
| a source denied | a clause of its own with a verb of perceiving: `mia ha to ma nila.` (I did not see this.) |

---

## Slot 2: Word-Level Particles

These particles appear **immediately before** the specific word they modify (noun, verb, or adjective). When several modify the same word, wider relations stand earlier — `na` or `si` > `me`/`li` > `ha`/`ra` > `lo`/numerals > `ko` > `ru`/`la`/`pe`/`mi`/`mo` > word — modifier-first inside the phrase (canon, *Slot 2 nests*).

### The genitive link

`lea` (GEN) is a two-syllable relator inside a noun phrase. It follows a spoken possessor. A role opener comes before the whole group, as in `na mia lea ha serao shelu` (this old book of mine, as object). A first mention of a new kind can be a bare compound. See [Expressing possession](../../manual/part4_grammar/ch11_nouns/06_expressing_possession.md).

### Object

#### `na` - Object Opener (OBJ)
**Function**: Announces that the direct object begins here, or the complement before `nai` and `kelu`
**Usage**: Optional wherever a subject is said, and needed when an object stands alone (canon: *The lone phrase is the subject*). `na` stands at the outer edge of the object phrase, before `me` or `li` and before any possessor. Everything from `na` to the Slot 1 stack, or to the verb when there is no stack, is the object; the subject, every adjunct, and in a causative the one made to act stand before it. Before `nai` or `kelu` the phrase it opens is the complement: `mia lea phao na wherule nai` (my parent is a poet). One per clause.
**Example**:
```
phao lea lopia na shelu theo.
parent GEN child OBJ book read.
(The parent's child reads the book.)
```
```
phao na lopia lea shelu theo.
parent OBJ child GEN book read.
(The parent reads the child's book.)
```
Before a clause's only phrase it marks an object whose subject is unsaid, and it works the same inside a relative clause:
```
na lopia to nila.
OBJ child PST see.
(It saw the child.)
```
**Note**: a passive clause has no object to mark, apart from the passive of a causative (`se ka`), and `na` never opens the object of a preposition. In a relative clause it may stand directly after a preposition whose own object is the gap, and it opens the direct object there as anywhere: `whu mia roe na wholea kati kiru` (the chisel I cut the wood with). Before `nai` or `kelu` it opens the complement, as above. With no Slot 1 particle after it, a word directly before the verb belongs to the object (canon: *`na` opens the object*).

### Subject

#### `si` - Subject Opener (SBJ)
**Function**: Announces that the subject begins here, and with it the clause
**Usage**: Optional wherever a subject is said. `si` stands before the first word of the subject phrase, at its outer edge. The subject is the first phrase of its clause, so only what opens that clause or stands ahead of it may come before `si`: a Slot 0 word, a discourse marker, a vocative, a dependent clause or a `lao` or `shai` phrase, and the coordinator, relator, `whu`, or frame opener of a clause that is joined or embedded. It shows where the subject begins; `na` or the Slot 1 stack shows where it ends. One per clause, and none in a command.
**Example**: after a dependent clause it shows where the main clause begins.
```
pheo melu to kamo si lo mia to nuola.
POST friend PST arrive SBJ PL 1SG PST eat.
(After the friend arrived, we ate.)
```
```
lao pheralu si ruela whirua nai.
BECAUSE rain SBJ path wet be.
(Because of the rain, the path is wet.)
```
Inside a relative clause it shows that the phrase left there is the subject, so the head is the object:
```
whu si mia nila miona shua.
REL SBJ 1SG see person come.
(The person I see is coming.)
```
The two openers can share a clause. `si phao na lopia lea shelu theo.` (The parent reads the child's book.)

### Keeping a word from itself

No Phi word stands directly beside itself (canon: *No word stands beside itself*). Where two phrases would bring the same word together, the opener of the second phrase stands between them: `si` before a subject, `na` before an object or complement, `te` before the verb.
```
whu naphe na naphe howhela.
REL help OBJ help receive.
(One who helps receives help.)

whu si whu mia lothea miona to kealo nophi mioru nai.
REL SBJ REL 1SG love person PST create story beautiful be.
(The story that the person whom I love created is beautiful.)

mia remo te remo.
1SG think PRED think.
(I think a thought.)
```
A pronoun that would repeat takes `miso` or `hia` in its second place, and kinship uses `tenere` (grandparent) in place of a stacked `phao`. My friend's friend is `mia lea melu lea melu`. Each link tells us whose friend we mean. "This is here" names its thing: `ha thena ha nai.` Where the head of a relative clause would repeat the clause's own verb as its event noun, a possessor says it instead: `phao lea kimopa mioru nai.` (The parent's photograph is beautiful.) Words quoted inside `sha … sho` or `she … sho` are the quoted speaker's and stand as they were said.

### Number

#### `lo` - Plural Marker (PL)
**Function**: Announces plurality for unquantified nouns
**Usage**: Use `lo` when indicating plurality WITHOUT a number or quantifier. When a numeral or quantifier is present, the number itself indicates plurality, making `lo` redundant.

**With `lo` (unquantified plural)**:
```
lo melu.
PL friend.
(friends - plural, no specific quantity)

mia lo melu phaelo.
1SG PL friend feel.
(I feel my friends - multiple, uncounted)
```

**Without `lo` (number implies plurality)**:
```
ri melu          (two friends - 'ri' already implies plural)
ta shao lipha shiro (three trees - number implies plural)
sheloi melu      (many friends - quantifier implies plural)
```

**Rule**: Never combine `lo` with numerals or quantifiers—this would be redundant.

### Ordinality

#### `nu` - Ordinal Marker (ORD)
**Function**: Announces that a numeral indicates position rather than quantity
**Structure**: `nu [cardinal number] [noun]`
**Example**:
```
nu ta lopia.
ORD one child.
(first child)

nu ri philo.
ORD two day.
(second day)
```

### Focus

#### `ko` - Focus Marker (FOC)
**Function**: Announces emphatic focus on a particular element
**Example**:
```
mia ko lothea shelomu.
1SG FOC love understand.
(I understand *love* [specifically, not other things].)
```
**Note**: `ko` does not stand before a comparison, with or without `ru` or `la`: `ko mo` would differ from the superlative `mo ko` by order alone. Nor does it stand on a quantity: before a numeral, a quantifier, or `ria` it is refused, and the focus falls on the noun (`sheloi ko miona shua.`, it is people who come in numbers). Focus on a comparison goes on the thing compared: `ha ko lohau sheo ra lohau mo whalo nai.` (It is this dog that is larger than that dog.)

### Addition and restriction

#### `me` - Additive (ALSO)
**Function**: Announces that the marked element is added to what came before ("also", "too")
**Example**:
```
me mia shua.
ALSO 1SG come.
(I come too.)
```

#### `li` - Restrictive (RESTR)
**Function**: Announces that the statement holds for the marked element alone ("only")
**Example**:
```
li shia shelomu.
RESTR 3SG understand.
(Only they understand.)
```
**Note**: `li` fences identity — who, which, when — never quantity; counts are stated exactly or with `henoi` (canon: *li is a fence, not a sigh*).

**On a verb**: when `me` or `li` applies to the verb, it stands before the whole verb phrase, outside the Slot 1 block, and never between the block and the verb:
```
shia me to pa nulae.
3SG ALSO PST INCH sleep.
(They also fell asleep.)
```

**Even and except**: `me` followed directly by `ko` says even, and with a negated verb not even:
```
me ko lopia ha shelu po theo.
ALSO FOC child PROX book POT read.
(Even a child can read this book.)
```
`li` on the exception, with the verb negated, says all but: `li phao kau kowhela to ma shua.` is only the parent did not come to the council. It never says not only, which is the first thing stated plainly and the further thing added with `me`: `mia napa nuola nela me lureko nuola.` (I eat bread, and fruit too.) Again is the adjective `ture`, not `me` (canon: *Again is `ture`* and *The small words compose*).

### Degree

Four particles occupy the degree position, each standing directly in front of the word it measures. That word can be an adjective, a verb, or a noun with degrees of its own. One per phrase: they never stack with each other. The one fixed pair is with the comparative: `ru` or `la` may stand directly before `mo`, so `ru mo whelao` is much better and `la mo whalo` a little larger.

#### `ru` - Intensifier (INTS)
**Function**: Announces intensification of the following word ("very", "truly")
**Example**:
```
ru whelao.
INTS good.
(very good)
```
**Note**: `nuhe` (sadness), `sukima` (fear), `whiloru` (dizziness), and `tupeka` (burden) have no adjective anywhere in the lexicon, so a degree particle on the noun is the only route those states have to one:
```
mia ru nuhe phaelo.
1SG INTS sadness feel.
(I feel deep sadness.)
```

#### `la` - Attenuator (ATTEN)
**Function**: Announces a small degree of the following word ("slightly", "a little")
**Example**:
```
phialu la sulae nai.
water ATTEN warm be.
(The water is slightly warm.)
```

#### `pe` - Sufficiency (SUFF)
**Function**: Announces that the degree meets what the situation asks ("enough")
**Example**:
```
phialu pe sukaro nai.
water SUFF hot be.
(The water is hot enough.)
```
**Note**: `henoi` (ENOUGH) does the same work for a quantity; `pe` judges a degree. Negation gives the other half: `pe sukaro ma nai` is not hot enough. A `lila` clause before the sentence names what the degree suffices for: `lila mia whishe phialu pe sulae nai.` (the water is warm enough for me to swim).

#### `mi` - Excess (EXC)
**Function**: Announces that the degree passes what the situation can take ("too")
**Example**:
```
sulopa mi sukaro nai.
soup EXC hot be.
(The soup is too hot.)
```
**Note**: `ru` says only that a degree is high. `mi` says it has gone past what the purpose allows. A `lila` clause before the sentence names that purpose: `lila mia sulopa milau sulopa mi sukaro nai.` (the soup is too hot for me to drink).

### Comparison

#### `mo` - Comparative Marker (CMPR)
**Function**: Announces comparative degree ("more")
**Example**:
```
thepalu sheo shelira mo mioru nai.
garden THAN forest CMPR beautiful be.
(The garden is more beautiful than the forest.)
```
**Note**: With a countable noun `mo` compares amount instead of degree:
```
mia seu thia mo thena loa.
1SG DAT 2SG CMPR thing give.
(I give you more.)
```

#### `mo ko` - Superlative Marker (SUPL)
**Function**: Announces superlative degree ("most")
**Example**:
```
ha thepalu mo ko mioru nai.
PROX garden CMPR FOC beautiful be.
(This garden is the most beautiful.)
```

### Deixis (Demonstratives)

#### `ha` - Proximal Demonstrative (PROX)
**Function**: Announces proximity ("this/these")
**Example**:
```
ha melu.
PROX friend.
(this friend)
```

#### `ra` - Distal Demonstrative (DIST)
**Function**: Announces distance ("that/those")
**Example**:
```
ra melu.
DIST friend.
(that friend)
```

**Standing alone**: with no noun after them, `ha` and `ra` are this and that in any noun position (`ha na mia lea kupela nai.`, this is my secret), `lo` makes the plural (`lo ha`, these), and before `nai` they are here and there (`mia ha nai.`, I am here). They are not the device for telling two people apart; that is `hia` (canon: *Predicative deictics*, *`ha` and `ra` stand alone as this and that*, *Lone `ha` and `ra` are not the device for two persons*).

Both also stand alone, with no noun after them: `ha` (this), `ra` (that), and with `lo` the plurals `lo ha` (these) and `lo ra` (those).

### Proper Name Marker

#### `ne` - Proper Name (NAME)
**Function**: Announces that the following atom is a proper designation, not ordinary vocabulary
**Position**: Before the name atom (and before any honorific). A describer stands before `ne`, as before any noun: `thiku ne tupiwha` (little tupiwha)
**Example**:
```
ne keruko shua.
NAME keruko come.
(keruko comes.)
```
```
ne samira shua.
NAME samira come.
(samira comes.)
```
**Note**: The atom may be a listed content word or a productive Phi-form onym absent from the current lexicon. A productive onym is one lowercase token with two, three, or four legal Phi syllables and no duplicated syllable with an onset; it is a name only under `ne` and gains no lexicon meaning. If the form matches a current lexicon entry, that entry must be a content word. Forms absent from the current lexicon follow the ordinary onym charter without a retirement or migration check. Formal and neutral speech keep `ne` at every mention. Conversational speech may omit it only after the referent is established and while reference remains unambiguous. An honorific announces a name as `ne` does and may stand without it in any register (`kona ni moli.`, dear Moli). The marker applies to all proper designations, not only people. A preferred name with five or more syllables, multiple tokens, a non-Phi shape, or dependence on another script has no Phi form unless its bearer or naming community accepts a valid onym; without one it is quoted with `she … sho` before a noun (`she Zhang Wei sho miona`). Validate a proposed form with `python3 scripts/validate_examples.py name FORM`.

### Honorifics

These particles announce the speaker's social relationship to the person being named, appearing **before the name** and after `ne` when present.

#### `sa` - Respect Honorific (HON.RESPECT)
**Function**: Announces respect for a mentor, elder, or person of authority
**Example**:
```
ne sa sulae.
NAME HON.RESPECT sulae.
(honored sulae)
```

#### `ni` - Intimacy Honorific (HON.INTIM)
**Function**: Announces intimacy with a close friend or family member
**Example**:
```
ne ni moli.
NAME HON.INTIM moli.
(dear moli)
```

#### `le` - Role Honorific (HON.ROLE)
**Function**: Announces respect for a community role or function
**Example**:
```
ne le siora.
NAME HON.ROLE siora.
(respected siora [in their role])
```

---

## Interrogative Pronouns

While not technically particles, these function words mark the one piece of information being sought. Most occupy the answer's ordinary phrase position. `misa` has the fixed reason position described below.

- **`sua`** (who) - announces inquiry about a person
- **`hina`** (what) - announces inquiry about a thing or action
- **`wheno`** (when) - announces inquiry about time
- **`kua`** (where) - announces inquiry about place
- **`misa`** (why) - announces inquiry about reason
- **`thela`** (how) - announces inquiry about manner
- **`ria`** (how many) - announces inquiry about quantity

Each content-question clause contains one interrogative. A second unknown belongs in a coordinated question clause or a new sentence.

`misa` follows an explicit subject and comes before every other adjunct or argument, any complement frame, the Slot 1 stack, and the predicate. When the subject has already been established and drops, `misa` begins the remaining clause.

**Examples**:
```
sua lothea shelomu.
who love understand.
(Who understands love?)

mia hina shelomu.
1SG what understand.
(What do I understand?)

thia wheno whepu.
2SG when go.
(When do you leave?)
```

---

## Discourse Adverbs

These announce how the current sentence relates to prior discourse. They appear **after any Slot 0 particle but before the subject**. All seven begin with a fricative digraph: the breath a speaker takes before redirecting the conversation.

**Position**: `[Slot 0] [Discourse Adverb] [Subject]...`

- **`thelao`** - therefore, for this reason (causal connection)
- **`whekai`** - however, on the other hand (contrastive connection)
- **`sheno`** - in addition, furthermore (additive connection)
- **`phisu`** - for example, for instance (illustrative connection)
- **`shorela`** - in other words, put another way (rephrasing)
- **`shekoi`** - specifically, in particular (specification)
- **`shelao`** - in summary, in short (summarizing)

**Example**:
```
mia lothea shelomu. whekai shia ma shelomu.
1SG love understand. CONTR 3SG NEG understand.
(I understand love. However, they do not understand.)
```

---

## Coordinating Conjunctions

These announce relationships between equal elements (words, phrases, or clauses).

- **`nela`** - and (basic coordination)
- **`thona`** - but (adversative coordination)
- **`sola`** - or (alternative coordination)

**Examples**:
```
mia shea nela sila lothea.
1SG peace COORD community love.
(I love peace and community.)

re thia theo sola sheluo.
Q 2SG read DISJ listen.
(Do you read or listen?)
```

---

## Special Pronouns

### `miso` - Reflexive Pronoun (REFL)
**Function**: Announces that the action refers back to the subject
**Example**:
```
mia miso nila.
1SG REFL see.
(I see myself.)
```
Beside the object position it stands after a preposition (`shia neo miso to nila.`, they looked in front of themself) and before a noun as its owner (`shia miso lea whomu to nila.`, they saw their own home). It never supplies the subject.

### `riso` - Reciprocal Pronoun (RECP)
**Function**: Announces mutual action between plural subjects
**Example**:
```
lo mia riso lothea.
PL 1SG RECP love.
(We love each other.)
```
It also stands after a preposition (`lo miona lue riso to shonela.`, the people learned from each other) and as owner before the whole phrase it owns (`riso lea lo remo`, each other's thoughts). The subject must already be plural, by `lo`, a numeral, or coordination.

### `hia` - The Other One (3ALT)
**Function**: Names the third person or thing who is not the subject at hand
**Example**:
```
phao lopia to nila. hia to hola.
parent child PST see. 3ALT PST laugh.
(The parent saw the child. The child laughed.)
```
Inside a clause with a third-person subject it is someone other than that subject, where `miso` would be the subject again: `shia hia lea whomu to nila.` (They saw the other one's home.) As a subject, or as the possessor inside the subject phrase, it is someone other than the subject of the sentence before, and the same holds in a dependent clause that stands before its main clause. As the subject of an embedded clause it is someone other than the subject of the clause around it: `ne sulae tha hia to whepu tho to haolu.` (Sulae said that the other one had left.)

It is never required. `shia` stays the unmarked word and leans on context, and `hia` is said when a listener could take `shia` for the wrong one. Once `hia` has been a subject, an unsaid subject or the next `shia` goes on with that one. It tells two apart: with a third in the scene, or where the subject at hand is not a third person, a name does the work. It takes `lo` for the plural and marks neither gender nor animacy (canon: *`hia` is the other one*, *When `hia` is said*).

---

## Summary: Particle Slot Quick Reference

| Slot | Function | Examples |
|------|----------|----------|
| **0** | Sentence frame | `re`, `no`, `lu`, `lu he`, `su`, `pi` |
| **1** | Verb phrase (Tense > Aspect > Voice > Evid > Modal > Neg) | `te`, `to`, `so`, `ki`, `hu`, `pa`, `tu`, `ro`, `se`, `hi`, `ke`, `ti`, `ho`, `po`, `ku`, `ka`, `ma` |
| **2** | Word-level | `na`, `si`, `lo`, `nu`, `ko`, `mo`, `ha`, `ra`, `ne`, `sa`, `ni`, `le`, `ru`, `la`, `pe`, `mi`, `me`, `li` |

**Note**: Complementizers (`whu`, `sha`/`sho`, `she`/`sho`, `tha`/`tho`, `phe`/`pho`) and vocative (`kona`) are not particles—see `complementizer_reference.md`.

---

**Related Documentation:**
- Grammar reference index: `documents/grammar/README.md`
- The three-slot system: `manual/part4_grammar/ch09_particle_system/`
- Main instructions: `project/development_protocol.md`
