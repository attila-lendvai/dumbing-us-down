# Imported Hungarian translations

Published Hungarian translations of Gatto's texts, imported so they can be
used as a human reference point next to the model drafts.

## Layout

```
refs/<translator>/<text-slug>/
  meta.json          provenance: origin, translator, dates, hashes, project role
  source/            the verbatim original(s) — never edited
  hu.md              derived Hungarian text (one paragraph per block)
  en.md              derived English side, when the import carries one
  align/             (reserved) source→import block maps for in-book texts
```

`refs/*/*/meta.json` is the registry; there is no central index. `book refs`
scans the tree.

## The import rule

Every import is committed twice: the **verbatim original** under `source/`,
and the **derived** text produced from it. Nothing is edited in place.
`meta.json` records the origin (URL or path), author and translator,
publication and retrieval dates, the original file mtimes, and the `sha256`
of every source file; each derived file records `derived_from` (hash of its
source) and `derived_by` (the command that produced it). Network imports keep
the raw response (HTML/JSON), not just the extracted text. Contradictions and
missing material go to `refs/TODO.md`, never silently resolved.
`book refs verify` re-checks all of this.

## What is imported

| id | translator | text | role |
|---|---|---|---|
| `mohari/iskola-ellen` | Mohari András, 2013 | *Against School* (Harper's, 2003) | **in-book**: `11-extra_bonus_chapter` |
| `lendvai/felmondok-azt-hiszem` | Lendvai Attila | *I Quit, I Think* (WSJ, 1991-07-25) | extra (bilingual source) |
| `mohari/miert-nem-oktatnak` | Mohari András, 2013 | *Why Schools Don't Educate* (1990 acceptance speech) | extra |
| `foti/kiadoi-eloszo` | Fóti Péter, 2013 | publisher's foreword (David H. Albert, 1991) | extra |

Sources: `https://www.demokratikusneveles.hu/blog/<slug>/` for the three
Mohari/Fóti texts (fetched through the WordPress REST API; the site's URL
scheme changed when it moved to WordPress, so the slugs are recorded here
rather than the old links), and the translator's own bilingual working copy
for *I Quit, I Think* (Medium is only the published rendering).

Edition caveat: `english.epub` is the **2017 third edition**
(foreword by Zachary Slayback, afterword, postscript 2017). The imported
publisher's foreword is the **1991 first-edition** one; *Against School* is
not a chapter of the first edition either but is the book's "extra bonus
chapter" in this edition.

## Excluded material

Site matter is excluded from the derived text and listed under
`derived.hu.md.excluded` / `excluded_blocks`: deck lines (the site's
translation of a subtitle the EPUB does not print), `Forrás:`, `Fordította:`,
and trailing link lists. Translator credit lives in `meta.json`, not in the
text. The `I Quit, I Think` import also excludes the translator's own notes
and the closing attribution paragraph.

## Restructuring an in-book import

`mohari/iskola-ellen` is segmented the way the website segmented it: a deck
line, block quote markup, and paragraphs split or merged relative to the
book. `align/11-extra_bonus_chapter.json` maps every source block to the
import block(s) it comes from, and `tools/restructure.py` applies that map:

```bash
./tools/restructure.py refs/mohari/iskola-ellen/align/11-extra_bonus_chapter.json
./tools/restructure.py --check refs/mohari/iskola-ellen/align/11-extra_bonus_chapter.json
./tools/book check --model ref/mohari --version ext1 11-extra_bonus_chapter
```

The result is `drafts/ref__mohari--ext1/11-extra_bonus_chapter.md`, a normal
variant: `compare`, `review` and `adopt` treat it like a model draft. The
reflow is deterministic and changes no wording — it only strips or adds
quote markup and joins blocks where the source has one paragraph. Blocks
0-2 (the bonus-chapter heading, the essay title and the provenance note) have
no published counterpart and are authored in the map. The map covers every
import block exactly once, so a missed or duplicated block fails loudly.

Only `drafts/ref__*` is tracked in git (`.gitignore` ignores the rest of
`drafts/`): the variant is derived from a committed import and a committed
map, but unlike model output it is not reproducible by rerunning a prompt,
and it is what `compare`/`review` work against.

## Adding an import

1. Create `refs/<translator>/<slug>/meta.json` with `origin`, `derive`,
   `project` (kind `in-book` or `extra`, chapter, variant, version).
2. `book refs fetch <id>` for web sources (raw JSON into `source/`), or
   `book refs import <id> <file>...` for local files (verbatim copy with
   mtime preserved).
3. `book refs derive <id>`; inspect what was excluded.
4. `book refs verify`.

## Planned, not implemented

The three "extra" texts are candidates for a marked section appended after
the last chapter (`17-bm03`), each as its own chapter with its own English
side so the 1:1 structure and segment ids keep working. Their English
originals are tracked in `TODO.md`.
