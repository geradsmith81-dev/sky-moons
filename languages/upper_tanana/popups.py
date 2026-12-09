# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Pop-ups: a click (or tap) on an underlined name opens a small panel of notes.

They are plain HTML <details> elements, so they work without JavaScript and on phones. In every moon's panel the
subsistence notes come first (what people hunted, fished, trapped, gathered and stored in that moon), then the
name and its sources, then the rock-art motif. Every note carries its source, and every Upper Tanana form that is
not attested in the Tetlin Dictionary carries a flag saying so.
"""
from __future__ import annotations

import html

import episcopal_notes as en
import orthodox as ox
from . import lore
from . import words as tw
import rockart
from . import subsistence as sb
from .theme import tn


def esc(t: str) -> str:
    return html.escape(t, quote=False)


def pop(label_html: str, body_html: str, right: bool = False, cls: str = "") -> str:
    """An underlined label that opens a panel. right=True opens it towards the left (for the right-hand edge)."""
    side = " sd-pop-r" if right else ""
    return (f"<details class='sd-pop{side} {cls}'><summary><span class='sd-chip'>{label_html}</span></summary>"
            f"<div class='sd-popbody'>{body_html}</div></details>")


def flag(w: dict) -> str:
    """A small flag: 'composed: check' or 'derived: check', or 'spelling: check' for an attested form whose letters
    could not be read clearly in the source ('' for a clearly attested one)."""
    if w.get("status", "attested") == "attested":
        if w.get("reading"):
            return (f" <span class='sd-flag' title='letters not clear in the source: "
                    f"{esc(w['reading'])}'>spelling: check</span>")
        return ""
    word = "composed" if w["status"] == "composed" else "derived"
    return f" <span class='sd-flag' title='{esc(tw.STATUS_LABEL[w['status']])}'>{word}: check</span>"


def word_line(w: dict) -> str:
    """One word: form, gloss, source, and for a composed or derived form the flag and how it was made."""
    lit = f", lit. '{esc(w['lit'])}'" if w.get("lit") else ""
    how = f"<div class='sd-pop-src'>{esc(w['how'])}</div>" if w.get("how") else ""
    how += _reading(w)
    return (f"<div class='sd-pop-text'>{tn(w['ut'])}{flag(w)}: {esc(w['gloss'])}{lit} "
            f"<span class='sd-pop-src'>({esc(tw.ref(w))})</span></div>{how}")


def _reading(w: dict) -> str:
    return (f"<div class='sd-pop-src'>Spelling to check: {esc(w['reading'])}.</div>" if w.get("reading") else "")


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
    m = tw.moon(key)
    src = f" <span class='sd-pop-src'>({esc(m['src'])})</span>" if m.get("src") else ""
    head = (f"<div class='sd-pop-title'>{tn(m['ut'])}{flag(m)}</div>"
            f"<div class='sd-pop-text'>{esc(m['greg'])} · '{esc(m['lit'])}'{src} · McKennan: {tn(m['mck'])} "
            f"<span class='sd-pop-src'>({esc(m['mck_src'])})</span></div>"
            f"<div class='sd-pop-src'>{esc(m['how'])}</div>" + _reading(m))
    subs = section("Subsistence this moon", _notes(sb.for_moon(key)))
    alts = "".join(f"<div class='sd-pop-text'>Also: {tn(a)}: '{esc(g)}'</div>" for a, g in m.get("alt", []))
    rec = (f"<div class='sd-pop-text'>McKennan's recorded name: {tn(m['mck'])} "
           f"<span class='sd-pop-src'>({esc(m['mck_src'])})</span></div>")
    parts = "; ".join(f"{a} ({b})" for a, b in m.get("parts", []))
    built = (f"<div class='sd-pop-src'>The name above is the app's Tetlin-spelling form, built from: {esc(parts)}. "
             f"A proposal for speakers to check. McKennan recorded the moon names in 1929-30 from three old men, "
             f"in his own spelling.</div>")
    name = section("The name", rec + alts + _notes(m.get("notes", [])) + built)
    if key == tw.SOLSTICE_KEY:
        name += section("The solstice", _notes(lore.SOLSTICE))
    warm = "one of the four warm moons" if key in tw.WARM else "one of the cold moons"
    mot = m.get("motif", "")
    rnote = lore.rockart_note(mot)
    art = section("Rock art", f"<div class='sd-pop-text'>{esc(rockart.MOTIFS.get(mot, ''))}. {esc(rnote[0])} "
                  f"<span class='sd-pop-src'>({esc(rnote[1])})</span></div>"
                  f"<div class='sd-pop-text sd-pop-src'>In this app it is {warm}; the pairing of motif and moon "
                  f"is decoration.</div>")
    return head + subs + extra_html + name + art


def moon(key: str, label_html: str | None = None, right: bool = False, extra_html: str = "") -> str:
    m = tw.moon(key)
    return pop(label_html or tn(m["ut"]), moon_body(key, extra_html), right)


def weekday(n: int, right: bool = False, label_html: str | None = None) -> str:
    w = tw.WEEKDAYS[n - 1]
    body = (f"<div class='sd-pop-title'>Day {n} · {tn(w['ut'])}{flag(w)}</div>"
            f"<div class='sd-pop-text'>{esc(w['eng'])}: {esc(w['gloss'])} "
            f"<span class='sd-pop-src'>({esc(tw.ref(w))})</span></div>"
            + (f"<div class='sd-pop-src'>{esc(w['how'])}</div>" if w.get("how") else "")
            + _reading(w)
            + "<div class='sd-pop-text'>The Tetlin Dictionary has no day names. All seven are derived: Monday to "
              "Friday follow the Lower Tanana pattern, in which Tuesday to Friday are the 'second' to 'fifth day', "
              "with the dictionary's numerals and dziin 'day'; Saturday follows the Middle Tanana name, and Sunday "
              "uses the dictionary's word for 'holiday', as Lower Tanana dranhyit means both. They are proposals to "
              "check with speakers. Sky Moons starts "
              "the week on Sunday, so Sunday is Day 1.</div>")
    return pop(label_html or f"Day {n}", body, right)


def sky_body() -> str:
    moon_word = tn(tw.MOON_WORDS["moon"]["ut"])
    phases = "".join(word_line(tw.MOON_WORDS[k]) for k in ("waxing", "full", "waning_crescent", "moonlight",
                                                            "belly")) + (
        "<div class='sd-pop-src'>The Tetlin Dictionary has no words for the phases of the moon. The app "
        "describes each phase with ch'aldzeek 'moon' and one of the dictionary's impersonal verbs (narrow, fat, "
        "full, small; kol 'it is lacking' for no moon), as the Northern Dene describe what the moon looks like. "
        "These phrases are composed by the app and flagged.</div>")
    sky_words = "".join(word_line(w) for k, w in tw.SUN_WORDS.items() if k in ("sunrise", "sunset", "solstice",
                                                                               "eclipse"))
    sky_words += "".join(word_line(w) for w in tw.SKY_WORDS.values())
    return (f"<div class='sd-pop-title'>{moon_word} · the moon</div>" + _notes(lore.SKY)
            + section("Phases of the moon", phases)
            + section("Reading the moon and sky (Upper Tanana and neighboring Dene)", _notes(lore.MOON_SIGNS))
            + section("Sky and weather words", sky_words)
            + section("Raven, the sun and the moon", _notes(lore.ECLIPSE))
            + f"<div class='sd-pop-text'>{rockart.img('raven_box', 54)}</div>")


def no_moon_body() -> str:
    return ("<div class='sd-pop-title'>No moon seen</div><div class='sd-pop-text'>Shaded days are the last days of a "
            "moon, from the day before the new moon, when no moon is seen. The app calls them ch'aldzeek kol 'no "
            "moon' (composed from the Tetlin Dictionary's ch'aldzeek 'moon' and kol 'it is missing'); "
            "Lower Tanana calls them ch'enenh toteget 'between (named) months' (LTDD p. 310).</div>")


def church_words_body() -> str:
    hist = _notes(lore.CHURCH_HISTORY)
    return ("<div class='sd-pop-title'>T'oodįht'ay xaah hach'uuneltan shyah · the church</div>"
            + "".join(word_line(w) for w in tw.CHURCH_WORDS.values())
            + "<div class='sd-pop-src'>These are the church words in the Tetlin Dictionary (Milanowski 2007). "
              "Feast and season names are shown in English; church words are not made up for this app.</div>"
            + section("The Episcopal mission at Tanana Crossing, next door", hist))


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
