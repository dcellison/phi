# Repository workflow and utilities

Phi is maintained as repository source, generated views, and machine checks. A replacement model should work from the source layer and use the generators rather than patching rendered output.

## Repository map

| Path | Role |
|---|---|
| `vocabulary/` | Canonical lexicon JSON, executable schema, and semantic-domain catalogue. |
| `canon.md` | Authority order and settled language decisions. |
| `documents/grammar/` | Canonical grammar inventories for particles, complementizers, numerals, prepositions, and conversation practice. |
| `documents/reference/` | Current phonology, phonetics, compounds, taught patterns, language overview, and model voice. |
| `documents/design/` | Design rationale, including modifier-first syntax and the measurement refusal. |
| `documents/evaluation/` | Capability, corpus, vocabulary, peace-linguistic, and solo-evaluation records. |
| `documents/modules/` | Eight active vocabulary profiles and profile assessments. |
| `documents/validation/` | Committed baselines and migration evidence. |
| `manual/` | Complete teaching reference and generated Part VII views. |
| `primer/` | Graded reader and exercises. |
| `texts/` | Translation, refusal, original Phi, and Morris shelves, catalogued for the site. |
| `pamphlets/` | Focused teaching companions, also catalogued. |
| `book/` | Complete general-reader book, its public contents source, and consolidated bibliography. |
| `tengwar/` | Current Tengwar specification, renderer outlines, and source font. |
| `site/` | Maintained browser assets. No generated pages or data belong here. |
| `build/` | Ignored, disposable build products such as the site and SQLite lexicon. |
| `project/` | Operational protocol, decisions, publishing strategy, releases, and this handoff. |
| `scripts/` | Current validation, generation, audit, build, lookup, catalogue, and writing-system utilities; [`scripts/README.md`](../../scripts/README.md) is their maintained index. |
| `archive/` | Historical material only. Never use it to establish current Phi. |

[`documents/README.md`](../../documents/README.md), [`project/README.md`](../README.md), [`vocabulary/README.md`](../../vocabulary/README.md), [`book/README.md`](../../book/README.md), [`texts/README.md`](../../texts/README.md), and [`site/README.md`](../../site/README.md) give the local maps for their areas.

## Reader-facing roles

Several surfaces cover neighbouring ground, but they do different work. Preserve that division when revising one of them.

| Surface | Contract |
|---|---|
| `kia.md` | The lightest invitation into Phi. It should feel hospitable and concrete without carrying the short road's exacting load. |
| `short_road.md` | The compact serious route through the language's commitments, costs, and main mechanics. It may ask more attention than `kia.md`. |
| `primer/` | A graded first course built around use and exercises. |
| `manual/` | The complete teaching and reference authority beneath canon and the lexicon. Generated Part VII views belong here. |
| `pamphlets/` | Focused companions for one practice or feature. They are neither a miscellaneous document drawer nor the literary shelf. |
| `texts/` | Phi literature, with every work labelled as translation, refusal, original, or a chapter in the *News from Nowhere* translation project, and every applicable source witness preserved. |
| `book/` | Narrative nonfiction about Phi for a general reader, complete and published from cold open to close with a consolidated bibliography; its warmer chapter voice remains the register for revision, and the planning treatment is archived. |

## Worktree discipline

The repository may contain unrelated user changes. Never reset, revert, delete, stage, or reformat work you did not create. Read overlapping changes and work with them. Leave unrelated files out of the commit and PR.

The customary GitHub remote is `origin`, currently `git@github.com:dcellison/phi.git`. Use it for fetches, feature-branch pushes, PRs, and post-merge deletion. Other configured remotes are outside the routine PR workflow and should be left alone unless Daniel asks for them.

At the beginning of an effort:

```bash
git status --short --branch
git fetch origin --prune
git switch main
git pull --ff-only origin main
git status --short --branch
git switch -c descriptive_feature_branch
```

Do not commit to `main`. Use lowercase snake_case for self-generated filenames except the repository's established `README.md`, `CLAUDE.md`, and licence names.

Use `rg` and `rg --files` for searching. Search retired or replaced forms explicitly across active directories because the documentation validator cannot reliably identify every single italicized token.

## Python environment

CI uses Python 3.12 and installs the pinned dependency set:

```bash
python3 -m pip install --requirement project/requirements.txt
```

Local runs on the Mac mini may use a newer Python. A local pass does not replace GitHub's Python 3.12 check.

## Main validator

`scripts/validate_examples.py` is the primary integrity gate. Run it as a standalone command so its exit status remains visible.

```bash
python3 scripts/validate_examples.py
python3 scripts/validate_examples.py --show-warnings
python3 scripts/validate_examples.py --lexicon-only
python3 scripts/validate_examples.py --docs-only
python3 scripts/validate_examples.py --paths manual/part4_grammar texts/example.md
python3 scripts/validate_examples.py neighbors CANDIDATE
python3 scripts/validate_examples.py name PROPOSED_ONYM
```

The full run checks JSON Schema, canonical serialization, phonotactics, IPA, syllables, filenames, duplicate words, duplicate-gloss warnings, minimal pairs, documentation vocabulary, source citations, productive names, the three-syllable ceiling, quantity-tier stacking, compound registry integrity, generated references, and prose-coverage freshness. It also checks five things about form that readers once had to find: a sound note names a word that shares three sounds in a row with its own or belongs to a designed set (D199); every example contains its entry's word; no Phi word quoted in an entry's prose has a capital; a quoted Phi phrase of three or more words in an entry's prose parses, fragments allowed; and a syllable breakdown in a table matches the word in the cell before it (D201).

For vocabulary and Phi prose, zero errors and zero warnings is the expected result. A duplicate-gloss warning may expose a genuine semantic collision even when schema validation succeeds.

## Sentence parser

`scripts/validate_sentences.py` is a separate full-utterance grammar gate. Its default run parses structured lexicon examples and recognized examples in canon, the grammar references, manual, pamphlets, primer, book, Kia, and the Short Road.

```bash
python3 scripts/validate_sentences.py
python3 scripts/test_sentence_validator.py
python3 scripts/validate_sentences.py --sentence "thepalu thiku to nai." --show-tree
python3 scripts/validate_sentences.py --paths texts/example.md
python3 scripts/validate_sentences.py --docs
python3 scripts/validate_sentences.py --paths texts/example.md --lint
python3 scripts/audit_sentence_order.py --output documents/validation/sentence_order_baseline.txt
python3 scripts/audit_phrase_readings.py --output documents/validation/phrase_readings_baseline.txt
```

The full active Markdown scan remains a migration command because the evaluation corpus predates the parser. As of D113, `--docs` parses 5,532 complete examples and reports two diagnostics in `documents/evaluation/narrative_test_corpus.md`: PHS103 at line 46 and PHS115 at line 212. Triage each as parser or corpus before editing it. The parser's boundary and diagnostic contract are in `documents/validation/sentence_validator.md`.

`--lint` adds order advisories (`PHL001`, `PHL002`) for sentences that parse but may break canon's order under a second reading. `scripts/audit_sentence_order.py` writes them to `documents/validation/sentence_order_baseline.txt`, which CI compares. Regenerate that ledger after any change to Phi sentences and read each added line before committing it.

## Focused test suites

```bash
python3 scripts/test_vocabulary_schema.py
python3 scripts/test_name_forms.py
python3 scripts/test_content_vocabulary_decisions.py
python3 scripts/test_sentence_validator.py
```

Invoke these files directly from the repository root. Running them through `python3 -m unittest scripts/...` can fail to resolve sibling imports even when the tests themselves are sound.

Each suite reports its live test count when run.

## Vocabulary coverage and decisions

`scripts/vocabulary_prose_coverage.py` writes the committed migration report:

```bash
python3 scripts/vocabulary_prose_coverage.py
```

`scripts/content_vocabulary_decisions.py` owns the readable decision view and checks the register against its linked files. It verifies reciprocal links and state evidence, then checks implementation files, compounds, batch closure, and coverage headings. The same command compares the decision-count snapshot in `project/handoff/current_state.md` with the live register:

```bash
python3 scripts/content_vocabulary_decisions.py --write
python3 scripts/content_vocabulary_decisions.py --check
```

Edit `project/content_vocabulary_decisions.json`, never the generated Markdown view. The coverage report and readable decision view are committed source-derived evidence, not disposable build products.

## Reference generation

`scripts/generate_articulatory_notes.py` writes every entry's `articulatory_notes` from its spelling, with one fixed description of each sound; `--write` rewrites the notes and `--check` fails when one differs or when an entry's IPA does not follow from its spelling (D164). Run `--write` after adding or respelling a word.

`scripts/audit_attestation.py` writes `documents/validation/unused_words.txt`, the ledger of content words that no sentence has used outside their own entry (D168). `--output` rewrites it and `--check` runs in continuous integration; it is a measurement and blocks no coinage.

`scripts/generate_core_words.py` writes `manual/part7_reference/core_words.md` and `core_words_deck.tsv`, the five hundred words used by the most works, in three bands that are alphabetical inside (D224). A work is counted once however many files it has, and the manual's reference part and the dictionary's own examples are not counted. Run it after any corpus or vocabulary change and commit the files when they move; `--check` is the form continuous integration runs.

`scripts/generate_sound_illustration.py` writes `manual/part7_reference/sound_illustration.md`: the consonant and vowel charts, a word for every sound drawn from the core word list, the stress rule, and *The North Wind and the Sun* transcribed from the entries' own IPA (D225). Run it after the core word list, and after any change to the fable or to an entry's IPA; `--check` runs in continuous integration. The fable's sentences are the rows of the page's last table, so a change in their number also changes the page's pin in `site/manual_editorial.json`.

`scripts/derivation_ledger.py` writes `documents/evaluation/derivation_ledger.md` from `project/derivation_findings.json`: every finding a source-blind reader has exposed, sorted by cause, with a rate for every hundred units read (D176). Enter a finding before repairing it, in the pull request that certifies or repairs the text; `--write` regenerates the ledger and `--check` runs in continuous integration. It is a measurement and blocks nothing.

`scripts/generate_reference.py` rebuilds:

- `manual/part7_reference/lexicon/alphabetical.md`;
- `manual/part7_reference/lexicon/by_domain.md`;
- `manual/part7_reference/lexicon/by_module.md`;
- `manual/part7_reference/lexicon/by_pos.md`;
- `manual/part7_reference/compounds.md`.

Run it after any vocabulary or compound-registry change:

```bash
python3 scripts/generate_reference.py
```

The canonical compound registry is `documents/reference/compounds.md`. `scripts/compound_registry.py` is a shared parser used by validation, reference generation, and site generation. It is a library rather than a separate maintenance command.

After staging intended source and generated changes, rerun the generator and use `git diff --exit-code` to verify that no generated drift remains unstaged.

## Site build and catalogues

`scripts/build_site.py` writes the complete deployable site under ignored `build/site/`:

```bash
python3 scripts/build_site.py
```

It renders the invitation, colophon, short road, primer, manual, book, texts, and pamphlets; generates lexicon, compound, and Tengwar placement data; and checks that the text and pamphlet catalogues match their directories.

The top navigation on every rendered page reads kia, walk, primer, book, manual, pamphlets, texts, lexicon, in that maintainer-set order. The single word walk is the shelf label for the short road; the link target stays `short_road.html` and the page keeps its own title. The nav markup lives in eight templates inside `scripts/build_site.py` and in the static `site/explore.html`, so a shelf change touches all nine.

The maintained shelf order and display metadata live in `texts/catalogue.json` and `pamphlets/catalogue.json`. `scripts/content_catalogues.py` is the shared library that rejects duplicate, missing, uncatalogued, or malformed entries. Update the catalogue in the same PR as any shelf addition, removal, rename, or reorder.

Each shelf's page design comes from an editorial configuration file in `site/`, six in all. They are strict on purpose: a config that has drifted from its sources, its catalogue, or its contents page stops the build with a named path rather than rendering a page without its treatment. [`site/README.md`](../../site/README.md) documents the whole family, the checks that reach into `primer/README.md` and `manual/outline.md`, the closed motif and variant vocabularies, and the recipe for recomputing a manual or pamphlet structural signature. Read it before editing a page whose block structure changes, and move the config in the same PR as the source.

The explorer has several settled interaction rules. `any module` includes base vocabulary and every module word; `base vocabulary` includes only entries whose `modules` array is absent or empty; a named module includes every word listing that module, including words shared with other modules. The `Phi word` search scope matches the entry form alone and never returns registered compounds. Compounds appear in `all fields` when no word facet is active, or under their own search scope. Pressing `/` focuses the search box. Preserve these distinctions when changing `site/app.js` or `site/explore.html`.

The opened entry also shows the headword's Tengwar hand at the pamphlet's two-to-one scale, with the space above and below it balanced. The build writes `tengwar_words.json`, one shared glyph dictionary plus pre-rounded per-word placements from the renderer's own layout, and `app.js` assembles markup kept byte-identical to `render_line()`'s, so a rendering question is answered in `scripts/tengwar.py`, never patched in the browser composer.

Do not leave a local server running by default. Daniel uses SSH to reach the Mac mini. A successful `build_site.py` run is enough for routine repository work. If a specific preview arrangement is requested, the disposable command is:

```bash
python3 -m http.server -d build/site
```

The public site deploys from `build/site/` on each push to `main` through `.github/workflows/pages.yml` and is available at [dcellison.github.io/phi](https://dcellison.github.io/phi/).

Routine content work does not require headless Chrome or a screenshot. Use browser automation only when a UI change genuinely needs visual or interaction verification. A stylesheet or layout change is exactly that case: measure the computed style and geometry with a headless probe page before shipping, and never trust selector arithmetic alone, because a generic rule such as `.entry-body p` outweighs a new single-class rule and once swallowed three merged spacing adjustments without a visible pixel changing.

### One-off PDF record

The current workspace may contain `build/the_phi_book.pdf`, a 118-page reading copy made from the website-rendered book on 24 July 2026. It preserves the site's book design and adds the navigation and page labels recorded in [`current_state.md`](current_state.md). The file is ignored with the rest of `build/` and is not a repository deliverable.

The temporary sequence was:

1. Run `scripts/build_site.py`.
2. Assemble the rendered contents, files `00` through `15`, and the bibliography in the order enforced by `book/README.md`.
3. Add print CSS for Letter margins, reading breaks, web-navigation removal, and long `<pre>` wrapping.
4. Print the raw PDF with headless Chromium.
5. Add metadata, destinations, bookmarks, and page labels with `pypdf`.
6. Inspect the structure with `pypdf` and Ghostscript.

The assembly and finalization scripts live outside the repository, and neither `pypdf` nor the browser and Ghostscript dependencies are pinned in `project/requirements.txt`. This is a local proof, not a reproducible build or maintained review edition. PUB-03 begins when the project chooses stable dependencies, preserves the assembly logic, exposes one checked-in command, and adds deterministic checks.

## GitHub presence

The repository's public face on GitHub is maintainer-set. Treat all three surfaces as his outward voice and change none of them without his instruction.

The About description reads, verbatim: "A personal constructed language for mindful and compassionate speech. One grammar rule: announce, then deliver. No word for the hour, the price, or the lord. Primer, manual, literature shelf, and a book about why, all on the site." He picked this wording himself. Do not reword it, and never reintroduce slow-language framing on any outward surface; the unhurried quality is freedom from needless haste, not slowness.

The topics are `conlang`, `constructed-language`, `language-learning`, `linguistics`, `mindfulness`, `solarpunk`, and `peace-linguistics`. The absence of an auxiliary-language topic is deliberate, since Phi is a personal language and not an auxlang; `language-learning` stays by his call.

The root `README.md` is the repository's public map. It covers the whole current top level, the book and `tengwar/` included, and it should be refreshed in the same PR whenever the top-level shape changes.

## Lexicon lookup tool

`scripts/lexicon_tool_simple.py` creates ignored `build/lexicon.db` from the canonical JSON:

```bash
python3 scripts/lexicon_tool_simple.py init
python3 scripts/lexicon_tool_simple.py find WORD_OR_GLOSS
python3 scripts/lexicon_tool_simple.py view WORD
python3 scripts/lexicon_tool_simple.py list
python3 scripts/lexicon_tool_simple.py sync
```

The index is disposable. Rebuild it after vocabulary changes. `find` exits 1 when the term exists and 0 when it is free, because the command is also used as a coinage availability check.

## Phonetic-neighbour audit

`scripts/audit_phonetic_neighbors.py` measures phoneme-unit and feature-weighted similarity. It supplements the hard one-step rule and cannot make a rename decision.

```bash
python3 scripts/audit_phonetic_neighbors.py --candidate CANDIDATE
python3 scripts/audit_phonetic_neighbors.py --output /tmp/phonetic_neighbors_baseline.txt
diff -u documents/validation/phonetic_neighbors_baseline.txt /tmp/phonetic_neighbors_baseline.txt
python3 scripts/audit_phonetic_neighbors.py --kind function --prompts 40 --seed 202601
```

The committed baseline tracks corpus attestations as well as neighbour pairs. Chapters 4 and 5 of *News from Nowhere* showed why every corpus pull request must regenerate it: no word form changed and the pair set stayed fixed, but the added attestations changed and reordered much of the file. Commit the generated result whenever it differs. Distance scores are prompts for listening work, not proof that two words must change.

## Translation phase isolation

Read `.claude/skills/translate/SKILL.md` and the readable [`documents/reference/translation_process.md`](../../documents/reference/translation_process.md) before any translation change, including one corrected line. D102 forbids a shared source, Phi, and English drafting view.

1. Run `python3 scripts/translation_layers.py PATH --phase source-to-phi --output /tmp/WORK_source_phi.md`. The numbered view contains only Phi and exact source citations.
2. Finish source fidelity, unit boundaries, source reconstruction, grammar review, and sentence validation in that view.
3. Run `python3 scripts/translation_layers.py /tmp/WORK_source_phi.md --phase phi-to-english --output-dir /tmp/WORK_derive --batch-size 8`, record the full Phi SHA-256 in `manifest.json`, and put the source view away. A new translation begins directly in the same numbered source-to-Phi format.
4. For model-assisted work, give `reference.md` once and the derivation packets in order to one fresh, non-forked context that has never received the source, prior English, or a summary of either. Require the packet's structural analysis before accepting its exact gloss and natural English. The generated lexical scaffold supplies token glosses but not structural brackets. Run Humanizer on the English while the source remains hidden.
5. Generate the second-reader queue with `--audit-only --output-dir /tmp/WORK_audit --batch-size 8`. A different fresh source-blind context independently analyses its risk-selected units and deterministic sample. It uses direct internal prose without the voice or Humanizer pass. Resolve semantic structure disagreements from Phi and canon; ignore mere English phrasing differences.
6. Assemble the final blocks mechanically. Audit source to Phi and Phi to English in their separate views. Never compare source directly with derived English.

If any Phi unit changes after the freeze, discard its gloss and English, record the new digest, and generate a fresh unit-scoped packet with `--units 14,20-22` or the applicable stable selection. Unaffected units remain settled. `python3 scripts/translation_layers.py PATH --digest-only` checks the final stream. The PR body carries the final digest, audit selection, resolved semantic disagreements, and any unit-scoped retry.

After certification, update `project/translation_process_status.json`, regenerate `documents/evaluation/translation_process_status.md`, and run `python3 scripts/translation_process_status.py --check`. The registry covers every translation document and verifies both the frozen Phi digest and the published aligned-layer digest.

Do not add certification labels by hand. `scripts/build_site.py` reads the validated registry, marks only certified translation pages and catalogue rows, and rebuilds `texts/certification.html` from `documents/reference/translation_certification.md` plus the live certified list. The build fails when a page mark, catalogue mark, or public list disagrees with the registry.

## News from Nowhere source reconstruction

The main validator checks that each `morris:` value occurs in `texts/news_from_nowhere/source.txt`, but it cannot show that the citations form one exhaustive, ordered partition of a chapter. Run a reconstruction check before publishing every new chapter.

1. Extract the exact source body between its chapter headings. Leave the heading itself out.
2. Decode each quoted `morris:` value as JSON in Markdown order. Do not remove its quotation marks by hand, because escaped dialogue must survive.
3. Normalize both sides identically. Rejoin a source word split by line wrapping with `re.sub(r"(?<=\w)-\s+(?=\w)", "-", text)`, then collapse the remaining whitespace with `" ".join(text.split())`.
4. Join the normalized citations with one ASCII space and require character-for-character equality with the normalized source body.
5. Report the citation count and both character lengths in the pull request body. Resolve any mismatch before publication.

The six translated chapters provide current reference receipts:

| Chapter | Citations | Normalized characters |
|---:|---:|---:|
| 1 | 77 | 5,214 |
| 2 | 235 | 16,061 |
| 3 | 233 | 19,028 |
| 4 | 116 | 6,237 |
| 5 | 273 | 13,932 |
| 6 | 120 | 14,771 |

These checks establish that every normalized source character belongs to one unit and keeps its order. A fidelity sweep still has to compare the proposition carried by each valid Phi sentence with its citation and derived English; reconstruction proves coverage and order, not semantic accuracy.

For any edit touching the published chapters, rerun reconstruction for all six afterwards. Run `python3 scripts/validate_sentences.py --paths texts/news_from_nowhere/chapter_*.md`, regenerate the phonetic-neighbour baseline if attestations change, confirm the editorial counts in `site/news_from_nowhere_editorial.json`, and run the full site build before publication.

## Productive-name utility

`scripts/name_forms.py` implements the open proper-name class used by the validator and Tengwar renderer. Normal maintenance uses the validator wrapper:

```bash
python3 scripts/validate_examples.py name samira
```

A productive onym is a lowercase single token with two, three, or four legal Phi syllables. It is not vocabulary and receives no JSON entry, gloss, part of speech, or collision-baseline row. A legal four-syllable name needs no retirement check. A current lexicon match is allowed only when the entry is a content word.

## Tengwar utilities

`scripts/tengwar.py` is the renderer library used by the site build. It converts validated Romanized Phi lines into deterministic inline SVG using committed outlines in `tengwar/glyphs.json`. It is not a general foreign-text renderer, and source material remains outside the Phi SVG passage.

`scripts/extract_tengwar_glyphs.py` is a manual one-off extraction tool, still current but not part of ordinary builds. It requires `fontTools`, reads Tengwar Telcontar, preserves hand-tuned placement offsets, and rewrites the committed glyph outline JSON. Do not run it during normal vocabulary or site work. Its documented isolated environment is:

```bash
python3 -m venv /tmp/ftenv
/tmp/ftenv/bin/pip install fonttools
/tmp/ftenv/bin/python scripts/extract_tengwar_glyphs.py
```

Visual verification gaps remain parked in `project/deferred_questions.md`. Do not infer that default tehta placement has independent reference evidence merely because the renderer produces an SVG.

## Full local check sequence

Use this set for vocabulary batches and any broad documentation change:

```bash
python3 scripts/validate_examples.py --show-warnings
python3 scripts/test_vocabulary_schema.py
python3 scripts/content_vocabulary_decisions.py --check
python3 scripts/test_content_vocabulary_decisions.py
python3 scripts/test_name_forms.py
python3 scripts/audit_phonetic_neighbors.py --output /tmp/phonetic_neighbors_baseline.txt
diff -u documents/validation/phonetic_neighbors_baseline.txt /tmp/phonetic_neighbors_baseline.txt
python3 scripts/audit_sentence_order.py --check
python3 scripts/generate_reference.py
python3 scripts/build_site.py
git diff --check
```

Run `generate_reference.py` before its synchronization check, and remember that intended generated changes will appear in the working diff until staged. Once the task files are staged, rerun generators and confirm `git diff --exit-code` is clean. Then run:

```bash
git diff --cached --check
git diff --cached --stat
git diff --cached --name-only
```

Inspect the actual staged diff, not only the summary.

## GitHub validation

`.github/workflows/validate.yml` runs on every pull request and on pushes to `main`. It uses Python 3.12 and checks:

1. dependency installation;
2. the main validator;
3. schema tests;
4. decision-register validation and tests;
5. productive-name tests;
6. phonetic-neighbour baseline synchronization;
7. generated reference synchronization.

`.github/workflows/pages.yml` builds and deploys the site only from `main` or a manual workflow dispatch. A PR can pass validation without running the deployment workflow.

After opening a PR, watch the checks rather than assuming local success is enough:

```bash
gh pr checks PR_NUMBER --watch
```

If CI fails, inspect the failed job with `gh run view` or `gh pr checks`, reproduce the exact command locally, repair the branch, push, and wait for the new run. Do not close the PR or create a replacement unless the branch itself is wrong.

## Commit and PR publication

Completed repository work normally ends in a PR without another prompt. The sequence is:

1. Stage only task files with explicit paths.
2. Run `git diff --cached --check` and inspect the staged diff.
3. Commit with a concise imperative description and no AI attribution or `Co-Authored-By` trailer.
4. Push the feature branch with upstream tracking.
5. Write a detailed PR body to a temporary Markdown file.
6. Create the PR against `main` with `--body-file`.
7. Watch CI to completion.

Commit messages, PR titles, and PR bodies are public GitHub prose, so they receive the Humanizer and voice pass even when the changed repository files are internal. The internal files themselves remain exempt unless they are being prepared for reader-facing publication.

Example commands:

```bash
git add path/to/task_file another/task_file
git diff --cached --check
git commit -m "Migrate ritual vocabulary prose"
git push -u origin feature_branch
gh pr create --base main --head feature_branch --title "Migrate ritual vocabulary prose" --body-file /tmp/phi_pr_body.md
gh pr checks PR_NUMBER --watch
```

Never pass the PR body inline. Shell interpretation has damaged formatting before; Daniel explicitly requires a body file.

A detailed PR body should state the scope, words or documents changed, decisions, generated artifacts, and checks. When the task revises reader-facing prose, include one concrete Humanizer or voice issue found and corrected. Do not invent such a finding for internal-only work.

## Post-merge cleanup

When Daniel says a PR has merged, do the customary cleanup immediately:

```bash
gh pr view PR_NUMBER --json number,state,mergedAt,mergeCommit,headRefName,baseRefName,url
git fetch origin --prune
git switch main
git pull --ff-only origin main
git branch -d FEATURE_BRANCH
git push origin --delete FEATURE_BRANCH
git status --short --branch
git rev-parse main origin/main
```

Delete the remote branch only when it still exists. Confirm that the local and remote feature refs are absent and that `main` and `origin/main` point to the same merge commit. Leave unrelated work untouched.

## Citation audits for the book

Book citations require a separate factual audit after prose drafting. Use the web and prefer primary publications, publisher records, court opinions, official data, and the actual repository source witness. Do not rely on a search-result snippet or another model's bibliography.

For every external citation:

1. Confirm that the work exists.
2. Verify every author, title, year, venue, volume, issue, page range, DOI, and URL used in the chapter.
3. Open the source and check that it supports the exact nearby claim, including the direction and size of an effect.
4. Distinguish data, review, commentary, and anecdote.
5. Check for corrections, expressions of concern, retractions, failed replications, and later qualification.
6. Ensure quoted wording is exact and stays within copyright limits.
7. Replace or narrow a claim when the source does less work than the sentence asks of it.
8. Verify every local `Phi sources` path and the claim drawn from it.

A missing citation cannot be filled with a plausible substitute merely to satisfy a treatment receipt. If a source cannot be found or does not support the sentence, cut or rewrite the claim. Earlier audit reports are not comprehensively stored in the repository, so merged prose is not a substitute for renewed checking when a claim changes.

## Reporting to Daniel

Keep working updates short and factual. State what context is being read, what boundary or pattern has emerged, and what is being validated. Do not praise the work, manufacture urgency, or turn a status message into a tutorial.

The final message for a completed PR should include the PR link, the main result, the checks, and the commit identifier when useful. Include the concrete Humanizer correction when the task revised reader-facing prose. When work cannot be completed, say exactly what remains and why. Daniel does not see raw command output, so relay the result that matters.

## Periodic reading of the dictionary

By the maintainer's decision of 2026-12-14 (D237), the dictionary is read the way texts are certified. A slice of about a hundred entries goes to fresh readers who have never seen the project, with the compact reference and the entries' own JSON and nothing else: one reads every example and derives its English, and a second audits structure and checks each entry's definition, neighbours, and examples against canon and the grammar references. Their findings are entered in `project/derivation_findings.json` as a run before any repair, repaired in one pull request, and the run's rate joins the derivation ledger. The first full pass is a campaign, by the maintainer's decision of 2026-12-16 (D239): three slices are read at once, each by its own pair of readers, and the three are repaired and recorded in one pull request, one run per slice, until every content entry has been read; the function words and the interjections follow as one more set. The first pass closed on 2026-12-16 (D243). From then on a slice is read after each batch of coinages, and otherwise about monthly, working through the lexicon in alphabetical order of file name. The ledger's latest dictionary run says where the next slice starts. The validators pass what a fresh reader catches: an example that is not the entry's word, a role reversed by a valency, a preposition on the wrong side.
