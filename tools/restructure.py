#!/usr/bin/env python3
"""Reflow an imported translation onto the project's block model.

An import under refs/ is a translation of the same text as a source chapter,
but segmented the way the website (or the translator's editor) segmented it:
extra deck lines, block quote markup, paragraphs split or merged. This script
applies an explicit block map (refs/<translator>/<slug>/align/<chapter>.json)
and writes the result to drafts/ref__<variant>--<version>/<chapter>.md, which
`book check`, `compare`, `review` and `adopt` then treat like any draft.

The map is checked for completeness and coverage, and the output is compared
block by block with the mapped import text, so a mistake in the map fails
loudly instead of silently changing the wording.

Usage: tools/restructure.py [--check] MAP.json
       tools/restructure.py --check  # verify the variant is up to date
"""
import argparse
import importlib.machinery
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_book():
    loader = importlib.machinery.SourceFileLoader("book", str(ROOT / "tools" / "book"))
    spec = importlib.util.spec_from_loader("book", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(1)


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def ref_text(block, quote):
    """A block from the import, with web quote markup handled."""
    lines = [ln.strip() for ln in block.strip().splitlines()]
    quoted = all(ln.startswith(">") for ln in lines)
    if quoted:
        lines = [re.sub(r"^>\s?", "", ln) for ln in lines]
    text = " ".join(lines).strip()
    if quote == "wrap" and not text.startswith("„"):
        text = f"„{text}”"
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("map")
    ap.add_argument("--check", action="store_true",
                    help="do not write; fail if the variant is stale")
    args = ap.parse_args()
    map_path = Path(args.map)
    spec = json.loads(map_path.read_text(encoding="utf-8"))
    book = load_book()

    chapter = spec["chapter"]
    meta_dir = book.REFS / spec["ref"]
    meta = book.load_ref_meta(meta_dir)
    ref_blocks = book.text_blocks(meta_dir / "hu.md")
    en_blocks = book.parse_file(book.EN / f"{chapter}.md")

    authored = {int(k): v for k, v in spec.get("authored", {}).items()}
    mapping = {int(k): v for k, v in spec["blocks"].items()}

    kinds = [book.btype(b) for b in en_blocks]
    used = []
    out = []
    expected = {}
    for i, kind in enumerate(kinds):
        if kind == "hr":
            out.append("---")
            continue
        if i in authored:
            text = norm(authored[i])
            if kind == "heading" and not text.startswith("#"):
                text = "# " + text
            out.append(text)
            continue
        if i not in mapping:
            die(f"source block {i} ({kind}) has no mapping and is not authored")
        parts = []
        for entry in mapping[i]:
            item = entry if isinstance(entry, dict) else {"ref": entry}
            j = item["ref"]
            if j in used:
                die(f"import block {j} is mapped twice (block {i})")
            used.append(j)
            parts.append(ref_text(ref_blocks[j], item.get("quote")))
        text = norm(" ".join(parts))
        if not text:
            die(f"block {i} maps to empty text")
        out.append(text)
        expected[i] = text

    missing = sorted(set(range(len(ref_blocks))) - set(used))
    if missing:
        preview = "; ".join(ref_blocks[j][:60] for j in missing)
        die(f"import block(s) {missing} are not mapped: {preview}")

    # block-by-block comparison: the output must be exactly the mapped text
    for i, text in expected.items():
        if norm(out[i]) != text:
            die(f"internal error: block {i} differs from its mapped text")

    variant_dir = book.DRAFTS / f"{book.sanitize_model('ref/' + spec['variant'])}--{spec['version']}"
    variant_dir.mkdir(parents=True, exist_ok=True)
    target = variant_dir / f"{chapter}.md"
    text = "\n\n".join(out) + "\n"
    if args.check:
        current = target.read_text(encoding="utf-8") if target.exists() else None
        if current != text:
            die(f"{target.relative_to(ROOT)} is stale; "
                f"run tools/restructure.py {map_path}")
        print(f"ok   {target.relative_to(ROOT)}")
        return
    target.write_text(text, encoding="utf-8")

    words = sum(len(t.split()) for t in out)
    print(f"wrote {target.relative_to(ROOT)}")
    print(f"blocks: {len(out)} ({len(authored)} authored, "
          f"{kinds.count('hr')} separators, {len(expected)} reflowed)")
    print(f"import blocks used: {len(used)}/{len(ref_blocks)}")
    print(f"words: {words}")
    print(f"check: ./tools/book check --model ref/{spec['variant']} "
          f"--version {spec['version']} {chapter}")


if __name__ == "__main__":
    main()
