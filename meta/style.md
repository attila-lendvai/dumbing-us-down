# Hungarian style guide

Book: *Dumbing Us Down* — nonfiction essays on schooling, first-person,
argumentative, with short punchy sentences and frequent lists/rhetorical
questions. Preserve that voice: do not smooth the author into neutral
textbook prose.

Gatto's thesis: compulsory institutional schooling is not education. Its real
curriculum — the seven lessons of confusion, class position, indifference,
dependence, provisional self-esteem and surveillance — trains children to
obey, to distrust their own judgment and to accept their place, and makes
them easier to manage rather than more capable. Real education is
self-directed and grows from privacy, choice and freedom from surveillance;
teaching is sculpture, not painting: removing obstacles, not adding material.
The book is a polemic by a former New York City teacher addressed to parents
and citizens, not a neutral pedagogical survey; keep its deliberately
provocative stance where the source has it. Keep the distinctions the book
relies on visible — `schooling` vs. `education`, schooling vs.
teaching/learning — and use the glossary for decided terms. This paragraph is
orientation for ambiguous wording, not text to translate: never add its
claims or explanations to the Hungarian.

## Language and register

- Hungarian (Hungary), standard orthography, `helyesiras.mta.hu` rules.
- Formal, essayistic register; first person singular stays first person.
- Address the reader with formal (**magázó**) verb forms, but do not insert
  the pronoun `Ön` unless the sentence is ambiguous without it: the verb
  ending already carries the formality. First person plural (`we`) stays `mi`.
- Maxims addressed to the pupil (the seven lessons, advice to children) are
  impersonal: `nincs magánélet`, not `Ön` and not `te`.
- Do not add hedges or explanations to the running text. No content may be
  added or omitted, except the bibliographic additions under "Publication
  titles" and the translation-related footnotes described under "Footnotes".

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
- Dashes: spaced en dash ` – ` for parenthetical breaks and appositions in
  running text (convert English em dashes there). The em dash `—` is the
  normal Hungarian dash at the start of an attribution (`— Howard Zinn`) and
  in headings where the source uses it (`## — I —`). Hyphen `-` only in
  compounds; ranges with en dash (`1992–2017`).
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
  result in `meta/glossary.md` when the work recurs. Put the reference
  inline and the definition after the last block of the chapter; a definition
  is not a block, so the 1:1 rule is unaffected. Record the source you used
  in the sidecar (see "Footnotes"); without a recorded source, omit the
  footnote and keep the English title in parentheses only.
- Footnote labels must be unique across the whole book, because pandoc merges
  the chapters into one document: use `[^ch11-1]`, never `[^1]`. Duplicate
  labels fail EPUB validation.
- The publisher note is one of the two permitted footnotes; see "Footnotes".
- If no official edition exists, do not invent a publisher note: keep the
  source's own parenthetical publisher/year as written.
- Periodicals (`Harper’s`, `The Wall Street Journal`) and institutions keep
  their original names; no footnote unless an official Hungarian edition of
  the periodical is meant.

## Footnotes

Two kinds of footnote are allowed, and nothing else:

1. **Bibliographic**: the publisher (and year) of an official Hungarian
   edition of a cited work, described under "Publication titles". Only when
   that edition was actually found and its source (a catalogue URL, publisher
   page, or ISBN) is recorded in the sidecar. If no source can be recorded,
   add no footnote: keep the source's own parenthetical publisher/year as
   written.
2. **Translation-related**: an explanation the reader needs and the text
   cannot carry — wordplay or a pun that does not survive, a culture-specific
   reference, a term with no Hungarian equivalent, or the historical
   background of an allusion (for example the congregational principle).

Rules:

- One or two sentences, factual, in Hungarian. Never interpret, evaluate, or
  add context the author did not imply.
- A note is a last resort. Prefer a transparent translation; never use a note
  to explain what the sentence already says.
- Notes about the translation itself (wordplay, an untranslatable term) start
  with `Fordítói megjegyzés:`. Historical or factual notes state the fact
  directly.
- Use a chapter-scoped label (`[^ch11-1]`, never `[^1]`), put the reference
  inline where it belongs, and the definition after the last block of the
  chapter. A definition is not a block: the 1:1 rule is unaffected.
- Duplicate labels across chapters fail EPUB validation.
- Every bibliographic footnote needs a line in the sidecar
  (`OUTPUT + ".glossary"`), one per note:
  `footnote: <original title> | <publisher, year> | source: <URL or ISBN>`
  No sidecar line, no footnote. This is what makes the note verifiable; an
  unsourced publisher/year is treated as a fabrication.
- Translation-related notes need no source line.

## Copyright page

- Keep the bibliographic block in English: the CIP record, ISBNs, LAC data,
  the original title and the English chapter titles. It documents the original
  edition and satisfies the original-titles rule.
- Translate the publisher prose around it: the copyright notice, ordering
  information, and the mission statement.
- Append the translator credit to the first block, as
  `Fordította: Lendvai Attila.` Do not add a block: the 1:1 structure applies
  to this chapter too.

## Terminology

- Follow `meta/glossary.md` exactly: `final` and `proposed` are binding,
  `keep` stays in English, `open` means the term is not decided yet (choose
  the most natural Hungarian and report it in the sidecar, never leave English
  in the running text), and renderings after `avoid:` are forbidden.
- A term counts as recurring if it occurs at least twice in the chapter or at
  least three times across the book. If a recurring term is missing, choose the
  most natural established Hungarian pedagogical term and write the candidate
  to the sidecar file `OUTPUT + ".glossary"` (one line: `EN → HU — context`).
  Do not record one-off words or phrases; a single occurrence needs no
  book-wide consistency. Never put notes in the chapter text.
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
- Never put the original title in a heading: chapter headings are translated
  cleanly, and the original chapter titles are printed on the copyright page
  (which keeps its bibliographic block in English).

## What not to translate

- Code, file names, CLI flags, URLs, e-mail addresses, ISBNs.
- Names of people and institutions (unless the glossary says otherwise).
- English that the text itself is about: etymology, a phrase being parsed, a
  slogan quoted as a slogan. Quotations of people and texts are translated;
  when the English must stay, keep it in quotation marks inside the paragraph.
