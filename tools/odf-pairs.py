#!/usr/bin/env python3
"""Derive aligned Hungarian/English essay text from a bilingual flat ODF file.

The translated essay is stored as alternating Hungarian and English
paragraphs. Paragraph styles are not reliable (LibreOffice reuses them), so
the split is done by language detection and then verified: the paragraphs must
alternate HU, EN, ... for the expected number of pairs. With --cross-check,
each English paragraph is compared against the blockquotes of a markdown copy
of the same translation, which catches extraction mistakes.

Usage:
  tools/odf-pairs.py SRC.fodt --hu OUT.hu.md --en OUT.en.md \
      [--pairs 17] [--cross-check SYNCED.md]

Exits non-zero without writing output when the structure does not match.
"""
import argparse
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from difflib import SequenceMatcher
from pathlib import Path

NS = {
    "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
    "style": "urn:oasis:names:tc:opendocument:xmlns:style:1.0",
    "fo": "urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0",
}
TEXT = "{%s}" % NS["text"]
OFFICE = "{%s}" % NS["office"]

HU_CHARS = set("áéíóöőúüű")
EN_STOP = {"the", "of", "and", "to", "in", "is", "that", "it", "for", "was",
           "with", "as", "on", "not", "you", "this", "are", "by", "have",
           "my", "we", "they", "their", "what", "when", "who", "would"}
HU_STOP = {"a", "az", "és", "hogy", "nem", "is", "meg", "egy", "van", "volt",
           "de", "már", "csak", "mint", "el", "fel", "ki", "be", "ami", "aki",
           "ez", "azt", "mert", "vagy", "még", "sem", "ha", "akkor", "minden",
           "nem", "kell", "lehet", "vagyok", "tanár"}


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(1)


def load_styles(root):
    """Return {style-name: {"italic": bool}} for automatic text styles."""
    out = {}
    auto = root.find(".//office:automatic-styles", NS)
    if auto is None:
        return out
    for st in auto:
        name = st.get("{%s}name" % NS["style"])
        if not name:
            continue
        props = st.find("style:text-properties", NS)
        italic = False
        if props is not None:
            italic = props.get("{%s}font-style" % NS["fo"]) == "italic"
        out[name] = {"italic": italic}
    return out


def para_markdown(el, styles):
    """Paragraph text with *emphasis* recovered from italic character styles."""
    parts = []

    def walk(node, italic):
        if node.text:
            parts.append((node.text, italic))
        for child in node:
            tag = child.tag.split("}")[-1]
            if tag == "span":
                name = child.get(TEXT + "style-name")
                it = styles.get(name, {}).get("italic", False) or italic
                walk(child, it)
            elif tag == "s":
                parts.append((" " * int(child.get(TEXT + "c", "1")), italic))
            elif tag == "tab":
                parts.append(("\t", italic))
            elif tag in ("line-break", "soft-page-break"):
                parts.append((" ", italic))
            else:
                walk(child, italic)
            if child.tail:
                parts.append((child.tail, italic))

    walk(el, False)

    # merge runs and emit markdown emphasis
    runs = []
    for text, italic in parts:
        if runs and runs[-1][1] == italic:
            runs[-1][0] += text
        else:
            runs.append([text, italic])
    out = []
    for text, italic in runs:
        if not italic:
            out.append(text)
            continue
        core = text.strip()
        if not core:
            out.append(text)
            continue
        lead = text[:len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        out.append(f"{lead}*{core}*{trail}")
    text = "".join(out)
    return re.sub(r"[ \t]+", " ", text.replace("\n", " ")).strip()


def paragraphs(path):
    root = ET.parse(path).getroot()
    styles = load_styles(root)
    body = root.find(".//office:text", NS)
    if body is None:
        die(f"{path}: no office:text element")
    out = []
    for el in body:
        if el.tag.split("}")[-1] not in ("p", "h"):
            continue
        text = para_markdown(el, styles)
        if text.strip():
            out.append(text)
    return out


def language(text):
    low = text.lower()
    words = re.findall(r"[a-záéíóöőúüű]+", low)
    hu = sum(1 for ch in low if ch in HU_CHARS)
    hu += 2 * sum(1 for w in words if w in HU_STOP)
    en = 2 * sum(1 for w in words if w in EN_STOP)
    return "hu" if hu > en else ("en" if en > hu else "?")


def strip_md(text):
    return re.sub(r"\s+", " ", text.replace("*", "")).strip()


def blockquotes(path):
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("> "):
            out.append(line[2:].strip())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--hu", required=True)
    ap.add_argument("--en", required=True)
    ap.add_argument("--pairs", type=int, default=17)
    ap.add_argument("--cross-check", metavar="MD")
    ap.add_argument("--min-ratio", type=float, default=0.999)
    args = ap.parse_args()

    paras = paragraphs(args.source)
    langs = [language(p) for p in paras]

    # find the first HU,EN alternation start
    start = None
    for i in range(len(paras) - 1):
        if langs[i] == "hu" and langs[i + 1] == "en":
            start = i
            break
    if start is None:
        die("no Hungarian/English paragraph pair found")
    hu, en = [], []
    i = start
    while (i + 1 < len(paras) and langs[i] == "hu"
           and langs[i + 1] == "en" and len(hu) < args.pairs):
        hu.append(paras[i])
        en.append(paras[i + 1])
        i += 2
    tail = i
    if tail + 1 < len(paras) and langs[tail] == "en":
        die(f"unexpected English paragraph after the last pair: "
            f"{paras[tail][:80]!r}")

    if len(hu) != args.pairs:
        die(f"expected {args.pairs} pairs, found {len(hu)}; "
            f"paragraph languages: {''.join(langs)}")
    if len(hu) != len(en):
        die("pair count mismatch")

    excluded = []
    for idx in list(range(0, start)) + list(range(tail, len(paras))):
        kind = "hu" if langs[idx] == "hu" else "en"
        excluded.append({"paragraph": idx, "lang": kind,
                         "text": paras[idx][:120]})

    worst = 1.0
    if args.cross_check:
        quotes = blockquotes(args.cross_check)
        if len(quotes) < len(en):
            die(f"cross-check: only {len(quotes)} blockquotes for "
                f"{len(en)} English paragraphs")
        for a, b in zip(en, quotes[:len(en)]):
            r = SequenceMatcher(None, strip_md(a), strip_md(b)).ratio()
            worst = min(worst, r)
        extra = len(quotes) - len(en)
        if extra:
            print(f"cross-check: {extra} trailing blockquote(s) not part of "
                  f"the essay (excluded)")
        if worst < args.min_ratio:
            die(f"cross-check failed: worst similarity {worst:.4f} "
                f"< {args.min_ratio}")

    Path(args.hu).write_text("\n\n".join(hu) + "\n", encoding="utf-8")
    Path(args.en).write_text("\n\n".join(en) + "\n", encoding="utf-8")

    print(f"pairs: {len(hu)}")
    print(f"cross-check: worst similarity {worst:.4f}"
          if args.cross_check else "cross-check: skipped")
    for e in excluded:
        print(f"excluded ¶{e['paragraph']} ({e['lang']}): {e['text']!r}")


if __name__ == "__main__":
    main()
