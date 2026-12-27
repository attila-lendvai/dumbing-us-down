# Fordítás: Elbutításunk - John Taylor Gatto

Az eredeti mű címe: *Dumbing Us Down*

Ez a repo tartalmazza a fordításhoz és az EPUB összeállításához
használt programokat, valamint magát a fordítást is.


# Státusz

Az eredeti angol bedolgozva (17 fejezet, 513 bekezdés). A szójegyzék
nagyjából kész, és build-elhető az egy piszkozat, aminek egyelőre egy
része gépi fordítás.

A gép által fordított vagy problémás bekezdések jelölve vannak a
végeredmény EPUB-ban is, és a fájl neve is mutatja, hogy az egyelőre
csak piszkozat.

A kézi ellenőrzés és szerkesztés itt tart:

```
$ make  status
./tools/book status
chapter                title                                    seg   rev  flag  state
01-fm01                Praise for John Taylor Gatto and Dum      49    49     0  reviewed
02-copyright           Copyright                                 16    16     0  reviewed
03-dedication          Dedication                                 4     4     0  reviewed
04-foreword            Foreword                                  28     4     0  reviewing
05-preface             Preface                                   16    16     2  reviewed
06-ch01                1 The Seven-Lesson Schoolteacher          57    42     3  reviewing
07-ch02                2 The Psychopathic School                 51    21     1  reviewing
08-ch03                3 The Green Monongahela                   52     0     0  —
09-ch04                4 We Need Less School, Not More           83     0     0  —
10-ch05                5 The Congregational Principle            49     0     0  —
11-extra_bonus_chapter EXTRA BONUS CHAPTER                       31     0     0  —
12-afterword           Afterword                                 27     0     0  —
13-postscript01        Postscript 2005                            8     0     0  —
14-postscript02        Postscript 2017                           12     0     0  —
15-bm01                Also Available                             8     0     0  —
16-bm02                ABOUT NEW SOCIETY PUBLISHERS              13     0     0  —
17-bm03                A Guide to Responsible Digital Readi       9     0     0  —

total 513 segments, 152 reviewed (29%), 6 flagged
context b22d133f: 7 draft dir(s), 77 chapter(s), 22 stale chapter(s)
```


# Hol?

Jelenleg a
[GitHub-on](https://github.com/attila-lendvai/dumbing-us-down) lehet
megtalálni a fordítás aktuális verzióját, és ott lehet javításokat
vagy hibákat jelenteni hozzá (_Pull Request_ vagy _Issue_ formájában).

Letöltés: [a release-eknél](releases/).


# Ki?

Lendvai Attila vagyok, és több dolog inspirált meg erre a fordításra:

 - társadalmunk jólétéért való aggodalmam,

 - felszólalni a védtelen és kiszolgáltatott embertársaim védelmében,
   aminek én is nagyon örültem volna, amikor még én magam is védtelen
   és kiszolgáltatott gyerekként vergődtem ebben az embertelen
   rendszerben,

 - Gatto személye előtti tiszteletemből,

 - és végül, de nem utolsó sorban egykori gimnáziumi tanárom, Bakondi
   Gábor tiszteletére, aki néha borzongva ugyan, de nagy bátorsággal
   és türelemmel hallgatja az oktatáskritikámat, ami sajnos ritkán
   tudja méltó módon visszaadni Gatto kifinomult gondolatait.


# Hogyan?

A könyv struktúráját megtartjuk egészen a bekezdések szintjéig a
fordításban is. Különböző programok segítik a fordítási folyamatot,
amelyek megtalálhatóak ebben a git repo-ban. LLM-ek segítségével
készült több gépi fordítás, amikből a `make review` folyamatban lehet
választani, majd kézzel átszerkeszteni az szerkesztést igénylő
mondatokat.

A build folyamat eredményeképpen készül egy magyar, és egy kétnyelvű
EPUB is, amelyben a tanulni vágyók, vagy a fordítást ellenörző olvasók
egy helyen láthatják a két verziót. A kétnyelvű verzió tartalmazza a
megjegyzeseimet azoknál a bekezdéseknél, ahol lehetne még javítani a
fordításon.

A fordítás megpróbál hű tükre lenni az eredeti szövegnek. Azon a
néhány helyen, ahol ez nem lehetséges, ott hagytam fordítói
megjegyzést a lábjegyzetben, és éltem a fodítói szabadságommal is,
hogy az eredeti szófordulat vagy metafóra hangulatát a magyar kultúra
kontextusában is értelmezhető képekkel helyettesítsem.

Könyvtárak:

 - `drafts/`: itt vannak az LLM-ek által lefordított verziók (plusz
   egy Mohári fordításnak az eredeti struktúrájához igazított
   verziója). Ezekből lehet mazsolázni, egymással és az eredetivel
   összehasonlítani a `make review` parancs segítségével.

 - `refs/`: az innen-onnan összegyűjtött, emberek által fordított
   cikkek, források.

Az paraméterek nélkül futtatott `make` kiírja a használati utasítást.

A `make epub` hozza létre a két EPUB-ot.


## Szükséges programok

`python3`, `pandoc`, `epubcheck` (Java), `make`, `git`, és a gépi
fordításokhoz `opencode` és egy fiók.


## Imported translations

Published Hungarian translations of Gatto's essays are imported under
`refs/<translator>/<slug>/`: the verbatim original in `source/`, the derived
text in `hu.md`/`en.md`, and a `meta.json` with origin, translator, dates and
`sha256` hashes. They are reference material, never adopted automatically.

```bash
make refs                            # what is imported, and in what state
make refs-check                      # verify hashes and derived_from
make context                         # the frozen translation context
make context-check                   # did any draft use a different context?
./tools/book refs derive <id>        # rebuild the derived text from the source
```

`refs/notes.md` documents the imports and the provenance rule;
`refs/TODO.md` lists the open human tasks (notably the missing English
originals).

## Terminology

`meta/glossary.md` is binding for every draft (`final`/`proposed`), with
`keep` for names, `open` for undecided terms, and `avoid:` for forbidden
renderings. Two tools keep it honest:

```bash
./tools/book terms coverage          # frequent source terms missing from it
./tools/book terms sidecars          # candidates the drafts reported
./tools/book terms check CH --model M --ref ID   # what each variant actually used
```

`tools/make-prompt.py` inlines the glossary and the style guide into the
translation prompt, so the model cannot miss them; `DRY_RUN=1 make draft ...`
prints the exact prompt without calling a model.

## How it works

- **Chapter = translation unit.** Each call reads the whole chapter, the
  glossary, the style guide, and the previous chapter for continuity.
- **Strict 1:1 structure.** One top-level source block (paragraph, heading,
  list, table, quote) → one Hungarian block of the same kind, same order.
  `book check` enforces it; the EPUB build refuses to run otherwise.
- **Segment ids** look like `06:017` (chapter:block) and are derived from the
  frozen English side, so they never shift when you edit Hungarian text.
- **Review state is a sidecar** (`state/review.json`), not markers in the
  book: reviewed or absent (= drafted). A segment is flagged when it carries a
  note; the note is an independent long-term annotation, not a review state.
- **Drafts per model and prompt version** (`drafts/<model>--p1/`). Adoption
  into `src/hu/` is explicit and refuses chapters with reviewed or flagged
  segments.

```
english.epub        source, never modified
src/en/             extracted chapters — FROZEN, do not edit
src/hu/             adopted translation; you edit this during review
drafts/             per-model drafts (tracked; used for piszkozat fills)
refs/               imported published translations (source + derived text)
meta/summaries.md   per-chapter summaries for continuity (context, not book text)
src/images/         extracted images (gitignored)
state/review.json   review progress (committed)
meta/               plan.md, style.md, glossary.md, meta.yaml, prompt
tools/              book (CLI), draft.sh, scan.sh
out/elbutitasunk-dumbing-us-down-gatto[-draft|-piszkozat].epub  build output (gitignored)
```

## Review

`make review` shows the next unreviewed segment with EN above and HU below.
Available drafts are shown as numbered variants; `v` toggles them. With no
model arguments, one draft per model is found automatically; `A=`–`D=` with
`make review` and `--version` select them explicitly. Picking a variant writes
just that block, creating a missing chapter from the chosen draft. Pass `CH`
for a chapter that is not adopted yet.

| key | action |
|---|---|
| `Enter` / `d` | mark reviewed, next |
| `n` / `→` / `↓` | next without marking |
| `p` / `←` / `↑` | previous |
| `s` | skip (same as next) |
| `f` | add/edit the note (empty clears it), no review change, stays put |
| `u` | clear this segment's review status (note kept) |
| `g` | jump to a segment id (`05:003`, `5:3`, or `003` for this chapter) |
| `e` | edit just this block in `$EDITOR` |
| `z` | undo the last content change |
| `v` | show or hide the draft variants |
| `1`–`9` | pick the numbered variant for this block |
| `SPACE` / `r` | re-read the chapter from disk (automatic when the file changes) |
| `[` / `]` | previous / next chapter |
| `F` | jump to the next flagged (noted) segment |
| `N` / `P` | jump to the next / previous unreviewed segment |
| `?` | help |
| `q` | quit (cursor is saved) |

Keys act immediately (no Enter needed, arrow keys included); only `f`, `g`
and the first-write confirmation ask for a line of input. Review progress and
the cursor live in `state/review.json`. Picking or editing a reviewed or
flagged block needs `FORCE=1` (`--force`); `MERGE=1` (`--merge`) skips the
first-write confirmation, and `ALLOW_REF=1` (`--allow-ref`) permits picking
from an imported translation.

Non-interactive: `book review --status`, `--done ID`, `--flag ID --note "note"`
(sets or clears the note only), `--reset ID` (clears the whole entry). `book review --static [variants…] [chapters…]` (or
`STATIC=1 make review`) prints the blocks and variants without changing
anything.

## CI and releases

GitHub Actions runs two workflows:

- **CI** (pushes to `main`, pull requests): regenerates the gitignored images
  and cover from `english.epub`, verifies that `src/en/` is unchanged, checks
  the adopted chapters, builds both editions twice and checks that the `.epub`
  checksums match (filling from the committed drafts when chapters are
  missing), and uploads them as a workflow artifact.
- **Release** (push of a signed `YYYY-MM-DD` tag): verifies the tag signature
  against the public key at <https://lendvai.name/attila.lendvai.aexpk>,
  builds both editions, checks their reproducibility, and publishes them as a
  release named after the tag, with a `.sha256` checksum for each. Moving or
  force-pushing the same tag replaces that release; the latest successful
  build wins.

A release needs every chapter either adopted in `src/hu/` or present in the
default model's drafts (all drafts are committed). Review may be incomplete:
those builds carry `-draft`, and missing chapters produce `-piszkozat`; both
are published.

The build embeds the release tag/version as OPF metadata (`schema:version`),
sets the edition date from the tag, uses a fixed `dc:identifier` per edition,
and appends the Hungarian colophon (`meta/colophon.md`, including the tag) to
both editions. Timestamps are derived from the tag/commit and the EPUB zip is
normalized, so rebuilding a tagged commit with the pinned toolchain produces
the same `.sha256` checksums. `BOOK_TAG=... make epub` overrides the version
metadata for a local build.

On the agent machine (no PGP key), `make tag` only creates a local unsigned
date tag marker; do not push it. On the signing machine with your PGP key, run:

```bash
make release                         # or: make release TAG=YYYY-MM-DD
```

`make release` fast-forwards `origin/main`, creates and verifies a signed date
tag, and force-pushes the tag to start the release workflow. It accepts
`TAG=`, `REMOTE=` (default `origin`) and `SIGNING_KEY=` (passed to `git tag
-u`). Re-running it replaces that day's release.

## Before translating

1. Curate `meta/glossary.md` — it is binding for the model. Keep the
   schooling/education distinction.
2. Set the Hungarian title in `meta/meta.yaml`.
3. Optionally refine `meta/style.md` (register, typography).

## Troubleshooting

- `state/segments.json missing` → `make reindex`.
- `book check` fails → paragraph/heading structure drifted; fix the file or
  delete the draft and re-draft that chapter (`FORCE=1 make draft …`).
- `make draft` skips a chapter → its draft exists; use `FORCE=1`.
- Changed the prompt or style guide → `make draft VERSION=p2 …` (do not mix
  prompt versions in one draft directory).
- `make epub` refuses → the selected `FILL`/`VERSION` has no draft for the
  listed chapters, or `book check` fails. Draft them, pass another
  `MODEL=...`, or use `FILL= make epub` once every chapter is adopted.
- **Never** run `make extract` (or `extract --force`) after translating: it
  rewrites `src/en/` and the segment ids.
- Publisher ads in the back matter (`15-bm01`–`17-bm03`) are included; ask
  before dropping them.

Design rationale and agent-oriented notes: `meta/plan.md`, `AGENTS.md`.
