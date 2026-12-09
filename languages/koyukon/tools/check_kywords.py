# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Check the Koyukon words and the quoted passages.

    python languages\\koyukon\\tools\\check_kywords.py                       structure only
    python languages\\koyukon\\tools\\check_kywords.py --src KEY=FILE ...    also find every quotation in its source text

Structure: every word has a standing and cites a KAD page; derived and composed forms list their parts.
Quotations: every passage in double quotes in subsistence.py and lore.py whose source is Loyens 1966 (KEY loy),
Gudgel-Holmes 1991 (gh) or KAD (kad) is looked for in a plain-text copy of that source, ignoring line breaks,
hyphenation and case. OCR errors in the copies (for example 'Nuiato' for 'Nulato') show up as misses and must be
checked by eye against the page images.
"""
from __future__ import annotations

import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))   # the program folder
sys.path[:0] = [ROOT, os.path.join(ROOT, 'core')]

from languages.koyukon import words as tw  # noqa: E402
from languages.koyukon import lore  # noqa: E402
from languages.koyukon import subsistence as sb  # noqa: E402

KEYS = {"Loyens 1966": "loy", "Gudgel-Holmes 1991": "gh", "KAD": "kad"}


def norm(s: str) -> str:
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.sub(r"\s+", " ", s).lower().strip()


def rows():
    out = list(sb.ROUND) + list(sb.PLANT_USES) + [(t, s) for n in sb.NOTES.values() for _, t, s in n]
    for name in ("SKY", "MOON_SIGNS", "SOLSTICE", "ECLIPSE", "CATHOLIC_HISTORY", "CHURCH_HISTORY", "ORTHODOX_HISTORY"):
        out += list(getattr(lore, name))
    return out


def structure() -> int:
    bad = 0
    for w in tw.all_words():
        if w["status"] not in tw.STATUS_LABEL or not re.match(r"KAD pp?\. \d", w["src"]):
            print("bad source:", w["ut"], w["src"]); bad += 1
        if w["status"] != "attested" and w["ut"] not in tw.PARTS:
            print("no parts:", w["ut"]); bad += 1
    return bad


def quotes(srcs: dict) -> int:
    texts = {k: norm(open(p, encoding="utf-8", errors="replace").read()) for k, p in srcs.items()}
    miss = 0
    for text, src in rows():
        key = next((v for k, v in KEYS.items() if src.startswith(k)), None)
        if key not in texts:
            continue
        for q in re.findall(r'"([^"]{12,})"', text):
            parts = [p.strip(" .,;") for p in q.split("...")]
            if not all(norm(p) in texts[key] for p in parts if len(p) > 8):
                print(f"not found in {key}: {q[:90]}"); miss += 1
    return miss


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", nargs="*", default=[], help="KEY=FILE (loy, gh, kad)")
    a = ap.parse_args()
    bad = structure()
    print(f"structure: {len(tw.unique_words())} forms, {bad} problem(s)")
    if a.src:
        miss = quotes(dict(x.split("=", 1) for x in a.src))
        print(f"quotations: {miss} not found (check these by eye against the page images)")


if __name__ == "__main__":
    main()
