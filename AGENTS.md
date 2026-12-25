# AGENTS.md

Notes for future agent sessions working on this repo. Read this first, then
`meta/plan.md` for the design rationale.

## What this is

English → Hungarian translation of *Dumbing Us Down* (John Taylor Gatto),
built back into an EPUB 3. Source: `english.epub` (EPUB 3, no footnotes,
page-break `<span>`s stripped during extraction).

Everything is driven by `tools/book` (Python 3, stdlib only) plus `pandoc`,
`epubcheck` and `opencode`. No external Python packages.

## Worktree policy

Work in this clone, in place. Do **not** create a worktree (or a branch) per
task or session; this local rule overrides the global AGENTS.md worktree
instructions. The translation and review state in `src/hu/` and `state/` is
shared, and the repository is small enough that parallel trees only cause
drift. Commit finished work to `main`.

## Golden rules

1. **`src/en/` is frozen.** Segment ids and hashes derive from it. Never edit
   these files after extraction has been used for translation. If the source
   extraction is wrong, fix `tools/book`, re-extract *before* translating
   further (`./tools/book extract english.epub --force` overwrites it).
2. **Strict 1:1 block structure.** One top-level source block → one target
   block of the same kind, in order. `book check` enforces it and `book build`
   refuses to run if it fails. Splitting sentences is fine; splitting/merging
   paragraphs, headings, lists, tables or quotes is not.
3. **Segment ids are `NN:KKK`** (`06:017` = chapter 06, 17th top-level block).
   They never shift because they are derived from the frozen English side, not
   from the Hungarian text.
4. **Review state is a sidecar** (`state/review.json`), never markers inside
   the markdown. Status: implicit `drafted` (no entry) or `reviewed`. A
   segment is flagged when it has a non-empty `note`; notes are an independent
   long-term annotation and never affect review completeness. `cursor`
   remembers the last position.
5. **Never overwrite reviewed work.** `book adopt` refuses chapters that
   contain `reviewed` or flagged segments unless `--force` is given.
6. **Keep generated output out of git.** `.gitignore` covers `out/`,
   `src/images/`, `meta/cover-en.jpg`, `tools/cache/`, `state/segments.json`.
   Model drafts under `drafts/` are tracked so CI can fill chapters missing
   from `src/hu/`.

## Commands

```bash
make extract                      # english.epub -> src/en/NN-id.md + state/segments.json
make reindex                      # rebuild state/segments.json from src/en (no extraction)
make draft MODEL=opencode-go/gpt-6-luna   # translate all missing chapters into drafts/<model>--p1/
make draft MODEL=... CH=06-ch01   # one chapter (CH also accepts ch01 or 6)
make adopt MODEL=opencode-go/gpt-6-luna   # drafts -> src/hu (refuses reviewed chapters)
make review [CH=...] [A=... B=...] # review, compare and pick variants; STATIC=1 dumps
make scan                         # LLM consistency report -> state/scan.md
make epub                         # Hungarian + bilingual EPUBs; -draft until all reviewed
make cover                        # rebuild meta/cover-hu.jpg from the textless artwork
make tag                          # force-set local unsigned date tag (Europe/Budapest)
make release [TAG=...]            # sign the date tag with PGP and push it
make status                       # progress table
make refs                         # list imported published translations
make refs-check                   # verify import hashes and provenance
make context                      # show the frozen translation context
make context-check                # fail if a draft was made under another context
make lint [MODEL=...] [CH=...]    # footnote sources, doubled articles, placeholders;
                                  # all drafts and src/hu unless MODEL= is given
```

`tools/book` subcommands: `extract`, `reindex`, `check`, `status`, `review`,
`adopt`, `build`, `refs`, `terms`, `context`, `lint`. Glossary tooling:

```bash
./tools/book terms coverage [CH]        # missing terms, ranked by frequency
./tools/book terms sidecars [--write F] # candidates from draft sidecars
./tools/book terms check CH --model M [--version V] [--ref ID]
```

Phrases the n-gram extractor keeps suggesting that are not terminology go in
`meta/glossary-ignore.txt`; `terms coverage` skips them.

`terms sidecars` counts each candidate against the source and marks one-offs.
A term is recurring if it occurs at least twice in one chapter or three times
across the book; only those are appended to the glossary.

Useful flags:

- `book check --model opencode-go/gpt-6-luna --version p1 [chapter…]` — check drafts
- `book review --status | --done ID | --flag ID --note "note" | --reset ID`
  (`--flag` sets or clears only the note; `--reset` clears the whole entry)
- `book review [A B …] [chapter…]` — the interactive review and variant UI:
  `d`/Enter marks reviewed, `e` edits the current block, `z` undoes a content
  change, `v` toggles variant columns, `1`–`4` picks a variant, `u` clears
  review status (keeping any note), `f` adds/edits the note without changing
  review status and without advancing (empty clears the note). Picking creates
  a missing chapter after confirmation (`--merge` skips it). With no models,
  every available model contributes one draft; a chapter can show up to four
  variants. `--force` overwrites reviewed/flagged blocks; `--allow-ref`
  permits picking from an imported translation (refused by default).
- `book review --static [A B …] [chapter…]` — print everything, no paging or
  changes
- `book adopt MODEL --version p3` — adopt a newer prompt version

`opencode models` lists valid ids. Defaults live in the `Makefile`.

**Provider reality (2026-10-23):** OpenCode Console (`opencode/...`) is
funded and works for `gpt-6.1-sol`, `gpt-6-sol`, `gpt-6-astra`, `gpt-6-luna`,
`claude-sonnet-5`. `gpt-5.6-sol` and `gemini-3.7-flash` report
`Model unavailable` (plan restriction); `openai/...` still has no credits.
OpenCode Go remains the default provider (`gpt-6-luna`); `opencode/gpt-6.1-sol`
is the top-tier option used for the foreword draft. Always test a new id with
`opencode run -m <id> "Reply OK"` before wiring it into the Makefile.

## Imports and provenance

Rule: **every import is committed twice, and nothing is edited in place.**

- The verbatim original lives under `refs/<translator>/<slug>/source/` and is
  committed before any processing.
- The derived text (`hu.md`, `en.md`) is produced by a recorded command, never
  by editing the original. Its `derived_from` is the `sha256` of the source it
  came from; `derived_by` is the command line.
- `meta.json` carries origin (URL or path), author, translator, publication and
  retrieval dates, original file mtimes, and sizes/hashes of every source
  file. Web imports keep the raw response (`source/post.json`), not just the
  extracted text.
- Unresolved questions and missing English originals go to `refs/TODO.md` —
  never guessed. `book refs verify` re-checks hashes, `derived_from`, and the
  hu/en pair count; `make refs-check` is the gate.

Imported translations are **reference material**, not drafts. They live in
`refs/`, are never picked up by `check`/`adopt`, and do not enter the EPUB.
When one is restructured to the project's block model it becomes a variant
under `drafts/ref__<translator>--ext1/` and is then a peer of model drafts:

```bash
./tools/restructure.py refs/mohari/iskola-ellen/align/11-extra_bonus_chapter.json
./tools/restructure.py --check refs/mohari/iskola-ellen/align/11-extra_bonus_chapter.json
./tools/book check --model ref/mohari --version ext1 11-extra_bonus_chapter
```

The map (`align/<chapter>.json`) is the contract: it names, for every source
block, the import block(s) it comes from, and it is validated for coverage.
Imported variants and model drafts are both tracked under `drafts/`; the model
drafts are committed so CI can fill chapters missing from `src/hu/`.

## Context freeze

The translation context is the set of static inputs the model sees on every
run: `meta/translate-prompt.md`, `meta/style.md`, `meta/glossary.md`,
`meta/examples.md` and `tools/make-prompt.py`. Their combined hash is the
*context digest*; `drafts/<model>--<version>/CONTEXT.json` records it, plus
the per-chapter `meta/summaries.md` and previous-chapter hashes (those change
legitimately as the book grows and never invalidate a chapter).

- `make context` prints the current digest and inputs.
- `make context-check` reports per-chapter drift and exits non-zero.
- `DRY_RUN=1 make draft …` prints the digest without creating anything.
- Editing a static input while a version is in use marks its chapters stale:
  either re-draft them or bump the version. `p1` predates the mechanism and
  is reported as pre-freeze.
- `p3` is the frozen context for the current run; the Makefile and
  `tools/draft.sh` default to it.

## Translation workflow (one model)

1. Curate `meta/glossary.md` (`final`/`proposed` are binding, `keep` stays,
   `open` keeps the English and flags it, `avoid:` renderings are forbidden).
2. `make draft MODEL=<id>`; drafts land in `drafts/<model with / → __>--p1/`.
   The model does a draft pass and a self-revision pass, then `book check`
   runs; on structural mismatch `tools/draft.sh` does one repair session.
3. `make review [A=<id> B=<id>] CH=<chapter>`; with no models it finds one
   draft per model; `v` toggles the variants and `1`–`4` pick one.
4. `make adopt MODEL=<id>` (all) or `CH=<chapter>` (one). Reviewed chapters
   are protected.
5. `make review` — d/Enter = reviewed, n/→ = next, p/← = previous, f =
   add/edit note (no review change, does not advance; empty clears it), u =
   clear review status (note kept), s = skip, e = edit current block, z = undo
   content change, v = variants, 1–4 = pick, g = goto id, SPACE/r = reload
   from disk (also automatic when the file's mtime changes), [ ] = chapter,
   F = next flagged (noted), N/P = next/previous unreviewed, q = quit.
   The cursor persists between sessions.
6. `make scan`, read `state/scan.md`, then flag/fix what matters.
7. `make epub`; fix errors until `EPUBCheck: No errors or warnings detected`.

`make epub` writes `out/elbutitasunk-dumbing-us-down-gatto.epub` and, alongside it,
`out/elbutitasunk-dumbing-us-down-gatto-bilingual.epub` when every segment is reviewed;
both get a `-draft` suffix while any segment is still unreviewed (flags/notes
do not count as unreviewed). The bilingual edition repeats every source block
above its translation; `LAYOUT=columns` puts each pair side by side instead.
Chapters missing from `src/hu/` are filled from `FILL`'s drafts (`MODEL` and
`VERSION` by default) and the build is named `-piszkozat` instead, even if the
review state covers every segment: a fill build contains text that was never
adopted. `FILL= make epub` disables filling and fails on missing chapters.
Both builds are read-only, and only a fully adopted, fully reviewed build is
a release.

Drafts are keyed by model **and prompt version**. If you change
`meta/translate-prompt.md` or `meta/style.md` in a way that changes output,
bump `VERSION` (`make draft VERSION=p3 MODEL=...`) so old and new drafts do
not mix. `FORCE=1 make draft …` re-drafts existing files.

## CI and releases

- `.github/workflows/ci.yml` (push to `main`, pull requests) installs the
  pinned toolchain, runs `extract --force` followed by
  `git diff --exit-code -- src/en`, runs `make check`, builds both editions
  twice and verifies that their `.epub` sha256 sums match (`make epub`, filling
  from the committed drafts when needed), and uploads them as a workflow
  artifact. The artifact may be `-draft` or `-piszkozat`.
- `.github/workflows/release.yml` (push of a signed `YYYY-MM-DD` tag) verifies
  the tag against the public key at <https://lendvai.name/attila.lendvai.aexpk>
  (checking the key fingerprint and running `git verify-tag`), repeats the
  setup and `make epub` with `BOOK_TAG` set to the tag, then creates the date
  release as a draft if it does not exist, removes assets left over from an
  earlier build with another suffix, uploads the current EPUBs and their
  `.sha256`, refreshes the notes, and publishes. Reusing or force-pushing the
  same date tag replaces that release; the latest successful run wins.
- `make tag` runs on the agent machine (no PGP key): it force-sets a local
  unsigned date tag and must not be pushed. `make release` runs on the signing
  machine: it fast-forwards `origin/main`, creates and verifies a signed date
  tag (`git tag -f -s`, optionally `SIGNING_KEY=`), and force-pushes the tag to
  trigger the release workflow. It accepts `TAG=`, `REMOTE=` (default
  `origin`) and `SIGNING_KEY=`.
- `.github/actions/setup` pins pandoc 3.7.0.2 and epubcheck 5.4.0. Epubcheck
  is invoked through `java -jar`, which avoids broken distro wrappers.
- All drafts are committed, so CI can fill chapters missing from `src/hu/`.
  Review may still be incomplete: the published files then carry `-draft`
  (or `-piszkozat` for a filled build). Keep the date tag in `Europe/Budapest`.

## Design/tool notes

- **Prompt assembly**: `tools/make-prompt.py` inlines `meta/style.md` and
  `meta/glossary.md` into `meta/translate-prompt.md` at run time, so the model
  always receives them; `DRY_RUN=1 make draft ...` prints the exact prompt.
- **Imported translations** (`refs/`) are stored per translator and text, with
  the verbatim source and a sha256 in `meta.json`. Current imports:
  `mohari/iskola-ellen` (Against School — the in-book translation),
  `lendvai/felmondok-azt-hiszem` (I Quit, I Think, bilingual source),
  `mohari/miert-nem-oktatnak` (1990 speech), `foti/kiadoi-eloszo` (1991
  publisher's foreword). See `refs/notes.md`; open tasks in `refs/TODO.md`.
- **Translation unit = chapter**, not paragraph: the model reads the whole
  chapter plus `meta/style.md`, `meta/glossary.md`, optional
  `meta/summaries.md`, and the previous chapter (adopted version preferred
  over draft) for continuity.
- **Chapter summaries** (`meta/summaries.md`) are the "story so far": three or
  four Hungarian sentences per adopted chapter, written with the adopted
  glossary terms. They cover what the previous-chapter excerpt cannot —
  concepts and cross-references from earlier chapters, and the rendering of
  recurring names and metaphors — which matters most when a chapter is
  drafted out of order. Context, not book text: no segment ids, no 1:1
  structure, never in the EPUB. Its hash is recorded per chapter in
  `CONTEXT.json`, so growing the file does not stale earlier drafts. Entries
  cover adopted chapters only and stay summaries: prose that reads like the
  book invites the model to lift its sentences instead of translating.
- **Extraction** parses the OPF spine, skips `cover`, `nav`, `contents`,
  `halftitle`, `title`, converts XHTML → pandoc JSON, then:
  strips `pagebreak` spans, unwraps `smallcaps`/all `Span`s, unwraps `Div`s
  and `Figure`s, drops raw HTML, unwraps `Strong` inside headings. Output is
  GFM. Image refs stay `../images/NAME`; only the images the chapters
  reference are copied to `src/images/`, and the publisher's cover goes to
  `meta/cover-en.jpg`. A spine document with no heading at all (the copyright
  and dedication pages) gets a synthesized level-1 heading from
  `TITLE_OVERRIDES`: pandoc starts a chapter file and a TOC entry only at an
  `h1`, so without one those pages were folded into the previous chapter.
  The heading is a page title, not a translation of a source heading, and it
  counts as a segment like any other.
- **Build** uses `--resource-path=src/hu`; that is what makes `../images/…`
  resolve to `src/images/…` (pandoc resolves against the working directory,
  not the input file). Do not remove it. `--epub-cover-image` uses
  `meta/cover-hu.jpg` when present (see Cover below), `--toc --toc-depth=1`,
  metadata from `meta/meta.yaml`. `book build --fill
  MODEL` mixes adopted files with that model's drafts for chapters missing
  from `src/hu`; structure is checked for both, and `--out` selects the
  output. No staging directory is needed: the mixed paths are passed to
  pandoc directly and `--resource-path` still points at `src/hu`. The default
  output is `out/elbutitasunk-dumbing-us-down-gatto.epub` when every segment is
  `reviewed`, otherwise `…-draft.epub`, or `…-piszkozat.epub` when any chapter
  came from drafts; an explicit `--out` bypasses that.
- **Reproducible builds, metadata and colophon**: `meta/meta.yaml` and
  `meta/meta-bilingual.yaml` carry fixed `dc:identifier` UUIDs (one per
  edition, never regenerated). `book build` resolves a version/tag from
  `--tag`/`BOOK_TAG` or `git describe --tags --always --dirty`, derives a
  deterministic epoch from the tag/commit, passes `SOURCE_DATE_EPOCH` with
  `TZ=UTC`/`LC_ALL=C` to pandoc, sets the edition `date`, and injects
  `<meta property="schema:version">` into the OPF while rewriting the EPUB zip
  deterministically (fixed timestamps/attributes, sorted entries, `mimetype`
  first and stored) in `normalize_epub()`. The Hungarian colophon template
  `meta/colophon.md` is rendered with the version and appended as a generated
  chapter after the last chapter in both editions (once, unpaired, in the
  bilingual build); it has no segments and is not part of `book check`,
  review state, unreviewed counts or the `-draft`/`-piszkozat` suffix. CI and
  the release workflow build twice and compare `.epub` checksums.
- **epubcheck is a hard gate**: `book build` exits non-zero if it reports
  errors (warnings are allowed).
- **Bilingual edition**: every build also writes
  `out/elbutitasunk-dumbing-us-down-gatto-bilingual[-draft|-piszkozat].epub`, made by
  pairing the two ASTs block by block (the 1:1 structure makes this trivial)
  into `div.pair` wrappers with `lang="en"`/`lang="hu"`, written as pandoc
  JSON under `out/bilingual/` and then built with
  `--css meta/bilingual-<layout>.css` and `meta/meta-bilingual.yaml`.
  Headings: the Hungarian one stays the real heading so the TOC and split
  points stay Hungarian, the English one follows
  as a muted `div.orig-title` unless the wording is identical; `hr` and images
  that both sides share are emitted once. Heading ids are dropped so the final
  pandoc run deduplicates them book-wide. `--layout columns` uses flex per
  pair, which degrades to the stacked view where flex is unsupported; never
  use `column-count` (pairs lose their alignment) or fixed layout.
  `--order hu-en` and `--no-bilingual` exist for edge cases.
- **Cover**: `meta/cover-en.jpg` (the publisher's cover, extracted from
  `english.epub`) is gitignored and regenerated by `extract`, so it is never
  edited. The translated cover is `meta/cover-hu.jpg`, committed, and both
  builds prefer it (`cover_image()` in `tools/book`). `make cover` rebuilds
  it from `meta/cover-base.png` — the same artwork with the title, subtitle,
  author and foreword painted out and the anniversary seal kept — by
  typesetting Hungarian with `tools/cover`: EB Garamond, small caps, a
  letterpress shadow. The base image is a one-off retouch, not generated by
  the build. The font is not in the repository: `tools/cover` downloads it
  from a pinned Google Fonts commit into the gitignored `tools/cache/fonts`
  (verified by sha256), or takes it from `FONT_DIR`. Only `make cover` needs
  it; `make epub` and CI read the committed JPEG and stay offline.
- **Review markers**: the Hungarian edition wraps unreviewed top-level blocks
  in `div.mark-unreviewed` with a black change bar and a `□` glyph; it never
  renders flags or notes. The bilingual edition also adds
  `pair-unreviewed`/`pair-flagged` to `div.pair` and marks the `.hu` cell (the
  English cell already has its own rule, and the columns layout has a
  divider). Flagged blocks get a `■` glyph and carry the note from
  `state/review.json` after the Hungarian cell; a block can be both
  unreviewed and flagged.
  `meta/review.css` is passed after the base stylesheet; `--no-mark` disables
  the whole decoration. Headings are never marked: a class on a `Header`
  copies onto the enclosing `<section>` and would mark the whole chapter. The
  glyph is the cue that survives e-ink and readers that ignore publisher CSS.
  `meta/epub.css` is a snapshot of pandoc 3.7.0.2's default `epub.css`, so
  adding `--css` does not drop the default typography.
- **Chapter files** are named `NN-idref.md` (spine order): `06-ch01.md`,
  `11-extra_bonus_chapter.md`, `17-bm03.md`. The 17 chapters / 513 segments
  are the current index. `status` shows titles.
- **Chapter selection** accepts the full name, the idref suffix, a numeric
  prefix, or a 1-based index (`book check ch01`).
- Non-content pages are included on purpose: praise page, copyright,
  dedication, foreword, postscripts, back matter. The publisher ads
  (`15-bm01`–`17-bm03`) are still in the index. If the user decides to drop
  them, add a `SKIP` set in `cmd_build` (build currently requires every indexed
  chapter) — do **not** delete `src/en` files, that would renumber ids.

## Gotchas

- `state/segments.json` is gitignored but required by every command. `make
  reindex` rebuilds it deterministically from `src/en/` (same ids/hashes).
- `extract --force` also rewrites `src/en/`; do not run it casually after
  translations exist. It will not touch `src/hu/`, but ids must stay stable.
- The extracted headers contain chapter numbers embedded in the heading text
  (`# 1 The Seven-Lesson Schoolteacher`); keep them in the translation.
- Pandoc's GFM writer escapes characters; run `book reindex` after manually
  editing `src/en/` is not supported (don't).
- Terminal width: `review` wraps to the current terminal; `COLUMNS` is
  respected via `shutil.get_terminal_size`.
- `sudo` is passwordless **only** for `/usr/bin/apt-get`, `/usr/bin/apt`,
  `/usr/bin/dpkg` (`/etc/sudoers.d/alendvai`). Everything else asks for a
  password. Tools installed: pandoc 3.7.0.2, EPUBCheck 5.4.0, OpenJDK 25.

## Current state (2026-10-23)

- Extraction done: 17 chapters, 513 segments, images extracted, metadata
  written. Smoke test: adopting the English files as a fake translation
  produced a clean EPUB (0 errors/warnings); test artifacts were removed.
- Model access verified: OpenCode Console is funded and works for
  `gpt-6.1-sol`/`gpt-6-sol`/`gpt-6-astra`/`claude-sonnet-5`
  (`gpt-5.6-sol`, `gemini-3.7-flash` unavailable; OpenAI has no credits).
- Test drafts in `drafts/`: 03-dedication (gpt-5.6-luna, gpt-6-luna),
  05-preface (gpt-5.6-luna, gpt-6-luna, gemini-4-argon, deepseek-v4-pro),
  04-foreword (gpt-6.1-sol — the first real chapter draft). All pass
  `book check`. The gpt-6.1 draft contained a literal `TODO: Hungarian title`
  from the glossary; the glossary row was fixed and the prompt now forbids
  placeholders.
- `meta/meta.yaml` still has the **English title** — set the Hungarian title.
- Glossary is a starter list, not curated; the full-book translation has not
  started. Terms and the book title now also come from the imported published
  translations (`refs/`), attributed in `meta/glossary.md`.
- Next: curate glossary → `make draft` for both models → `make review` →
  scan → build.
