# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Check the app's Middle Tanana words and quotations against the Middle Tanana lexicon (and Smith 2022).

Usage:  python languages/middle_tanana/tools/check_mtlex.py path\\to\\MTlexicon-current-july10.lex [path\\to\\Smith_GiftofMiddleTanana.txt
        [path\\to\\Cannon_2021.txt [path\\to\\Mishler_1986.txt]]]   (text files extracted from the PDFs)
Neither file is shipped with the app.

1. Every attested form with a line number (moon names and their other names, day, moon, sun and season words,
   church words, alphabet examples) must be written on that line of the lexicon or within the next three lines.
2. Every composed or derived form must have its attested parts listed in words.PARTS, and each part must be
   written within three lines of the line given for it. A composed or derived form must NOT be written anywhere
   in the lexicon as a whole entry; if it is, it should be marked attested instead (reported as a note).
3. Every passage in double quotes in a note whose source cites "MT lexicon l. N" (or "ll. N-M") must appear,
   ignoring case, spacing and punctuation, within three lines of a cited line.
4. If the Smith text is given: every passage in double quotes in a note whose source cites "Smith 2022" must
   appear in it, ignoring case, spacing, punctuation and line breaks.
5. If the Cannon or Mishler text is given: the same for notes citing "Cannon 2021" or "Mishler 1986" (a note
   citing Mishler 1986 has its quotations looked for in Mishler, even when it also cites the lexicon).
6. No note citing only Andrews 1975 may contain double quotes (the Andrews text is an OCR copy).
Prints the counts and any failures; exit code 1 on any failure.
"""
from __future__ import annotations

import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))   # the program folder
sys.path[:0] = [HERE, os.path.join(HERE, 'core')]
from languages.middle_tanana import lore  # noqa: E402
from languages.middle_tanana import words as mw  # noqa: E402
from languages.middle_tanana import places  # noqa: E402
from languages.middle_tanana import subsistence as sb  # noqa: E402

NEAR = 3


def _norm(t: str) -> str:
    t = unicodedata.normalize("NFC", t).replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", t).strip()


def _loose(t: str) -> str:
    # PDF text keeps a hyphen at a line break as \x02 (or a soft hyphen, \xad): join the word again.
    t = unicodedata.normalize("NFC", t).lower().replace("-\n", "").replace("\x02", "").replace("\xad", "")
    return re.sub(r"[^\w']+", " ", t).replace("'", "").strip()


def _lines(src: str) -> list[int]:
    """Line numbers cited in a source string: 'l. 123', 'll. 12, 34', 'll. 100-104'."""
    out = []
    for m in re.finditer(r"\bll?\. ([\d,\- ]+)", src):
        for part in m.group(1).split(","):
            part = part.strip()
            if "-" in part:
                a, b = part.split("-", 1)
                if a.strip().isdigit() and b.strip().isdigit():
                    out += list(range(int(a), int(b) + 1))
            elif part.isdigit():
                out.append(int(part))
    return out


def _window(lex: list[str], line: int) -> str:
    return " ".join(lex[max(0, line - 1):line - 1 + NEAR + 1])


def forms() -> list[tuple[str, int, str]]:
    out = []
    for w in mw.all_words():
        if w["status"] == "attested" and w["line"]:
            out.append((w["mt"], w["line"], "word"))
    out += [(w, ln, "church word") for w, _, ln in lore.CHURCH_WORDS]
    out += [(ex, ln, f"alphabet {a}") for a, ex, _, ln, _ in mw.ALPHABET]
    out += [(p["mt"], p["line"], "place") for p in places.PRESETS if p.get("mt") and p.get("line")]
    return out


def quoted_notes() -> list[tuple[str, str]]:
    rows = list(sb.ROUND) + list(sb.PLANTS) + [(t, s) for notes in sb.BY_MOON.values() for _, t, s in notes]
    rows += [n for k in mw.LEAP_ORDER for n in mw.moon(k)["notes"]]
    rows += list(lore.SKY) + [v for k, v in lore.ROCKART.items() if k == "_lexicon"]
    rows += list(lore.MOON_SIGNS) + list(lore.SOLSTICE) + list(lore.CHURCH_HISTORY) + list(lore.ORTHODOX_HISTORY)
    return rows


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8", errors="replace") as f:
        lex = [_norm(x) for x in f.read().splitlines()]
    smith = None
    if len(argv) > 2:
        with open(argv[2], encoding="utf-8", errors="replace") as f:
            smith = _loose(f.read())
    cannon = None
    if len(argv) > 3:
        with open(argv[3], encoding="utf-8", errors="replace") as f:
            cannon = _loose(f.read())
    mishler = None
    if len(argv) > 4:
        with open(argv[4], encoding="utf-8", errors="replace") as f:
            mishler = _loose(f.read())
    fails, notes = [], []
    n_forms = n_parts = n_quotes = n_smith = n_cannon = n_mishler = 0

    for form, line, what in forms():
        n_forms += 1
        if _norm(form) not in _window(lex, line):
            fails.append(f"{what} {form!r}: not on line {line} (+{NEAR})")

    whole = "\n".join(lex)
    for w in mw.all_words():
        if w["status"] in ("composed", "derived"):
            parts = mw.PARTS.get(w["mt"])
            if not parts:
                fails.append(f"{w['status']} {w['mt']!r}: no attested parts listed in words.PARTS")
                continue
            for part, line in parts:
                n_parts += 1
                if _norm(part) not in _window(lex, line):
                    fails.append(f"part {part!r} of {w['mt']!r}: not on line {line} (+{NEAR})")
            if re.search(r"^\.+[a-z]+ +" + re.escape(_norm(w["mt"])) + r"\s*$", whole, re.M):
                notes.append(f"{w['mt']!r} is written as an entry in the lexicon: mark it attested?")

    for text, src in quoted_notes():
        for q in re.findall(r"\"([^\"]+)\"", text):
            if "Mishler 1986" in src:
                n_mishler += 1
                if mishler is not None and _loose(q) not in mishler:
                    fails.append(f"Mishler 1986 quotation not found: {q[:70]!r}")
            elif "MT lexicon" in src:
                n_quotes += 1
                lines = _lines(src.split("MT lexicon", 1)[1])
                if not any(_loose(q) in _loose(_window(lex, ln)) for ln in lines):
                    fails.append(f"quotation not found near lines {lines}: {q[:70]!r}")
            elif "Smith 2022" in src:
                n_smith += 1
                if smith is not None and _loose(q) not in smith:
                    fails.append(f"Smith 2022 quotation not found: {q[:70]!r}")
            elif "Cannon 2021" in src:
                n_cannon += 1
                if cannon is not None and _loose(q) not in cannon:
                    fails.append(f"Cannon 2021 quotation not found: {q[:70]!r}")
            elif "Andrews 1975" in src:
                fails.append(f"quotation cites only Andrews 1975 (OCR copy): {q[:70]!r}")

    print(f"forms checked: {n_forms}; parts of composed and derived forms: {n_parts}; lexicon quotations: "
          f"{n_quotes}; Smith 2022 quotations: {n_smith}{'' if smith is not None else ' (not checked: no Smith file)'}; "
          f"Cannon 2021 quotations: {n_cannon}{'' if cannon is not None else ' (not checked: no Cannon file)'}; "
          f"Mishler 1986 quotations: {n_mishler}{'' if mishler is not None else ' (not checked: no Mishler file)'}; "
          f"failures: {len(fails)}")
    for x in fails:
        print("  FAIL", x)
    for x in notes:
        print("  NOTE", x)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
