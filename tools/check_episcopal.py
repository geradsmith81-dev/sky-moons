# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Compare episcopal_data.CALENDAR with the calendar pages of Lesser Feasts and Fasts 2024.

Usage:  python tools/check_episcopal.py path\\to\\LFF2024.pdf
The PDF is not shipped with the app (download it from www.episcopalcommonprayer.org). Needs pypdfium2.
Reads PDF pages 15-30, takes each numbered day line (with its continuation lines) under each month heading,
and compares it, ignoring spacing, with the app's names for that date (trial-use names in square brackets;
two names on one date are joined). Prints the number of rows, dates and differences; exit code 1 on any
difference. Text after the December list (the next section of the book) is cut off before comparing.
"""
from __future__ import annotations

import calendar
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import episcopal_data  # noqa: E402


def _norm(t: str) -> str:
    return re.sub(r"\s+", "", unicodedata.normalize("NFC", t))


def pdf_entries(pdf_path: str) -> dict:
    import pypdfium2 as pdfium
    pdf = pdfium.PdfDocument(pdf_path)
    text = "\n".join(pdf[i].get_textpage().get_text_range() for i in range(14, 30)).replace("\r", "")
    text = re.sub(r"^(The Calendar of the Church Year \d+|\d+ The Calendar of the Church Year)\s*$", "", text,
                  flags=re.M)
    stop = re.search(r"Concerning\s+the\s+Proper\s+for\s+the\s+Lesser\s+Feasts", text)
    if stop:
        text = text[:stop.start()]
    text = re.sub(r"^\s*The\s+Proper\s+for\s+the\s+Lesser\s+Feasts\s+\d+\s*$", "", text, flags=re.M)
    heads = [re.search(rf"^{name}\s*$", text, re.M) for name in calendar.month_name[1:]]
    out = {}
    for m, head in enumerate(heads, start=1):
        end = heads[m].start() if m < 12 else len(text)
        cur = None
        for line in text[head.end():end].split("\n"):
            line = line.strip()
            if not line:
                continue
            hit = re.match(r"^(\d{1,2})(?:\s+(.*))?$", line)
            if hit and (cur is None or int(hit.group(1)) > cur):
                cur = int(hit.group(1))
                out[(m, cur)] = hit.group(2) or ""
            elif cur is not None:
                out[(m, cur)] += " " + line
    return {k: v for k, v in out.items() if v.strip()}


def main(pdf_path: str) -> int:
    pdf = pdf_entries(pdf_path)
    app: dict = {}
    for m, d, name, trial in episcopal_data.CALENDAR:
        app.setdefault((m, d), []).append(f"[{name}]" if trial else name)
    diffs = [(k, " ".join(app.get(k, [])), pdf.get(k, "")) for k in sorted(set(app) | set(pdf))
             if _norm(" ".join(app.get(k, []))) != _norm(pdf.get(k, ""))]
    print(f"app rows: {len(episcopal_data.CALENDAR)}; dates in app: {len(app)}; dates in PDF: {len(pdf)}; "
          f"differences: {len(diffs)}")
    for k, a, b in diffs:
        print(f"  {k}: app={a!r}\n  {' ' * len(str(k))}  pdf={b!r}")
    return 1 if diffs else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
