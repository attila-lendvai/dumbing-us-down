#!/usr/bin/env python3
"""Assemble the translation prompt for tools/draft.sh.

The style guide and the glossary are inlined into the prompt text so the
model is guaranteed to receive them; the file paths are kept by the prompt
for anything that needs the full context. Fails loudly if a placeholder is
left unsubstituted, which would otherwise reach the model verbatim.

Usage: tools/make-prompt.py SOURCE OUTPUT PREVIOUS
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 4:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    src, dst, prev = sys.argv[1:4]
    text = (ROOT / "meta" / "translate-prompt.md").read_text(encoding="utf-8")
    values = {
        "{{STYLE}}": (ROOT / "meta" / "style.md").read_text(encoding="utf-8").strip(),
        "{{GLOSSARY}}": (ROOT / "meta" / "glossary.md").read_text(encoding="utf-8").strip(),
        "{{EXAMPLES}}": (ROOT / "meta" / "examples.md").read_text(encoding="utf-8").strip(),
        "{{SOURCE}}": src,
        "{{OUTPUT}}": dst,
        "{{PREVIOUS}}": prev,
    }
    for key, value in values.items():
        text = text.replace(key, value)
    leftover = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", text)))
    if leftover:
        print(f"unsubstituted placeholder(s): {', '.join(leftover)}",
              file=sys.stderr)
        return 1
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
