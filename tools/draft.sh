#!/usr/bin/env bash
# Translate chapters with one model into drafts/<model>--<version>/.
# Usage: MODEL=opencode-go/gpt-5.6-luna tools/draft.sh [chapter ...]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

MODEL="${MODEL:?usage: MODEL=provider/model tools/draft.sh [chapter ...]}"
VERSION="${PROMPT_VERSION:-p2}"
OUT="drafts/${MODEL//\//__}--${VERSION}"

if [ "$#" -gt 0 ]; then
  chapters=("$@")
else
  mapfile -t chapters < <(find src/en -maxdepth 1 -name '*.md' -printf '%f\n' | sort)
fi

for ch in "${chapters[@]}"; do
  ch="${ch%.md}"
  src="src/en/${ch}.md"
  dst="${OUT}/${ch}.md"
  [ -f "$src" ] || { echo "!! missing $src"; exit 1; }

  if [ -f "$dst" ] && [ -z "${FORCE:-}" ]; then
    echo "== $ch: already drafted ($dst), skipping"
    continue
  fi

  # continuity: prefer the adopted (reviewed) previous chapter, else the draft
  prev=""
  prev_name="$(find src/en -maxdepth 1 -name '*.md' -printf '%f\n' | sort \
    | grep -B1 -x "$(basename "$src")" | head -1)"
  if [ -n "$prev_name" ] && [ "$prev_name" != "$(basename "$src")" ]; then
    for cand in "src/hu/${prev_name}" "${OUT}/${prev_name}"; do
      if [ -f "$cand" ]; then prev="$cand"; break; fi
    done
  fi

  echo "== $ch → $dst  ($MODEL)"
  prompt="$("$ROOT/tools/make-prompt.py" "$src" "$dst" "${prev:-none}")"
  if [ -n "${DRY_RUN:-}" ]; then
    digest="$(./tools/book context | sed -n 's/^digest: //p')"
    printf '%s\n' "$prompt"
    echo "== $ch: DRY_RUN, prompt printed above ($(printf '%s' "$prompt" | wc -l) lines), context ${digest:0:12}"
    continue
  fi
  mkdir -p "$OUT"
  ./tools/book context --write --model "$MODEL" --version "$VERSION" \
    --chapter "$ch" --previous "${prev:-none}"
  opencode run --auto -m "$MODEL" --title "translate ${ch}" "$prompt"

  if [ ! -s "$dst" ]; then
    echo "!! $MODEL produced no output for $ch"
    exit 1
  fi

  if ! ./tools/book check --model "$MODEL" --version "$VERSION" "$ch"; then
    echo "!! structure mismatch — running one repair pass"
    opencode run --auto -m "$MODEL" --title "repair ${ch}" \
      "The Hungarian translation at $dst does not have the same top-level block structure as the English source at $src. Run \`./tools/book check --model $MODEL --version $VERSION $ch\` to see the mismatches, then rewrite $dst so each source block has exactly one target block of the same kind and order. Do not change the wording otherwise. Do not add notes to the file."
    ./tools/book check --model "$MODEL" --version "$VERSION" "$ch"
  fi
done
