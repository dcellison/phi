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
| sileta kenua whireo moenu lo sherewha: A Solarpunk Manifesto | [solarpunk_manifesto.md](../../texts/solarpunk_manifesto.md) | Certified | D106; [PR #694](https://github.com/dcellison/phi/pull/694); 38 units |
| nitho howheli nela sileta — The North Wind and the Sun | [north_wind_and_sun.md](../../texts/north_wind_and_sun.md) | Certified | D127; [PR #725](https://github.com/dcellison/phi/pull/725); 17 units |
| theula miona — Article 1 of the Universal Declaration of Human Rights | [human_rights_article_one.md](../../texts/human_rights_article_one.md) | Certified | D108; [PR #697](https://github.com/dcellison/phi/pull/697); 2 units |
| ta haluma — The Babel Text | [babel_text.md](../../texts/babel_text.md) | Certified | D109; [PR #698](https://github.com/dcellison/phi/pull/698); 9 units |
| mophira nela lo kalora — Schleicher's Fable | [schleicher_fable.md](../../texts/schleicher_fable.md) | Certified | D107; [PR #696](https://github.com/dcellison/phi/pull/696); 4 units |
| thiku miona lue silero — Selections from The Little Prince | [little_prince_excerpts.md](../../texts/little_prince_excerpts.md) | Certified | D110; [PR #699](https://github.com/dcellison/phi/pull/699); 5 units |
| whuloe whetha tupiwha — The Velveteen Rabbit | [velveteen_rabbit.md](../../texts/velveteen_rabbit.md) | Certified | D127; [PR #725](https://github.com/dcellison/phi/pull/725); 426 units |
| keiro — Selections from the Tao Te Ching | [tao_te_ching.md](../../texts/tao_te_ching.md) | Pending | Awaiting D102 certification. |
| nulo sano korua — The Heart Sutra | [heart_sutra.md](../../texts/heart_sutra.md) | Pending | Awaiting D102 certification. |

## phewho phelui — Kahlil Gibran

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

D105 certified this document in [PR #693](https://github.com/dcellison/phi/pull/693) on 2026-08-02. The freeze contains 36 aligned Phi units, and its `fausboll` citations reconstruct 1,615 normalized source characters exactly. Three affected units were discarded after the first anonymous derivation exposed source-side problems, then derived again in fresh source-blind contexts after repair. D146 on 2026-12-07 renamed 3 word forms that occur in this text (`sorai` to `sorame`, `thero` to `therona`, `thoru` to `thoruna`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 3 words took a chosen form (`wei` to `seu`, `wea` to `tiu`, `waeli` to `whaene`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D156 on 2026-12-09 changed the gloss of 2 words that occur in this text so that the gloss agrees with the word's part of speech (`siora` from joy to glad, `thowhia` from born to be-born). Only gloss labels on the gloss lines changed: the Phi digest is untouched, the aligned digest was frozen again, and the English stands as derived. D169 on 2026-12-09 renamed 1 word form that occurs in this text (`pukea` to `tanure`), because the old forms opened on an English word the maintainer did not want in the language. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
6d349c7862015b118d2bbe2ebaf99a93e3d70484e5fdabdc388ed24178897d2f
```

Published aligned-layer SHA-256:

```text
dfa6f19dfd9c69f922d98bd9817528a9fcd609213683d84977674488d0cb3d3c
```

### sileta kenua whireo moenu lo sherewha: A Solarpunk Manifesto

D106 certified this document in [PR #694](https://github.com/dcellison/phi/pull/694) on 2026-08-02. The freeze contains 38 aligned Phi units, and its `solarpunk` citations reconstruct 4,538 normalized source characters exactly. Anonymous derivation audits exposed source-side faults; every affected unit was repaired before the final freeze and derived again, with further source-blind passes replacing grouping and naturalness failures. D146 on 2026-12-07 renamed 10 word forms that occur in this text (`keru` to `kerui`, `kolua` to `kolame`, `lunai` to `lunale`, `naweri` to `rilano`, `pharomu` to `sulema`, `phenui` to `phenima`, `phiro` to `phirole`, `sena` to `senami`, `sheru` to `sheramu`, `wiroa` to `whirona`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D148 on 2026-12-09 renamed 2 more word forms that occur in this text (`phena` to `phenale`, `thei` to `tae`), again a rename only, and both digests were frozen again on the same terms. D152 on 2026-12-09 moved the question opener from `pha` to `phe`, which occurs in this text. The change is again a rename only, and both digests were frozen again on the same terms. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 8 words took a chosen form (`heloa` to `helone`, `woe` to `heu`, `we` to `me`, `wi` to `ri`, `wiso` to `riso`, `wei` to `seu`, `wea` to `tiu`, `welira` to `whenae`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D156 on 2026-12-09 changed the gloss of 1 word that occurs in this text so that the gloss agrees with the word's part of speech (`reo` from meaning to mean). Only gloss labels on the gloss lines changed: the Phi digest is untouched, the aligned digest was frozen again, and the English stands as derived. D169 on 2026-12-09 renamed 2 word forms that occur in this text (`pukea` to `tanure`, `pukeri` to `harue`), because the old forms opened on an English word the maintainer did not want in the language. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
257b86bd5f7e645c37086be2cd4bd7c6ef544b0f362447d8514d4ed277e214ce
```

Published aligned-layer SHA-256:

```text
725becb361391c130c18acee53cb92d36826029b6c481ca6a104f5ddf5720d30
```

### nitho howheli nela sileta — The North Wind and the Sun

D127 certified this document in [PR #725](https://github.com/dcellison/phi/pull/725) on 2026-11-24. The freeze contains 17 aligned Phi units, and its `aesop` citations reconstruct 1,172 normalized source characters exactly. Two lines rejected during assembly were derived again from anonymous Phi units in a second source-blind context. D103 first certified this text in PR #691 on 2026-08-02. The present record follows one unit, in which `pheo` over a bare `ha` gave way to plain narrative order; a fresh anonymous context derived that unit again and a second one checked it. The other sixteen units are unchanged. D146 on 2026-12-07 renamed 2 word forms that occur in this text (`keru` to `kerui`, `thero` to `therona`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D148 on 2026-12-09 renamed 1 more word form that occurs in this text (`phena` to `phenale`), again a rename only, and both digests were frozen again on the same terms. D152 on 2026-12-09 moved the question opener from `pha` to `phe`, which occurs in this text. The change is again a rename only, and both digests were frozen again on the same terms. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 1 word took a chosen form (`wea` to `tiu`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D169 on 2026-12-09 renamed 1 word form that occurs in this text (`puko` to `tusoe`), because the old forms opened on an English word the maintainer did not want in the language. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
0a19fecefd1dcf7933cb9b2742fe32844979e2010b766f58ad5a506fdbe7b52f
```

Published aligned-layer SHA-256:

```text
533a0aa5f24962685ea4d62d45f2f491b1d19f8c70867c78a418e8efb0c4f058
```

### theula miona — Article 1 of the Universal Declaration of Human Rights

D108 certified this document in [PR #697](https://github.com/dcellison/phi/pull/697) on 2026-08-03. The freeze contains 2 aligned Phi units, and its `udhr` citations reconstruct 170 normalized source characters exactly. The first anonymous reading exposed a manner phrase that could attach to either action or obligation-holding. That unit was discarded, repaired with an explicit requirement frame, and derived again in fresh source-blind contexts. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 2 words took a chosen form (`wiso` to `riso`, `wei` to `seu`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D156 on 2026-12-09 changed the gloss of 1 word that occurs in this text so that the gloss agrees with the word's part of speech (`thowhia` from born to be-born). Only gloss labels on the gloss lines changed: the Phi digest is untouched, the aligned digest was frozen again, and the English stands as derived.

Frozen Phi SHA-256:

```text
4bb02ce641dfce845b47cd0e735acc1bede853f3aaed60a09f0d5a1238a09a30
```

Published aligned-layer SHA-256:

```text
d456013236d0658c093364e11ddbb742c0fd64397d2b6b131259819c65d94183
```

### ta haluma — The Babel Text

D109 certified this document in [PR #698](https://github.com/dcellison/phi/pull/698) on 2026-08-03. The freeze contains 9 aligned Phi units, and its `kjv` citations reconstruct 1,191 normalized source characters exactly. The source-only pass replaced an anatomical face metaphor. The first anonymous audit then exposed ambiguous relative roles; those Phi units were rebuilt without relative gaps and derived again, while audited readings and a one-unit retry restored every occurrence of surface in English. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 2 words took a chosen form (`wiso` to `riso`, `wei` to `seu`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived.

Frozen Phi SHA-256:

```text
9624498115384787e37ecd755634b08525466c3c0f79ec730ca00bc4a56b54d0
```

Published aligned-layer SHA-256:

```text
4894cabe470ef85f02293df1192a2dc87f230116cf54b7bf91e3ccb9dff15207
```

### mophira nela lo kalora — Schleicher's Fable

D107 certified this document in [PR #696](https://github.com/dcellison/phi/pull/696) on 2026-08-03. The freeze contains 4 aligned Phi units, and its `schleicher-en` citations reconstruct 703 normalized source characters exactly. The first anonymous derivation exposed ambiguous horse identity; that unit was repaired and derived again in fresh source-blind contexts while the other three retained their checked outputs under unchanged hashes. D146 on 2026-12-07 renamed 1 word form that occurs in this text (`kolua` to `kolame`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 3 words took a chosen form (`wi` to `ri`, `wei` to `seu`, `wea` to `tiu`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived.

Frozen Phi SHA-256:

```text
2cbd18740494cdde162bbc75b3eb842c727cd03ea2d37b30a8cf8c053b3b0d13
```

Published aligned-layer SHA-256:

```text
cc5320b57089305f7ba4aed1a170fd77e44a62c51db0a8e636037577230f4d44
```

### thiku miona lue silero — Selections from The Little Prince

D110 certified this document in [PR #699](https://github.com/dcellison/phi/pull/699) on 2026-08-03. The freeze contains 5 aligned Phi units, and its `woods` citations reconstruct 238 normalized source characters exactly. The source-only pass repairs subject and adjunct order and makes simplicity an explicit predication. A fresh anonymous context derives all five units, and an independent reader confirms the deterministic responsibility sample without exposing a source-side fault. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 1 word took a chosen form (`wei` to `seu`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived.

Frozen Phi SHA-256:

```text
638433ebd174d5e31c57fcf7c9fb593d9eae6862693764a72c82ee0263e2c6e5
```

Published aligned-layer SHA-256:

```text
87a7810733a1dd8bea98c8459e02c3f53d612de2fb06f737d58de0efe90ed898
```

### whuloe whetha tupiwha — The Velveteen Rabbit

D127 certified this document in [PR #725](https://github.com/dcellison/phi/pull/725) on 2026-11-24. The freeze contains 426 aligned Phi units, and its `williams` citations reconstruct 20,296 normalized source characters exactly. D111 first certified this text in PR #700 on 2026-08-03 from a complete fresh derivation with targeted repairs, and D124 recertified it in PR #723 after a five-unit repair of `pheo` over the bare noun `thena`. The present record follows six further units: `pheo` over a meal noun and `phoe` over a bare demonstrative become clauses, and four neighbouring units that source-blind readers had doubted are repaired. The affected glosses and English were discarded, fresh anonymous contexts derived and independently checked every repaired unit, and one unit took a second repair and a second fresh derivation. The other 415 units are unchanged since D111. D146 on 2026-12-07 renamed 10 word forms that occur in this text (`keru` to `kerui`, `kolua` to `kolame`, `molu` to `molune`, `nuora` to `nuore`, `phero` to `pheroni`, `seru` to `seruni`, `sheru` to `sheramu`, `sorui` to `sorule`, `thero` to `therona`, `thoru` to `thoruna`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D148 on 2026-12-09 renamed 2 more word forms that occur in this text (`phena` to `phenale`, `thei` to `tae`), again a rename only, and both digests were frozen again on the same terms. D152 on 2026-12-09 moved the question opener from `pha` to `phe`, which occurs in this text. The change is again a rename only, and both digests were frozen again on the same terms. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 10 words took a chosen form (`we` to `me`, `wo` to `mi`, `wa` to `re`, `wi` to `ri`, `wei` to `seu`, `wea` to `tiu`, `wile` to `whilie`, `whilo` to `whilume`, `wira` to `whinone`, `wirae` to `whireme`). The English follows the respelled names (Tupiwha, Whoru). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D156 on 2026-12-09 changed the gloss of 2 words that occur in this text so that the gloss agrees with the word's part of speech (`reo` from meaning to mean, `siora` from joy to glad). Only gloss labels on the gloss lines changed: the Phi digest is untouched, the aligned digest was frozen again, and the English stands as derived. D161 on 2026-12-09 retired `puro` (strength), which canon's quality-noun rule already gives from `kema` (strong). Unit 41 had `roe puro to phoa` and now has `roe kema to phoa`. That sentence's gloss and English were discarded and derived again by a fresh source-blind reader from a unit-scoped packet ("they acted with strength"); the unit's other two sentences and every other unit stand as certified. Both digests were frozen again. D169 on 2026-12-09 renamed 1 word form that occurs in this text (`pukate` to `hamure`), because the old forms opened on an English word the maintainer did not want in the language. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D183 on 2026-12-10 renamed 3 word forms that occur in this text (`theala` to `theare`, `kathoru` to `kathone`, `tiso` to `tisole`), because each stood one sound from a word close to it in meaning. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D191 on 2026-12-10 renamed 2 word forms that occur in this text (`pelori` to `pelare`, `shero` to `sherome`), to separate crowded forms by the maintainer's choice. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
be8ad3413989cbd27f50027e00b73da75104b54da087a87b9d5b969d1d2f63f5
```

Published aligned-layer SHA-256:

```text
9612a406d3cc56ddc1b0b7d788228304c2447463932a358746bd9fa9d6237bf4
```

### lothea — On Love

D112 certified this document in [PR #701](https://github.com/dcellison/phi/pull/701) on 2026-08-03. The freeze contains 33 aligned Phi units, and its `gibran` citations reconstruct 2,403 normalized source characters exactly. A fresh anonymous context derives the complete frozen stream. Independent comparison finds two English-layer disagreements and four Phi attachment ambiguities; the affected layers are discarded, the Phi is repaired, and fresh source-blind contexts derive and audit the revised units before publication. D146 on 2026-12-07 renamed 4 word forms that occur in this text (`nira` to `nirame`, `thero` to `therona`, `thorai` to `thoreni`, `whola` to `wholeo`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 6 words took a chosen form (`we` to `me`, `wo` to `mi`, `nowae` to `nowhane`, `wi` to `ri`, `wei` to `seu`, `whilo` to `whilume`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D156 on 2026-12-09 changed the gloss of 1 word that occurs in this text so that the gloss agrees with the word's part of speech (`siora` from joy to glad). Only gloss labels on the gloss lines changed: the Phi digest is untouched, the aligned digest was frozen again, and the English stands as derived. D166 on 2026-12-09 removed the suffix `.N` from seven glosses on five gloss lines (`gather`, `flexible`, `choose`, `glad` twice, `bless`, `appreciate`), since canon's gloss-line rule gives a word its bare gloss even in a rule-derived reading. Only gloss labels changed: the Phi digest is untouched, the aligned digest was frozen again, and the English stands as derived. D169 on 2026-12-09 renamed 2 word forms that occur in this text (`pukeri` to `harue`, `pukate` to `hamure`), because the old forms opened on an English word the maintainer did not want in the language. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D183 on 2026-12-10 renamed 1 word form that occurs in this text (`tiso` to `tisole`), because each stood one sound from a word close to it in meaning. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D191 on 2026-12-10 renamed 2 word forms that occur in this text (`phelo` to `phelole`, `shero` to `sherome`), to separate crowded forms by the maintainer's choice. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
7180c0f11459ce490238acf4d81b840f042f11892291e30d265110ed57507556
```

Published aligned-layer SHA-256:

```text
a132ab2c6ef2c0fbf33e862595a517b8328945875856089eeb47f3df752eab3c
```

### phomila — On Children

D113 certified this document in [PR #702](https://github.com/dcellison/phi/pull/702) on 2026-08-04. The freeze contains 18 aligned Phi units, and its `gibran` citations reconstruct 980 normalized source characters exactly. A fresh anonymous context derives the complete frozen stream. Independent source-blind review exposes participant, possession, attachment, and purpose problems; the affected English is discarded, the Phi is repaired, and fresh unit-scoped contexts derive and audit each revised unit before publication. D146 on 2026-12-07 renamed 1 word form that occurs in this text (`nira` to `nirame`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 4 words took a chosen form (`we` to `me`, `wi` to `ri`, `wei` to `seu`, `wea` to `tiu`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D156 on 2026-12-09 changed the gloss of 1 word that occurs in this text so that the gloss agrees with the word's part of speech (`siora` from joy to glad). Only gloss labels on the gloss lines changed: the Phi digest is untouched, the aligned digest was frozen again, and the English stands as derived. D161 on 2026-12-09 retired `puro` (strength), which canon's quality-noun rule already gives from `kema` (strong). Unit 16 had `ha miona puro` and now has `ha miona kema`. The unit's gloss and English were discarded and derived again by a fresh source-blind reader from a unit-scoped packet. The reader took `ha miona kema` as this person's strength and noted a second division in which `kema` would modify the pronoun after it; nothing in the grammar lets an adjective modify a pronoun, so the first reading stands. Both digests were frozen again. D183 on 2026-12-10 renamed 1 word form that occurs in this text (`tiso` to `tisole`), because each stood one sound from a word close to it in meaning. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
838f7d563d3ec7ae1f631d5239279544040cd66a3d23c256c08d12f8b1d15f40
```

Published aligned-layer SHA-256:

```text
2ee3915d776131c2cfc78e9df30e6366979d2345c140f6e5f9ceb59a6ce8b5aa
```

### loa — On Giving

D119 certified this document in [PR #714](https://github.com/dcellison/phi/pull/714) on 2026-08-06. The freeze contains 32 aligned Phi units, and its `gibran` citations reconstruct 2,746 normalized source characters exactly. A complete anonymous derivation and independent risk audit exposed participant, possession, relative-role, and attachment faults. Every affected English layer was discarded before its Phi unit changed; fresh unit-scoped contexts then derived and checked each repair while unchanged unit hashes retained their settled readings. D146 on 2026-12-07 renamed 3 word forms that occur in this text (`molu` to `molune`, `naweri` to `rilano`, `thoru` to `thoruna`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D152 on 2026-12-09 moved the question opener from `pha` to `phe`, which occurs in this text. The change is again a rename only, and both digests were frozen again on the same terms. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 5 words took a chosen form (`we` to `me`, `wo` to `mi`, `wa` to `re`, `wei` to `seu`, `wea` to `tiu`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D156 on 2026-12-09 changed the gloss of 1 word that occurs in this text so that the gloss agrees with the word's part of speech (`siora` from joy to glad). Only gloss labels on the gloss lines changed: the Phi digest is untouched, the aligned digest was frozen again, and the English stands as derived. D183 on 2026-12-10 renamed 1 word form that occurs in this text (`thesua` to `thesue`), because each stood one sound from a word close to it in meaning. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D191 on 2026-12-10 renamed 2 word forms that occur in this text (`kelo` to `kelono`, `shero` to `sherome`), to separate crowded forms by the maintainer's choice. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
c79d72129b2cffe3b65ec7e6f1b7deb97fd4ed992c47f46fa15789193996d691
```

Published aligned-layer SHA-256:

```text
004cce5f8dccf26b946e7849a613b010c181fe149c810a034af389dac2fc23f1
```

### nophi lue mawha lokue — News from Nowhere, ch. 1: Discussion and Bed

D129 certified this document in [PR #727](https://github.com/dcellison/phi/pull/727) on 2026-11-24. The freeze contains 77 aligned Phi units, and its `morris` citations reconstruct 5,214 normalized source characters exactly. The source-to-Phi pass read all 77 units against Morris and repaired 30 under the rulings of D126 and D128: subject-first adjunct order, tense in dependent clauses, `miso` as possessor, past narration that had lost its `to`, and manner inside the Slot 1 block. Three fresh anonymous contexts then derived the complete frozen stream in order, and a fourth checked the 26 units of the risk queue and sample. That check led to five further repairs, three of them in units the first pass had left alone, which a fifth and a sixth context derived and checked. D146 on 2026-12-07 renamed 4 word forms that occur in this text (`keru` to `kerui`, `sorui` to `sorule`, `themore` to `themone`, `thero` to `therona`). The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D148 on 2026-12-09 renamed 1 more word form that occurs in this text (`phena` to `phenale`), again a rename only, and both digests were frozen again on the same terms. D154 on 2026-12-09 removed plain `w` from the language: every `w` in this text is now `wh`, and 9 words took a chosen form (`we` to `me`, `nowae` to `nowhane`, `wi` to `ri`, `wiso` to `riso`, `wei` to `seu`, `wea` to `tiu`, `waeli` to `whaene`, `wemi` to `whemie`, `whoa` to `whoane`). The change is a respelling only: both digests were frozen again, and the glosses and the English meanings stand as derived. D183 on 2026-12-10 renamed 1 word form that occurs in this text (`tiso` to `tisole`), because each stood one sound from a word close to it in meaning. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived. D191 on 2026-12-10 renamed 1 word form that occurs in this text (`shero` to `sherome`), to separate crowded forms by the maintainer's choice. The change is a rename only: both digests were frozen again over the renamed Phi, and the glosses and English, which give meanings and not forms, stand as derived.

Frozen Phi SHA-256:

```text
bf0d66415bc0ffde5b279b2e3704f2a30381676dc1f1e8545a18f4cc525184f3
```

Published aligned-layer SHA-256:

```text
9e24d7bfe94ce8138974d82069a049f1a4a65bab848d6adb6654b2dc56bf22a7
```

## Maintaining the ledger

Run `python3 scripts/translation_process_status.py --write` after changing a status or adding a translation. Run `python3 scripts/translation_process_status.py --check` before publication. Changing certified Phi invalidates its English. CI will fail until the English has been derived again from a new anonymous packet and the new freeze has its own evidence.
