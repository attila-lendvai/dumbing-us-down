# Hungarian style guide

Book: *Dumbing Us Down* — nonfiction essays on schooling, first-person,
argumentative, with short punchy sentences and frequent lists/rhetorical
questions. Preserve that voice: do not smooth the author into neutral
textbook prose.

## Language and register

- Hungarian (Hungary), standard orthography, `helyesiras.mta.hu` rules.
- Formal, essayistic register; first person singular stays first person.
- Direct address to the reader: **magázás** (`Ön`), unless the source clearly
  speaks to a group in first person plural (`we`), which stays `mi`.
- Do not add hedges, explanations, or translator notes. No content may be
  added or omitted.

## Sentences and paragraphs

- English run-ons may be split into several Hungarian sentences; sentence
  boundaries are free.
- **Paragraph/block boundaries are not free**: one source block → one target
  block, same kind and order (strict 1:1). Never merge or split paragraphs,
  list items, headings, tables or block quotes.
- Prefer active constructions; avoid `-ódik/-ődik` passives and
  `történik`-constructions where an agent exists.
- Avoid noun-heavy German-style compounds and overlong premodifier chains
  (`a ... -ról szóló ... -nak a ...`); recast as clauses.
- Keep the author's repetition and anaphora; do not "improve" rhetoric.

## Typography

- Quotation marks: primary `„…”`, nested `»…«`. Convert English `“…”`.
  Do not use `"`.
- Dashes: spaced en dash ` – ` for parenthetical breaks and appositions
  (convert English em dashes); hyphen `-` only in compounds.
- Ellipsis: `…` (single character), no spaces around it.
- Numbers: thousands separated by a space or unbroken (`1 000`), decimal
  comma (`3,5`); ranges with en dash (`1992–2017`).
- Dates: `2017. április 3.`; decades `1990-es évek`.
- Percent: `15%` (no space). Currency and units keep a non-breaking space.
- Book/film titles in italics. See "Publication titles" below for the title
  and original-title rules.
- Abbreviations: expand on first use (`USA` → `Egyesült Államok (USA)`).
- Do not break URLs, ISBNs, e-mail addresses, or code.

## Publication titles

- Translate the title of a published work (book, essay, article, film) into
  Hungarian. After its first mention in the chapter, give the original title
  in parentheses: *A tömegoktatás fegyverei* (*Weapons of Mass Instruction*).
  Keep the original in italics inside the parentheses.
- Before translating a title, look for an official Hungarian edition. If one
  exists, use its published title exactly, still give the original in
  parentheses, and add a footnote naming the publisher (and year):
  `… *Elbutításunk* (*Dumbing Us Down*)[^ch11-1]` with
  `[^ch11-1]: New Society Publishers, 2017.`
  Check `moly.hu`, `libri.hu` and the national library catalogue; record the
  result in `meta/glossary.md` when the work recurs.
- Footnote labels must be unique across the whole book, because pandoc merges
  the chapters into one document: use `[^ch11-1]`, never `[^1]`. Duplicate
  labels fail EPUB validation.
- A publisher footnote is the only permitted addition to the text; it is
  bibliographic data, not a translator's note.
- If no official edition exists, do not invent a publisher note: keep the
  source's own parenthetical publisher/year as written.
- Periodicals (`Harper’s`, `The Wall Street Journal`) and institutions keep
  their original names; no footnote unless an official Hungarian edition of
  the periodical is meant.

## Terminology

- Follow `meta/glossary.md` exactly. If a term is missing, choose the most
  natural established Hungarian pedagogical term, add it to the glossary in
  your head — and list it in `TODO-glossary` at the end of the chapter output
  (one line per term: `EN → HU (context)`), so it can be merged afterwards.
- Keep the schooling/education distinction visible: `schooling` and
  `education` must not collapse into the same Hungarian word.
- Proper names: keep original spelling; Hungarian name order is **not** used
  for foreign names (`John Taylor Gatto`, not `Gatto John Taylor`).
- US institutions keep their English name on first mention with a short
  Hungarian gloss, then the gloss alone.

## Headings

- Sentence case (only the first word and proper nouns capitalized), no
  trailing period. Heading numbers (`1`, `2`, …) stay at the start.
- No added headings or subheadings.

## What not to translate

- Code, file names, CLI flags, URLs, e-mail addresses, ISBNs.
- Names of people and institutions (unless the glossary says otherwise).
- Quoted English text that is explicitly presented as English wording.
