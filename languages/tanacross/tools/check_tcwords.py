# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Check the Tanacross words and the quoted passages.

    python languages\\tanacross\\tools\\check_tcwords.py                      structure only
    python languages\\tanacross\\tools\\check_tcwords.py --src KEY=FILE ...   also find every quotation in its source text

Structure: every word has a standing; attested words cite a McRoy 1973 page or a Tanacross Learners'
Dictionary (TLD) entry; composed and
derived words list their parts, each part with a citation; every form is NFC and uses
straight apostrophes and the barred l (ł).

Quotations: for each note in subsistence.py and lore.py whose source names Haynes and
Simeone 2007, Simeone 1990, Simeone 1998 or Smith 2020, every passage in double quotes
must appear (ignoring case, spacing and punctuation) in the plain text of that source.
Give the texts as  hs07=FILE  sim90=FILE  sim98=FILE  smith20=FILE  (pdftotext output).
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))   # the program folder
sys.path[:0] = [ROOT, os.path.join(ROOT, 'core')]

from languages.tanacross import lore  # noqa: E402
from languages.tanacross import subsistence as sb  # noqa: E402
from languages.tanacross import words as tw  # noqa: E402

KEYS = {"Haynes and Simeone 2007": "hs07", "Simeone 1990": "sim90", "Simeone 1998": "sim98", "Smith 2020": "smith20"}


def loose(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def structure() -> list[str]:
    bad = []
    for w in tw.all_words():
        tag = f"{w['tc'] or w['gloss']!r}"
        if w["status"] not in tw.STATUS_LABEL:
            bad.append(f"{tag}: unknown standing {w['status']!r}")
        if w["status"] == "attested" and not re.search(r"(\bp\. \d|TLD ')", w["src"]):
            bad.append(f"{tag}: attested but no page cited")
        if w["status"] != "attested":
            parts = tw.PARTS.get(w["tc"])
            if not parts:
                bad.append(f"{tag}: {w['status']} but no parts listed")
            for part, cite in parts or []:
                if not cite:
                    bad.append(f"{tag}: part {part!r} has no citation")
    for s in tw.all_strings():
        if not unicodedata.is_normalized("NFC", s):
            bad.append(f"{s!r}: not NFC")
        if re.search("[‘’ʼɬ\\[\\]]", s):
            bad.append(f"{s!r}: curly apostrophe, ɬ or bracket")
    return bad


def notes():
    rows = list(sb.ROUND) + [r[1:] for v in sb.BY_MONTH.values() for r in v] + [r[1:] for r in sb.LEAP]
    rows += list(lore.SKY) + list(lore.CHURCH_HISTORY) + list(lore.ORTHODOX_HISTORY)
    return rows


def quotes(texts: dict[str, str]) -> tuple[int, list[str]]:
    n, bad = 0, []
    for text, src in notes():
        keys = [v for k, v in KEYS.items() if k in src and v in texts]
        if not keys:
            continue
        for q in re.findall(r'"([^"]+)"', text):
            n += 1
            if not any(loose(q) in texts[k] for k in keys):
                bad.append(f"not found in {src}: {q[:70]}")
    return n, bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", nargs="*", default=[], help="KEY=FILE, KEY one of " + ", ".join(KEYS.values()))
    a = ap.parse_args()
    bad = structure()
    print(f"words: {len(tw.unique_words())} forms checked")
    texts = {}
    for kv in a.src:
        k, _, f = kv.partition("=")
        texts[k] = loose(open(f, encoding="utf-8", errors="replace").read())
    if texts:
        n, qbad = quotes(texts)
        print(f"quotations: {n} checked")
        bad += qbad
    for b in bad:
        print("PROBLEM:", b)
    print("all good" if not bad else f"{len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
