# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Pop-ups: a click (or tap) on an underlined name opens a small panel of notes.

They are plain HTML <details> elements, so they work without JavaScript and on phones. In every moon's panel the
subsistence notes come first (what people hunted, fished, trapped, gathered and stored in that moon), then the
name and its sources, then the rock-art motif. Every note carries its source, and every Middle Tanana form that is
not attested in the lexicon carries a flag saying so.
"""
from __future__ import annotations

import html

import episcopal_notes as en
import orthodox as ox
from . import lore
from . import words as mw
import rockart
from . import subsistence as sb
from .theme import mt


def esc(t: str) -> str:
    return html.escape(t, quote=False)


def pop(label_html: str, body_html: str, right: bool = False, cls: str = "") -> str:
    """An underlined label that opens a panel. right=True opens it towards the left (for the right-hand edge)."""
    side = " sd-pop-r" if right else ""
    return (f"<details class='sd-pop{side} {cls}'><summary><span class='sd-chip'>{label_html}</span></summary>"
            f"<div class='sd-popbody'>{body_html}</div></details>")


def flag(w: dict) -> str:
    """A small flag for a composed or derived form ('' for an attested one)."""
    if w.get("status", "attested") == "attested":
        return ""
    word = "composed" if w["status"] == "composed" else "derived"
    return f" <span class='sd-flag' title='{esc(mw.STATUS_LABEL[w['status']])}'>{word}: check</span>"


def word_line(w: dict) -> str:
    """One word: form, gloss, source, and for a composed or derived form the flag and how it was made."""
    lit = f", lit. '{esc(w['lit'])}'" if w.get("lit") else ""
    how = f"<div class='sd-pop-src'>{esc(w['how'])}</div>" if w.get("how") else ""
    return (f"<div class='sd-pop-text'>{mt(w['mt'])}{flag(w)}: {esc(w['gloss'])}{lit} "
            f"<span class='sd-pop-src'>({esc(mw.ref(w))})</span></div>{how}")


def _notes(rows) -> str:
    out = []
    for row in rows:
        if len(row) == 3:
            act, text, src = row
            tag = f"<b>{esc(sb.ACTIVITY_LABEL.get(act, act))}.</b> "
        else:
            text, src = row
            tag = ""
        out.append(f"<div class='sd-pop-text'>{tag}{esc(text)} <span class='sd-pop-src'>({esc(src)})</span></div>")
    return "".join(out)


def section(title: str, body: str) -> str:
    return f"<div class='sd-pop-h'>{esc(title)}</div>{body}" if body else ""


def moon_body(key: str, extra_html: str = "") -> str:
    m = mw.moon(key)
    lit = f" lit. '{esc(m['lit'])}'" if m.get("lit") else ""
    src = mw.ref(dict(line=m["line"], who=m["who"]))
    head = (f"<div class='sd-pop-title'>{mt(m['mt'])}</div>"
            f"<div class='sd-pop-text'>{esc(m['greg'])} · {esc(m['short'])}{lit} "
            f"<span class='sd-pop-src'>({esc(src)})</span></div>")
    subs = section("Subsistence this moon", _notes(sb.for_moon(key)))
    alts = "".join(word_line(dict(a, gloss="also " + a["gloss"])) for a in m.get("alt", []))
    andr = ""
    if m.get("andrews"):
        form, gl, page = m["andrews"]
        shown = f"{esc(form)} " if form else ""
        andr = (f"<div class='sd-pop-text'>Andrews 1975 (an OCR copy; spelling unreliable): {shown}'{esc(gl)}' "
                f"<span class='sd-pop-src'>(Andrews 1975 {esc(page)})</span></div>")
    name = section("The name", _notes(m.get("notes", [])) + alts + andr)
    if key == mw.SOLSTICE_KEY:
        name += section("The solstice", _notes(lore.SOLSTICE))
    warm = "one of the four warm moons" if key in mw.WARM else "one of the cold moons"
    mot = m.get("motif", "")
    rnote = lore.rockart_note(mot)
    art = section("Rock art", f"<div class='sd-pop-text'>{esc(rockart.MOTIFS.get(mot, ''))}. {esc(rnote[0])} "
                  f"<span class='sd-pop-src'>({esc(rnote[1])})</span></div>"
                  f"<div class='sd-pop-text sd-pop-src'>In this app it is {warm}; the pairing of motif and moon "
                  f"is decoration.</div>")
    return head + subs + extra_html + name + art


def moon(key: str, label_html: str | None = None, right: bool = False, extra_html: str = "") -> str:
    m = mw.moon(key)
    return pop(label_html or mt(m["mt"]), moon_body(key, extra_html), right)


def weekday(n: int, right: bool = False, label_html: str | None = None) -> str:
    w = mw.WEEKDAYS[n - 1]
    body = (f"<div class='sd-pop-title'>Day {n} · {mt(w['mt'])}{flag(w)}</div>"
            f"<div class='sd-pop-text'>{esc(w['eng'])}: {esc(w['gloss'])} "
            f"<span class='sd-pop-src'>({esc(mw.ref(w))})</span></div>"
            + (f"<div class='sd-pop-src'>{esc(w['how'])}</div>" if w.get("how") else "")
            + "<div class='sd-pop-text'>The lexicon records only Saturday, dzeenh ts'ę' dzeen. The other names "
              "follow the Lower Tanana pattern, in which Tuesday to Friday are the 'second' to 'fifth day', with "
              "Middle Tanana numerals and dzeen 'day'. They are proposals to check with speakers. Sky Moons starts the "
              "week on Sunday, so Sunday is Day 1.</div>")
    return pop(label_html or f"Day {n}", body, right)


def sky_body() -> str:
    moon_word = mt(mw.MOON_WORDS["moon"]["mt"])
    phases = "".join(word_line(mw.MOON_WORDS[k]) for k in ("new", "waxing", "half", "waxing_gibbous", "full",
                                                           "waning_gibbous", "last_half", "waning_crescent"))
    sky_words = "".join(word_line(w) + f"<div class='sd-pop-src'>Compared with the other Northern Dene "
                        f"languages in Cannon 2021 {esc(w['cannon'])}.</div>" for w in mw.SKY_WORDS.values())
    return (f"<div class='sd-pop-title'>{moon_word} · the moon</div>" + _notes(lore.SKY)
            + section("Phases of the moon", phases)
            + section("Reading the moon and sky (neighboring Dene)", _notes(lore.MOON_SIGNS))
            + section("Other sky words", sky_words)
            + section("Raven, the sun and the moon", _notes(lore.ECLIPSE))
            + f"<div class='sd-pop-text'>{rockart.img('raven_box', 54)}</div>")


def no_moon_body() -> str:
    w = mw.MOON_WORDS["new"]
    return (f"<div class='sd-pop-title'>{mt(w['mt'])}{flag(w)}</div><div class='sd-pop-text'>'{esc(w['gloss'])}'."
            f" <span class='sd-pop-src'>{esc(w['how'])}</span></div><div class='sd-pop-text'>Shaded days are the "
            f"last days of a moon, from the day before the new moon, when no moon is seen. The lexicon has no word "
            f"for these days; Lower Tanana calls them ch'enenh toteget 'between (named) months' (LTDD p. 310).</div>")


def church_words_body() -> str:
    rows = "".join(f"<div class='sd-pop-text'>{mt(w)}: {esc(g)} <span class='sd-pop-src'>(MT lexicon l. {ln})"
                   f"</span></div>" for w, g, ln in lore.CHURCH_WORDS)
    hist = _notes(lore.CHURCH_HISTORY)
    return (f"<div class='sd-pop-title'>Church words in Middle Tanana</div>{rows}"
            + section("The Episcopal Church in the Tanana Valley", hist))


def round_body() -> str:
    return "<div class='sd-pop-title'>The yearly round</div>" + _notes(sb.ROUND)


def church_name(name: str, right: bool = False) -> str:
    """A feast, fast, saint's day, Sunday or season name: a pop-up with its summary when there is one."""
    note = en.note(name)
    if not note:
        return esc(name)
    body = (f"<div class='sd-pop-title'>{esc(name)}</div><div class='sd-pop-text'>{esc(note)}</div>"
            f"<div class='sd-pop-src'>{esc(en.CREDIT)}</div>")
    return pop(esc(name), body, right)


def orthodox_name(item, right: bool = False, when: str = "") -> str:
    """An Alaska Orthodox feast, fast or saint: a pop-up with its summary."""
    label = ox.RANK_LABEL.get(item.rank, "")
    end = f" It lasts until {item.end:%d %B %Y}." if item.end and item.kind == "fast" and when != item.end else ""
    body = (f"<div class='sd-pop-title'>{esc(item.name)}</div>"
            f"<div class='sd-pop-text'><b>{esc(label)}</b>{(' · ' + esc(when)) if when else ''}.{esc(end)}</div>"
            f"<div class='sd-pop-text'>{esc(ox.note(item))}</div>"
            f"<div class='sd-pop-src'>{esc(ox.CALENDAR_NOTE)} {esc(ox.CREDIT)}</div>")
    return pop(esc(item.name), body, right, cls="sd-orth")
