#!/usr/bin/env bash
# Whole-book terminology/consistency scan over the adopted Hungarian text.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
MODEL="${MODEL:-opencode-go/gpt-5.6-luna}"

mkdir -p state
opencode run --auto -m "$MODEL" --title "consistency scan" \
"Read meta/glossary.md, meta/style.md and every file in src/hu/.

Write a consistency report to state/scan.md, in Hungarian, with one section per
problem type:

1. Glossary violations: terms that should follow meta/glossary.md but do not.
2. Inconsistent renderings: the same English term translated differently in
   different chapters (list the variants and where).
3. Register/typography slips: tegezés instead of magázás, English-style
   quotation marks or dashes, decimal points, title-case headings.
4. Untranslated leftovers: English sentences, headings, or list items that
   slipped through.

For every finding give: chapter file, a short quoted Hungarian fragment, and
the suggested fix. Be terse, no praise, no summary of the book. Do not modify
any file in src/hu/."

echo "wrote state/scan.md"
