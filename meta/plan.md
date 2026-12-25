# Fordítás — terv

English → Hungarian translation of *Dumbing Us Down* (John Taylor Gatto,
New Society Publishers, 2017), built from `english.epub` into an EPUB 3.

## Decisions

- **Translation unit: chapter.** Each call sees the whole chapter (~2–8k
  tokens) plus the shared context block (glossary, style guide, chapter
  summaries, established names, tail of the previous translated chapter).
- **Alignment: strict 1:1.** Every top-level block in `src/en/NN-id.md`
  (paragraph, heading, list, table, code block, quote) must have exactly one
  corresponding block of the same kind in the translation, in the same order.
  Enforced by `book check`; sentence-level splitting inside a paragraph is
  fine, paragraph merges/splits are not.
- **Segment ids are derived from the frozen English side**: `CH:NNN`
  (e.g. `10:017`), with a content hash. IDs never shift when the Hungarian
  text is edited.
- **Review state lives in a sidecar** (`state/review.json`), not in the
  markdown: no markers for the model to corrupt, no diff noise.
- **Drafts are per model + prompt version** (`drafts/<model>--p1/`); adoption
  into `src/hu/` is explicit and refuses to overwrite reviewed chapters.
- **Comparison UI is terminal-based**, segment by segment (EN above, models
  side by side).
- **Published Hungarian translations are imported** (`refs/`), not invented:
  they are evidence for terminology and a human alternative to the model
  drafts. Every import keeps its verbatim source plus metadata and hashes;
  nothing is edited in place. An in-book translation is reflowed onto the
  block model by an explicit map (`refs/*/*/align/<chapter>.json`) and then
  becomes an ordinary variant (`drafts/ref__<translator>--ext1/`).

## Layout

```
english.epub              source (frozen)
meta/plan.md              this file
meta/style.md             Hungarian style guide
meta/glossary.md          EN → HU term decisions
meta/meta.yaml            EPUB metadata
meta/cover-en.jpg         cover extracted from english.epub (generated)
meta/cover-base.png       textless cover artwork used by tools/cover
meta/cover-hu.jpg         translated cover, used by both EPUB builds
meta/translate-prompt.md  prompt used by tools/draft.sh
src/en/NN-id.md           extracted English chapters (frozen)
src/hu/NN-id.md           adopted Hungarian translation (edited during review)
src/images/               images referenced by the chapters (generated)
drafts/<model>--p1/       per-model drafts
refs/<translator>/<text>/ imported published translations (source + derived)
state/segments.json       generated segment index (regenerable)
state/review.json         review status per segment (committed)
out/elbutitasunk-dumbing-us-down-gatto[-draft].epub  build output
```

## Workflow

```bash
make extract                      # english.epub → src/en + state/segments.json
make draft MODEL=opencode-go/gpt-6-luna   # translate all missing chapters into drafts/
make review A=opencode-go/gpt-6-luna B=opencode-go/gemini-4-argon-contributor CH=10-ch01  # review and pick drafts
make adopt MODEL=opencode-go/gpt-6-luna   # draft → src/hu (per chapter, refuses reviewed)
make review                       # interactive: next unreviewed segment
make scan                         # glossary/consistency report (LLM)
make epub                         # final EPUB; -draft until all reviewed
```

Two passes per chapter: the model writes a draft, then revises it against the
source in the same session (see `meta/translate-prompt.md`). `tools/draft.sh`
runs `book check` after each chapter and does one repair pass on mismatch.

Review loop: `book review` shows the next unreviewed segment (EN + HU) and
available draft variants: `Enter`/`d` = reviewed, `f` = add/edit the note
(no review change, stays on the block; empty clears it), `s` = skip,
`v` = show/hide variants, `1`–`4` = pick a variant, `e` = edit the current
block, `q` = quit. `book review --status` lists progress; `book status` gives
per-chapter bars.

## Imported translations

`refs/` holds published Hungarian translations of Gatto's texts. They are
reference material: `check`/`adopt` never see them, and they do not enter the
EPUB. `refs/notes.md` documents each import and the provenance rule;
`refs/TODO.md` tracks the missing English originals.

Only one imported text is also a chapter of this edition: *Against School*
(Mohari András, 2013) for `11-extra_bonus_chapter`. It is reflowed by
`tools/restructure.py` with `refs/mohari/iskola-ellen/align/11-extra_bonus_chapter.json`,
which changes no wording — only quote markup and paragraph boundaries — so the
result is a legitimate translation variant, not a second translation. The
three blocks with no published counterpart (bonus-chapter heading, essay
title, provenance note) are authored in the map.

The other imports are essays that are not in the book (*I Quit, I Think*, the
1990 Teacher of the Year speech) and the 1991 publisher's foreword. The plan
is to append them at the end of the book as a marked section, each with its
own English side, once their English originals are in place.

## Model choice

Default drafter: `opencode-go/gpt-6-luna`, chosen from a bake-off on the
Preface chapter. Runner-up: `opencode-go/gemini-4-argon-contributor`
(polished, best institutional-name handling; a few grammar slips).
`gpt-5.6-luna` is the safe third; `deepseek-v4-pro` is stiff and left alt
text untranslated. Other providers are configured but unusable (OpenAI: no
credits; OpenCode Console: valid key, no funds), verified 2026-10-23. Cost is
negligible for a whole book, so draft everything before comparing.

## Status

- [x] Source inspected (EPUB 3, no footnotes, pagebreak spans to strip)
- [x] Tools installed (pandoc 3.7, EPUBCheck 4.2.6, JRE 25)
- [x] Scaffolding, extractor, review/adopt/check tooling
- [ ] Glossary curated by hand
- [x] Model bake-off (default: gpt-6-luna; runner-up: gemini-4-argon-contributor)
- [ ] Translation + review
- [ ] Final EPUB validation
