# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Check the app's Lower Tanana words and quotations against the Lower Tanana Dene Dictionary PDF.

Usage:  python languages/lower_tanana/tools/check_ltdd.py path\\to\\LTDD.pdf
The PDF is not shipped with the app. Needs pypdfium2. Printed page n is PDF page n + 52.

1. Every Lower Tanana form with a page number (moon names and their other names, day names, moon, sun and season
   words, church words, place names) must appear on that printed page.
2. Every alphabet example word must appear somewhere in the dictionary.
3. Every passage in double quotes in a note whose source cites the LTDD must appear, ignoring case and
   punctuation, on one of the pages cited.
Prints the counts and any failures; exit code 1 on any failure.
"""
from __future__ import annotations

import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))   # the program folder
sys.path[:0] = [HERE, os.path.join(HERE, 'core')]
from languages.lower_tanana import lore  # noqa: E402
from languages.lower_tanana import words as lw  # noqa: E402
from languages.lower_tanana import places  # noqa: E402
from languages.lower_tanana import subsistence as sb  # noqa: E402

OFFSET = 52


def _clean(t: str) -> str:
    t = unicodedata.normalize("NFC", t.replace("\x02", "").replace("\u00ad", "").replace("\r", " "))
    t = re.sub(r"-\n(?=\w)", "", t)              # words broken across lines
    return re.sub(r"\s+", " ", t)


def _loose(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFC", t).lower()).strip()


def load(pdf_path: str) -> dict:
    import pypdfium2 as pdfium
    pdf = pdfium.PdfDocument(pdf_path)
    return {i + 1 - OFFSET: _clean(pdf[i].get_textpage().get_text_range()) for i in range(len(pdf))}


def forms() -> list:
    out = []
    for k in lw.LEAP_ORDER:
        m = lw.moon(k)
        out.append((m["lt"], m["page"], k))
        out += [(a, p, f"{k} (other name)") for a, _, p in m.get("alt", [])]
    out += [(w["lt"], w["page"], f"Day {w['n']}") for w in lw.WEEKDAYS]
    out += [(v[0], v[2], f"moon word {k}") for k, v in lw.MOON_WORDS.items()]
    out += [(v[0], v[2], f"sun word {k}") for k, v in lw.SUN_WORDS.items()]
    out += [(v["lt"], v["page"], f"season {k}") for k, v in lw.SEASONS.items()]
    out += [(w, p, "church word") for w, _, p in lore.CHURCH_WORDS]
    out += [(p["lt"], p["page"], "place") for p in places.PRESETS if p.get("lt")]
    out += [(w, p, "sky word") for w, p in lore.SKY_FORMS]
    out += [(w, p, "harvest word") for w, p in sb.FORMS]
    return out


def notes() -> list:
    rows = [r for v in sb.BY_MOON.values() for r in v] + list(sb.ROUND) + lore.SKY + lore.ECLIPSE
    rows += (lore.MOON_LORE + lore.STARS + lore.MORNING_STAR + lore.WEATHER_SIGNS + lore.SOLSTICE
             + lore.MONTHS_NOTE + lore.ECLIPSE_DENE + sb.PLANTS)
    rows += [n for k in lw.LEAP_ORDER for n in lw.moon(k)["notes"]]
    return [(r[-2], r[-1]) for r in rows]


def main(pdf_path: str) -> int:
    pages = load(pdf_path)
    loose = {p: _loose(t) for p, t in pages.items()}
    everything = " ".join(pages.values())
    fails = []
    fs = forms()
    for w, p, what in fs:
        w = unicodedata.normalize("NFC", w)
        t = pages.get(p, "")
        if w not in t and w.replace("-", " ") not in t:
            fails.append(f"form {w!r} ({what}) not on p. {p}")
    alpha = 0
    for letter, ex, _, _ in lw.ALPHABET:
        alpha += 1
        if unicodedata.normalize("NFC", ex) not in everything:
            fails.append(f"alphabet example {ex!r} ({letter}) not found")
    quotes = 0
    for text, src in notes():
        if "LTDD" not in src:
            continue
        pgs = [int(x) for x in re.findall(r"\b(\d{1,3})\b", src.split("LTDD", 1)[-1])]
        for q in re.findall(r'"([^"]+)"', text):
            quotes += 1
            if not any(_loose(q) in loose.get(p, "") for p in pgs):
                fails.append(f"quotation {q[:60]!r} not on pp. {pgs}")
    print(f"forms checked: {len(fs)}; alphabet examples: {alpha}; quotations: {quotes}; failures: {len(fails)}")
    for f in fails:
        print("  " + f)
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
