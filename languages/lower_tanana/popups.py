# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Pop-ups: a click (or tap) on an underlined name opens a small panel of cultural notes.

They are plain HTML <details> elements, so they work without JavaScript and on phones. In every moon's panel the
subsistence notes come first (what people hunted, fished, trapped, gathered and stored in that moon), then the
meaning of the name, then the rock-art motif. Every note carries its source.
"""
from __future__ import annotations

import html

from . import lore
from . import words as lw
import rockart
from . import subsistence as sb
from .theme import lt

WARM = {"m07", "m08", "m09", "m10"}
SOLSTICE_MOON = "tanasro'iltayhde"


def esc(t: str) -> str:
    return html.escape(t, quote=False)


def pop(label_html: str, body_html: str, right: bool = False, cls: str = "") -> str:
    """An underlined label that opens a panel. right=True opens it towards the left (for the right-hand edge)."""
    side = " sd-pop-r" if right else ""
    return (f"<details class='sd-pop{side} {cls}'><summary><span class='sd-chip'>{label_html}</span></summary>"
            f"<div class='sd-popbody'>{body_html}</div></details>")


def _notes(rows, label: str | None = None) -> str:
    out = []
    for row in rows:
        if len(row) == 3:
            act, text, src = row
            tag = f"<b>{esc(sb.ACTIVITY_LABEL.get(act, act))}.</b> " if label is None else ""
        else:
            text, src = row
            tag = ""
        out.append(f"<div class='sd-pop-text'>{tag}{esc(text)} <span class='sd-pop-src'>({esc(src)})</span></div>")
    return "".join(out)


def section(title: str, body: str) -> str:
    return f"<div class='sd-pop-h'>{esc(title)}</div>{body}" if body else ""


def moon_body(key: str, extra_html: str = "") -> str:
    m = lw.moon(key)
    lit = f" lit. '{esc(m['lit'])}'" if m.get("lit") else ""
    head = (f"<div class='sd-pop-title'>{lt(m['lt'])}</div>"
            f"<div class='sd-pop-text'>{esc(m['greg'])} · {esc(m['short'])}{lit} "
            f"<span class='sd-pop-src'>(LTDD p. {m['page']})</span></div>")
    subs = section("Subsistence this moon", _notes(sb.for_moon(key)))
    alts = "".join(f"<div class='sd-pop-text'>Also {lt(a)}: {esc(g)} <span class='sd-pop-src'>(LTDD p. {p})</span>"
                   f"</div>" for a, g, p in m.get("alt", []))
    name = section("The name", _notes(m.get("notes", [])) + alts)
    warm = ("one of the four warm moons" if key in WARM else "one of the cold moons")
    mot = m.get("motif", "")
    rnote = lore.rockart_note(mot)
    art = section("Rock art", f"<div class='sd-pop-text'>{esc(rockart.MOTIFS.get(mot, ''))}. {esc(rnote[0])} "
                  f"<span class='sd-pop-src'>({esc(rnote[1])})</span></div>"
                  f"<div class='sd-pop-text sd-pop-src'>In this app it is {warm}; the pairing of motif and moon "
                  f"is decoration.</div>")
    return head + subs + extra_html + name + art


def moon(key: str, label_html: str | None = None, right: bool = False, extra_html: str = "") -> str:
    m = lw.moon(key)
    return pop(label_html or lt(m["lt"]), moon_body(key, extra_html), right)


def weekday(n: int, right: bool = False, label_html: str | None = None) -> str:
    w = lw.WEEKDAYS[n - 1]
    lit = f" lit. '{esc(w['lit'])}'" if w.get("lit") else ""
    body = (f"<div class='sd-pop-title'>Day {n} · {lt(w['lt'])}</div>"
            f"<div class='sd-pop-text'>{esc(w['eng'])}{lit} <span class='sd-pop-src'>(LTDD p. {w['page']})</span>"
            f"</div><div class='sd-pop-text'>The Lower Tanana names count the days from Monday: Tuesday is the "
            f"'second day', Wednesday the 'third', Thursday the 'fourth' and Friday the 'fifth day'. Sunday, "
            f"dranhyit, is also the word for a holiday. Sky Moons starts the week on Sunday, so Sunday is Day 1 and the 'second day' (Tuesday) is Day 3.</div>")
    return pop(label_html or f"Day {n}", body, right)


def sky_body() -> str:
    moon_word = lt("tetth zro'")
    return (f"<div class='sd-pop-title'>{moon_word} · the moon</div>" + _notes(lore.SKY)
            + section("The moon in Northern Dene thought", _notes(lore.MOON_LORE))
            + section("Raven, the sun and the moon", _notes(lore.ECLIPSE) + _notes(lore.ECLIPSE_DENE))
            + f"<div class='sd-pop-text'>{rockart.img('raven_box', 54)}</div>"
            + section("Signs in the sky", _notes(lore.WEATHER_SIGNS)))


def stars_body() -> str:
    return (f"<div class='sd-pop-title'>{lt('Nogheyoli')} · the Traveler in the stars</div>" + _notes(lore.STARS)
            + section("Morning star, evening star, shooting stars", _notes(lore.MORNING_STAR)))


def solstice_body() -> str:
    return (f"<div class='sd-pop-title'>{lt(SOLSTICE_MOON)} · the winter solstice</div>"
            + _notes(lore.SOLSTICE) + section("Months and the church", _notes(lore.MONTHS_NOTE)))


def no_moon_body() -> str:
    name = lt("ch'enenh toteget")
    return (f"<div class='sd-pop-title'>{name}</div><div class='sd-pop-text'>'period with no moon, between (named) "
            f"months' <span class='sd-pop-src'>(LTDD p. 310)</span>. Shaded days are the last days of a moon, "
            f"from the day before the new moon, when no moon is seen.</div>")


def church_words_body() -> str:
    rows = "".join(f"<div class='sd-pop-text'>{lt(w)}: {esc(g)} <span class='sd-pop-src'>(LTDD p. {p})</span></div>"
                   for w, g, p in lore.CHURCH_WORDS)
    hist = _notes(lore.CHURCH_HISTORY)
    return (f"<div class='sd-pop-title'>Church words in Lower Tanana</div>{rows}"
            + section("The Episcopal Church in the Tanana Valley", hist))


def round_body() -> str:
    return ("<div class='sd-pop-title'>The yearly round</div>" + _notes(sb.ROUND)
            + section("Plants, medicine and materials", _notes(sb.plants())))


# ------------------------------------------------------------------------------------------------ church year
RANK_NAMES = {"principal": "Principal Feast", "lord": "Feast of our Lord", "major": "Major Feast",
              "fast": "Fast", "holy_week": "Holy Week", "lesser": "Commemoration (Lesser Feasts and Fasts)",
              "sunday": "Sunday"}


def _church_src() -> str:
    from . import church_notes as cn
    return f"<div class='sd-pop-text sd-pop-src'>{esc(cn.SOURCE)}</div>"


def church_day(name: str, rank: str = "lesser", right: bool = False, label_html: str | None = None,
               trial: bool = False) -> str:
    """A feast, fast, Sunday or saint's name that opens a short summary."""
    from . import church_notes as cn
    text = cn.note(name)
    if not text:
        return label_html or esc(name)
    kind = RANK_NAMES.get(rank, rank) + (" · trial use" if trial else "")
    body = (f"<div class='sd-pop-title'>{esc(name)}</div><div class='sd-pop-h'>{esc(kind)}</div>"
            f"<div class='sd-pop-text'>{esc(text)}</div>{_church_src()}")
    return pop(label_html or esc(name), body, right, cls="sd-pop-church")


def season_body(name: str) -> str:
    from . import church_notes as cn
    colour, text = cn.season(name)
    if not text:
        return ""
    return (f"<div class='sd-pop-title'>{esc(name)}</div>"
            f"<div class='sd-pop-h'>Holy season · customary color {esc(colour)}</div>"
            f"<div class='sd-pop-text'>{esc(text)}</div>{_church_src()}")


def season(name: str, right: bool = False, label_html: str | None = None) -> str:
    body = season_body(name)
    return pop(label_html or esc(name), body, right, cls="sd-pop-church") if body else (label_html or esc(name))


def devotion(text: str, right: bool = False) -> str:
    from . import church_notes as cn
    note = cn.devotion(text)
    if not note:
        return f"<i>{esc(text)}</i>"
    body = (f"<div class='sd-pop-title'>{esc(text)}</div><div class='sd-pop-text'>{esc(note)}</div>"
            f"{_church_src()}")
    return pop(f"<i>{esc(text)}</i>", body, right, cls="sd-pop-church")


# ------------------------------------------------------------------------------------------- Alaska Orthodox
def _ortho_src() -> str:
    return ("<div class='sd-pop-text sd-pop-src'>Orthodox Church in America, Diocese of Alaska (Julian calendar); "
            "dates and summaries as in Sky Paschalion, written from standard reference works.</div>")


def orthodox(key: str, rank: str, right: bool = False, d=None, label_html: str | None = None) -> str:
    """An Orthodox feast, fast or saint that opens a short summary."""
    from . import orthodox_compat as ox
    nm = ox.name(key)
    slav = ox.slavonic(key)
    kind = ox.RANKS.get(rank, rank) + (" · a saint of Alaska" if ox.is_alaskan(key) else "")
    when = f" · {esc(ox.julian_label(d))}" if d is not None else ""
    body = (f"<div class='sd-pop-title'>{esc(nm)}</div>"
            + (f"<div class='sd-pop-text' lang='cu'>{esc(slav)}</div>" if slav else "")
            + f"<div class='sd-pop-h'>{esc(kind)}{when}</div>"
            f"<div class='sd-pop-text'>{esc(ox.text(key))}</div>{_ortho_src()}")
    return pop(label_html or esc(nm), body, right, cls="sd-pop-church")


def orthodox_about_body() -> str:
    from . import orthodox_compat as ox
    return ("<div class='sd-pop-title'>The Orthodox calendar in Alaska</div>"
            "<div class='sd-pop-text'>The Diocese of Alaska keeps fixed feasts on the Julian ('old style') calendar, "
            "13 days behind the civil calendar from 1900 to 2100, and Pascha by the Julian Paschalion.</div>"
            + _notes(ox.SOURCES))
