# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Check the Upper Tanana words and the quoted passages.

    python languages\\upper_tanana\\tools\\check_utwords.py                      structure only
    python languages\\upper_tanana\\tools\\check_utwords.py --src KEY=FILE ...   also find every quotation in its source text

Structure: every word has a standing; attested words cite a page of the Tetlin Dictionary (TD NV, TD V or
TD VS); composed and derived words list their parts, each part with a citation; every form is NFC and uses
straight apostrophes and the barred l (ł).

    python languages\\upper_tanana\\tools\\check_utwords.py --td FILE        also look for every attested form in a plain-text copy of the
                                                  dictionary (pdftotext output); the scan's OCR misreads hooks and
                                                  barred l, so the search ignores diacritics and lists misses for a
                                                  person to check against the page images.

Quotations: for each note in subsistence.py and lore.py whose source names Haynes and
Simeone 2007, Simeone 1990, Simeone 1998, Smith 2020, McKennan 1959 or Mishler and Simeone 2006 (McKennan's
journals), every passage in double quotes must appear (ignoring case, spacing and punctuation) in the plain text of
that source. Give the texts as  hs07=FILE  sim90=FILE  sim98=FILE  smith20=FILE  mck59=FILE  mck06=FILE
(pdftotext output).
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))   # the program folder
sys.path[:0] = [ROOT, os.path.join(ROOT, 'core')]

from languages.upper_tanana import lore  # noqa: E402
from languages.upper_tanana import subsistence as sb  # noqa: E402
from languages.upper_tanana import words as tw  # noqa: E402

KEYS = {"Haynes and Simeone 2007": "hs07", "Simeone 1990": "sim90", "Simeone 1998": "sim98", "Smith 2020": "smith20",
        "McKennan 1959": "mck59", "Mishler and Simeone 2006": "mck06"}


def loose(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def structure() -> list[str]:
    bad = []
    for w in tw.all_words():
        tag = f"{w['ut'] or w['gloss']!r}"
        if w["status"] not in tw.STATUS_LABEL:
            bad.append(f"{tag}: unknown standing {w['status']!r}")
        if w["status"] == "attested" and not re.match(r"(TD (NV|V|VS)|McKennan 1959) p\. \d+$", w["src"]):
            bad.append(f"{tag}: attested but no page cited")
        if w["status"] != "attested":
            parts = tw.PARTS.get(w["ut"])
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
    rows += [r[1:] for v in sb.UPPER.values() for r in v] + [r[1:] for r in sb.UPPER_LEAP] + list(sb.PLANT_USES)
    for m in tw.MOONS + [tw.LEAP]:
        rows += [(t, src) for t, src in m["notes"]]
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


def fold(s: str) -> str:
    """Lower case, no diacritics, ł as l, letters only: what survives the scan's OCR."""
    s = unicodedata.normalize("NFKD", s.lower().replace("ł", "l"))
    return re.sub(r"[^a-z]+", "", "".join(c for c in s if not unicodedata.combining(c)))


def td_misses(text: str) -> list[str]:
    """Attested forms not found (diacritics ignored) in the dictionary's OCR text."""
    t = fold(text)
    return sorted({w["ut"] for w in tw.all_words()
                   if w["status"] == "attested" and w["src"].startswith("TD") and fold(w["ut"]) not in t})


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", nargs="*", default=[], help="KEY=FILE, KEY one of " + ", ".join(KEYS.values()))
    ap.add_argument("--td", default="", help="plain text of the Tetlin Dictionary (pdftotext output)")
    a = ap.parse_args()
    bad = structure()
    if a.td:
        miss = td_misses(open(a.td, encoding="utf-8", errors="replace").read())
        print(f"Tetlin Dictionary OCR: {len(miss)} attested form(s) not found with diacritics ignored "
              "(check these against the page images; the OCR misreads letters):")
        for m in miss:
            print("   ", m)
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
