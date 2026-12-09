# Isolated translation certification

This ledger records which Phi translations have completed the isolated process. An earlier fidelity review does not count as certification. The machine-readable register is `project/translation_process_status.json`. The catalogue supplies the standalone works and Gibran selections, while the chapter files supply the present *News from Nowhere* sequence. CI rejects a missing row, an extra row, a stale report, or a certified work whose unit count or digest has changed.

A pending translation may still be accurate and carefully reviewed. Pending means only that its English was not demonstrably derived in a fresh source-blind context after the Phi was frozen. Originals and the Ring Verse refusal are outside this queue because they make a different promise to the reader.

[What certified means](../reference/translation_certification.md) gives the public account of the mark, including its limits. The complete working procedure is described in [How a Phi translation is made](../reference/translation_process.md).

## Current state

| State | Documents |
|---|---:|
| Certified | 12 |
| In progress | 0 |
| Pending | 8 |
| Total | 20 |

## Short works

Certified: 8 of 10.

| Document | File | State | Record |
|---|---|---|---|
| lothea thole — The Practice of Love | [metta_sutta.md](../../texts/metta_sutta.md) | Certified | D105; [PR #693](https://github.com/dcellison/phi/pull/693); 36 units |
| sileta kenua wireo moenu lo sherewa: A Solarpunk Manifesto | [solarpunk_manifesto.md](../../texts/solarpunk_manifesto.md) | Certified | D106; [PR #694](https://github.com/dcellison/phi/pull/694); 38 units |
| nitho howeli nela sileta — The North Wind and the Sun | [north_wind_and_sun.md](../../texts/north_wind_and_sun.md) | Certified | D127; [PR #725](https://github.com/dcellison/phi/pull/725); 17 units |
| theula miona — Article 1 of the Universal Declaration of Human Rights | [human_rights_article_one.md](../../texts/human_rights_article_one.md) | Certified | D108; [PR #697](https://github.com/dcellison/phi/pull/697); 2 units |
| ta haluma — The Babel Text | [babel_text.md](../../texts/babel_text.md) | Certified | D109; [PR #698](https://github.com/dcellison/phi/pull/698); 9 units |
| mophira nela lo kalora — Schleicher's Fable | [schleicher_fable.md](../../texts/schleicher_fable.md) | Certified | D107; [PR #696](https://github.com/dcellison/phi/pull/696); 4 units |
| thiku miona lue silero — Selections from The Little Prince | [little_prince_excerpts.md](../../texts/little_prince_excerpts.md) | Certified | D110; [PR #699](https://github.com/dcellison/phi/pull/699); 5 units |
| wuloe wetha tupiwa — The Velveteen Rabbit | [velveteen_rabbit.md](../../texts/velveteen_rabbit.md) | Certified | D127; [PR #725](https://github.com/dcellison/phi/pull/725); 426 units |
| keiro — Selections from the Tao Te Ching | [tao_te_ching.md](../../texts/tao_te_ching.md) | Pending | Awaiting D102 certification. |
| nulo sano korua — The Heart Sutra | [heart_sutra.md](../../texts/heart_sutra.md) | Pending | Awaiting D102 certification. |

## phewo phelui — Kahlil Gibran

Certified: 3 of 4.

| Document | File | State | Record |
|---|---|---|---|
| lothea — On Love | [on_love.md](../../texts/gibran/on_love.md) | Certified | D112; [PR #701](https://github.com/dcellison/phi/pull/701); 33 units |
| phomila — On Children | [on_children.md](../../texts/gibran/on_children.md) | Certified | D113; [PR #702](https://github.com/dcellison/phi/pull/702); 18 units |
| loa — On Giving | [on_giving.md](../../texts/gibran/on_giving.md) | Certified | D119; [PR #714](https://github.com/dcellison/phi/pull/714); 32 units |
| riola — On Work | [on_work.md](../../texts/gibran/on_work.md) | Pending | Awaiting D102 certification. |

## nophi lue mawha lokue — News from Nowhere

Certified: 1 of 6.

| Document | File | State | Record |
|---|---|---|---|
| nophi lue mawha lokue — News from Nowhere, ch. 1: Discussion and Bed | [chapter_01.md](../../texts/news_from_nowhere/chapter_01.md) | Certified | D129; [PR #727](https://github.com/dcellison/phi/pull/727); 77 units |
| nophi lue mawha lokue — News from Nowhere, ch. 2: A Morning Bath | [chapter_02.md](../../texts/news_from_nowhere/chapter_02.md) | Pending | Awaiting D102 certification. |
| nophi lue mawha lokue — News from Nowhere, ch. 3: The Guest House and Breakfast Therein | [chapter_03.md](../../texts/news_from_nowhere/chapter_03.md) | Pending | Awaiting D102 certification. |
| nophi lue mawha lokue — News from Nowhere, ch. 4: A Market by the Way | [chapter_04.md](../../texts/news_from_nowhere/chapter_04.md) | Pending | Awaiting D102 certification. |
| nophi lue mawha lokue — News from Nowhere, ch. 5: Children on the Road | [chapter_05.md](../../texts/news_from_nowhere/chapter_05.md) | Pending | Awaiting D102 certification. |
| nophi lue mawha lokue — News from Nowhere, ch. 6: A Little Shopping | [chapter_06.md](../../texts/news_from_nowhere/chapter_06.md) | Pending | Awaiting D102 certification. |

## Certification records

### lothea thole — The Practice of Love

D105 certified this document in [PR #693](https://github.com/dcellison/phi/pull/693) on 2026-08-02. The freeze contains 36 aligned Phi units, and its `fausboll` citations reconstruct 1,615 normalized source characters exactly. Three affected units were discarded after the first anonymous derivation exposed source-side problems, then derived again in fresh source-blind contexts after repair. D146 on 2026-12-07 renamed 3 word forms that occur in this text (`sorai` to `sorame`, `thero` to `therona`, `thoru` to `thoruna`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
3e7f5dbf0f0797262298a42ef97843e10508f05c6581699800d4ad2ed95123b7
```

Published aligned-layer SHA-256:

```text
fa7b83570ddbcfcd79fabb88b57af2ed86e5ed8228bbcb67374305bfeec2f5ce
```

### sileta kenua wireo moenu lo sherewa: A Solarpunk Manifesto

D106 certified this document in [PR #694](https://github.com/dcellison/phi/pull/694) on 2026-08-02. The freeze contains 38 aligned Phi units, and its `solarpunk` citations reconstruct 4,538 normalized source characters exactly. Anonymous derivation audits exposed source-side faults; every affected unit was repaired before the final freeze and derived again, with further source-blind passes replacing grouping and naturalness failures. D146 on 2026-12-07 renamed 10 word forms that occur in this text (`keru` to `kerui`, `kolua` to `kolame`, `lunai` to `lunale`, `naweri` to `rilano`, `pharomu` to `sulema`, `phenui` to `phenima`, `phiro` to `phirole`, `sena` to `senami`, `sheru` to `sheramu`, `wiroa` to `wirona`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D148 on 2026-12-09 renamed 2 more word forms that occur in this text (`phena` to `phenale`, `thei` to `tae`), again a rename only, and both digests were frozen again on the same terms. D152 on 2026-12-09 moved the question opener from `pha` to `phe`, which occurs in this text. The change is again a rename only, and both digests were frozen again on the same terms.

Frozen Phi SHA-256:

```text
c3039fa84b466aa93086a4ac3dc1024b32297140a916d40d93d61bb774c2d824
```

Published aligned-layer SHA-256:

```text
ddffcaf6bb61fce3bc7ee45b34d54ccbc845d20ef0308bd7499c7955c58fb2a6
```

### nitho howeli nela sileta — The North Wind and the Sun

D127 certified this document in [PR #725](https://github.com/dcellison/phi/pull/725) on 2026-11-24. The freeze contains 17 aligned Phi units, and its `aesop` citations reconstruct 1,172 normalized source characters exactly. Two lines rejected during assembly were derived again from anonymous Phi units in a second source-blind context. D103 first certified this text in PR #691 on 2026-08-02. The present record follows one unit, in which `pheo` over a bare `ha` gave way to plain narrative order; a fresh anonymous context derived that unit again and a second one checked it. The other sixteen units are unchanged. D146 on 2026-12-07 renamed 2 word forms that occur in this text (`keru` to `kerui`, `thero` to `therona`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D148 on 2026-12-09 renamed 1 more word form that occurs in this text (`phena` to `phenale`), again a rename only, and both digests were frozen again on the same terms. D152 on 2026-12-09 moved the question opener from `pha` to `phe`, which occurs in this text. The change is again a rename only, and both digests were frozen again on the same terms.

Frozen Phi SHA-256:

```text
b7ac71a950a863b0c35d9b64d13ea1536f37e0ba800b46502d434874ccb19bcc
```

Published aligned-layer SHA-256:

```text
a013528a088a2728ad4bd3b456617393ac61e52cb95a08d5587a610620d93a7b
```

### theula miona — Article 1 of the Universal Declaration of Human Rights

D108 certified this document in [PR #697](https://github.com/dcellison/phi/pull/697) on 2026-08-03. The freeze contains 2 aligned Phi units, and its `udhr` citations reconstruct 170 normalized source characters exactly. The first anonymous reading exposed a manner phrase that could attach to either action or obligation-holding. That unit was discarded, repaired with an explicit requirement frame, and derived again in fresh source-blind contexts.

Frozen Phi SHA-256:

```text
1fe727d7a07ead2ac96c2deb2a082f9356d3780c57326f1e9de5ea26bc831fa5
```

Published aligned-layer SHA-256:

```text
5ccab86290265f343c6d9a079f1341b5ad4244852abf3c8c9730dc6a6713e526
```

### ta haluma — The Babel Text

D109 certified this document in [PR #698](https://github.com/dcellison/phi/pull/698) on 2026-08-03. The freeze contains 9 aligned Phi units, and its `kjv` citations reconstruct 1,191 normalized source characters exactly. The source-only pass replaced an anatomical face metaphor. The first anonymous audit then exposed ambiguous relative roles; those Phi units were rebuilt without relative gaps and derived again, while audited readings and a one-unit retry restored every occurrence of surface in English.

Frozen Phi SHA-256:

```text
2cb3d2ccc6b5bb33a1860a6081e45842ee0911a6bfa40637e410185e859da136
```

Published aligned-layer SHA-256:

```text
1adff02c2612b076b0f538afff3adebdf9ca1609f092ccc9875b987770573e32
```

### mophira nela lo kalora — Schleicher's Fable

D107 certified this document in [PR #696](https://github.com/dcellison/phi/pull/696) on 2026-08-03. The freeze contains 4 aligned Phi units, and its `schleicher-en` citations reconstruct 703 normalized source characters exactly. The first anonymous derivation exposed ambiguous horse identity; that unit was repaired and derived again in fresh source-blind contexts while the other three retained their checked outputs under unchanged hashes. D146 on 2026-12-07 renamed 1 word form that occurs in this text (`kolua` to `kolame`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
54087f7e3902237ee72326ad1b77bb492952ed8239032ac2584f3cb554f94bb6
```

Published aligned-layer SHA-256:

```text
96446a0da6596ae94bbd149962864657ec71817308de2c3f216662b48a173838
```

### thiku miona lue silero — Selections from The Little Prince

D110 certified this document in [PR #699](https://github.com/dcellison/phi/pull/699) on 2026-08-03. The freeze contains 5 aligned Phi units, and its `woods` citations reconstruct 238 normalized source characters exactly. The source-only pass repairs subject and adjunct order and makes simplicity an explicit predication. A fresh anonymous context derives all five units, and an independent reader confirms the deterministic responsibility sample without exposing a source-side fault.

Frozen Phi SHA-256:

```text
0cd1f7cd946000b9d6c635a645e90141ada25dacb0443845a912d8470226e3d2
```

Published aligned-layer SHA-256:

```text
91de8f40cf7d5a34898320d9da7a747e70235699ec77b71ae65e1cc62ef07d96
```

### wuloe wetha tupiwa — The Velveteen Rabbit

D127 certified this document in [PR #725](https://github.com/dcellison/phi/pull/725) on 2026-11-24. The freeze contains 426 aligned Phi units, and its `williams` citations reconstruct 20,296 normalized source characters exactly. D111 first certified this text in PR #700 on 2026-08-03 from a complete fresh derivation with targeted repairs, and D124 recertified it in PR #723 after a five-unit repair of `pheo` over the bare noun `thena`. The present record follows six further units: `pheo` over a meal noun and `phoe` over a bare demonstrative become clauses, and four neighbouring units that source-blind readers had doubted are repaired. The affected glosses and English were discarded, fresh anonymous contexts derived and independently checked every repaired unit, and one unit took a second repair and a second fresh derivation. The other 415 units are unchanged since D111. D146 on 2026-12-07 renamed 10 word forms that occur in this text (`keru` to `kerui`, `kolua` to `kolame`, `molu` to `molune`, `nuora` to `nuore`, `phero` to `pheroni`, `seru` to `seruni`, `sheru` to `sheramu`, `sorui` to `sorule`, `thero` to `therona`, `thoru` to `thoruna`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D148 on 2026-12-09 renamed 2 more word forms that occur in this text (`phena` to `phenale`, `thei` to `tae`), again a rename only, and both digests were frozen again on the same terms. D152 on 2026-12-09 moved the question opener from `pha` to `phe`, which occurs in this text. The change is again a rename only, and both digests were frozen again on the same terms.

Frozen Phi SHA-256:

```text
0701d07cdb9c61eb8184e244e8158b32dbde3b9d5b5495c01ba782bcf40ee179
```

Published aligned-layer SHA-256:

```text
c590391d6e47cfd5db4e28ec332ca5f2d5ba48e7a171a500653bb42c5ccdf849
```

### lothea — On Love

D112 certified this document in [PR #701](https://github.com/dcellison/phi/pull/701) on 2026-08-03. The freeze contains 33 aligned Phi units, and its `gibran` citations reconstruct 2,403 normalized source characters exactly. A fresh anonymous context derives the complete frozen stream. Independent comparison finds two English-layer disagreements and four Phi attachment ambiguities; the affected layers are discarded, the Phi is repaired, and fresh source-blind contexts derive and audit the revised units before publication. D146 on 2026-12-07 renamed 4 word forms that occur in this text (`nira` to `nirame`, `thero` to `therona`, `thorai` to `thoreni`, `whola` to `wholeo`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
572e3b3ccca32bf4d9e819bdd7ea23337fa1c9b2d3a4b90f8087e1049e9ed05d
```

Published aligned-layer SHA-256:

```text
96c993df228d69a9c1c6b7204795db3cd6564d1e705f526256a8e3850ba244fb
```

### phomila — On Children

D113 certified this document in [PR #702](https://github.com/dcellison/phi/pull/702) on 2026-08-04. The freeze contains 18 aligned Phi units, and its `gibran` citations reconstruct 980 normalized source characters exactly. A fresh anonymous context derives the complete frozen stream. Independent source-blind review exposes participant, possession, attachment, and purpose problems; the affected English is discarded, the Phi is repaired, and fresh unit-scoped contexts derive and audit each revised unit before publication. D146 on 2026-12-07 renamed 1 word form that occurs in this text (`nira` to `nirame`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
a316ccb34043d3476e1c45b6f466119ad836c8f88bab85ceeede552c1aeabc4c
```

Published aligned-layer SHA-256:

```text
c86788c141c938f8353bb5feda9a3f996f0b07d0649af36b73b38b0ca2a8d4c6
```

### loa — On Giving

D119 certified this document in [PR #714](https://github.com/dcellison/phi/pull/714) on 2026-08-06. The freeze contains 32 aligned Phi units, and its `gibran` citations reconstruct 2,746 normalized source characters exactly. A complete anonymous derivation and independent risk audit exposed participant, possession, relative-role, and attachment faults. Every affected English layer was discarded before its Phi unit changed; fresh unit-scoped contexts then derived and checked each repair while unchanged unit hashes retained their settled readings. D146 on 2026-12-07 renamed 3 word forms that occur in this text (`molu` to `molune`, `naweri` to `rilano`, `thoru` to `thoruna`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D152 on 2026-12-09 moved the question opener from `pha` to `phe`, which occurs in this text. The change is again a rename only, and both digests were frozen again on the same terms.

Frozen Phi SHA-256:

```text
62667a8e28dc4b79a605db9dd519547f8f9a9e71891a625ad1eb2e4095ea5e20
```

Published aligned-layer SHA-256:

```text
5cba06ec2d97a239bc2eaf8853888b8a5c4506dd2ec8d170a89126f6e66eb57a
```

### nophi lue mawha lokue — News from Nowhere, ch. 1: Discussion and Bed

D129 certified this document in [PR #727](https://github.com/dcellison/phi/pull/727) on 2026-11-24. The freeze contains 77 aligned Phi units, and its `morris` citations reconstruct 5,214 normalized source characters exactly. The source-to-Phi pass read all 77 units against Morris and repaired 30 under the rulings of D126 and D128: subject-first adjunct order, tense in dependent clauses, `miso` as possessor, past narration that had lost its `to`, and manner inside the Slot 1 block. Three fresh anonymous contexts then derived the complete frozen stream in order, and a fourth checked the 26 units of the risk queue and sample. That check led to five further repairs, three of them in units the first pass had left alone, which a fifth and a sixth context derived and checked. D146 on 2026-12-07 renamed 4 word forms that occur in this text (`keru` to `kerui`, `sorui` to `sorule`, `themore` to `themone`, `thero` to `therona`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D148 on 2026-12-09 renamed 1 more word form that occurs in this text (`phena` to `phenale`), again a rename only, and both digests were frozen again on the same terms.

Frozen Phi SHA-256:

```text
c41b4b2366466164c6185ae2cd928a66286e09bb1318b4ce16b4837d5b2ce300
```

Published aligned-layer SHA-256:

```text
8753ba656c9ed5f189a662a547b273bb9f2665865f3a845e715375d6ffa922f6
```

## Maintaining the ledger

Run `python3 scripts/translation_process_status.py --write` after changing a status or adding a translation. Run `python3 scripts/translation_process_status.py --check` before publication. Changing certified Phi invalidates its English. CI will fail until the English has been derived again from a new anonymous packet and the new freeze has its own evidence.
