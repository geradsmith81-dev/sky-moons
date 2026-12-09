# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Page sweep: every page of every language renders, as on the hosted copy (no desktop variables)."""
from __future__ import annotations

import pytest

import languages
from conftest import LANGS, run_app

PAGES = ["Today", "Moon", "Year", "Cycle", "Church", "Harvest", "Reading", "About"]


def test_every_language_is_found():
    assert languages.ids() == list(LANGS)
    assert languages.DEFAULT == "lower_tanana"


@pytest.mark.parametrize("lang", LANGS)
@pytest.mark.parametrize("page", PAGES)
def test_every_page_renders(hosted_env, lang, page):
    at = run_app({"page": page}, lang=lang)
    assert not at.exception, [e.message[:300] for e in at.exception]


def test_lower_tanana_is_the_default(hosted_env):
    at = run_app()
    assert not at.exception
    assert at.session_state["lang"] == "lower_tanana"


def test_switching_language_keeps_the_session_working(hosted_env):
    at = run_app({"page": "Today"})
    for lang in LANGS[1:] + LANGS[:1]:
        at.session_state["lang"] = lang
        at.run()
        assert not at.exception, (lang, [e.message[:300] for e in at.exception])


def test_church_page_shows_the_comity_plan(hosted_env):
    for lang in LANGS:
        at = run_app({"page": "Church"}, lang=lang)
        text = " ".join([m.value for m in at.markdown] + [h.value for h in at.get("html")])
        assert "Comity" in text, lang


def test_hosted_copy_has_no_desktop_controls(hosted_env):
    at = run_app()
    assert not at.exception
    assert not any(b.label.startswith("Quit") for b in at.button)
    assert not any(t.label == "Password" for t in at.text_input)


def test_every_style_sheet_is_one_clean_style_block():
    # st.html keeps a style sheet only when it is a single <style> block; a doubled tag made the browser drop
    # every box and border (the cards, the Moon page's day boxes and the Year wheel table)
    import theme_base
    for lang in LANGS:
        css = theme_base.css(languages.load(lang).theme.P).strip()
        assert css.startswith("<style>") and css.endswith("</style>"), lang
        assert css.count("<style>") == 1 and css.count("</style>") == 1, lang


@pytest.mark.parametrize("lang", LANGS)
def test_church_page_offers_the_roman_catholic_year(hosted_env, lang):
    key = "ch_which" if lang == "lower_tanana" else "ch_calendar"
    value = "catholic" if lang == "lower_tanana" else "Roman Catholic"
    at = run_app({"page": "Church", key: value}, lang=lang)
    assert not at.exception, [e.message[:300] for e in at.exception]
    text = " ".join(h.value for h in at.get("html"))
    assert "The Roman Catholic year in the moons" in text
    assert "Christmas" in text or "Nativity" in text


def test_plant_harvest_estimates_match_their_plant_lists():
    import importlib
    import plant_seasons as ps
    for lang, var in (("lower_tanana", "PLANTS"), ("middle_tanana", "PLANTS"), ("upper_tanana", "PLANT_USES"),
                      ("koyukon", "PLANT_USES")):
        sb = importlib.import_module(f"languages.{lang}.subsistence")
        assert len(sb.PLANT_SEASONS) == len(getattr(sb, var)), lang
        for est in sb.PLANT_SEASONS:
            if est:
                when, months, what = est
                assert when and what and set(months) <= set(range(1, 13)), (lang, est)
                assert "estimate" in ps.line(est)


@pytest.mark.parametrize("lang", LANGS)
def test_week_starts_on_sunday_and_names_keep_their_days(lang):
    from datetime import date
    L = languages.load(lang)
    sunday, saturday, wednesday = date(2026, 12, 13), date(2026, 12, 12), date(2026, 12, 9)
    assert L.lunar.weekday(sunday)["n"] == 1 and L.lunar.weekday(sunday)["eng"].startswith("Sunday")
    assert L.lunar.weekday(saturday)["n"] == 7 and L.lunar.weekday(saturday)["eng"] == "Saturday"
    assert L.lunar.weekday(wednesday)["eng"] == "Wednesday"


def test_moon_grid_starts_on_sunday_with_english_weekdays(hosted_env):
    at = run_app({"page": "Moon"}, lang="lower_tanana")
    html = " ".join(h.value for h in at.get("html"))
    assert "dranhyit" in html.split("<td")[0].split("Day 2")[0]       # Sunday heads the first column
    assert "Day 1 of the week is Sunday" in " ".join(c.value for c in at.caption)
    import re
    assert re.search(r"sd-greg'>(Sun|Mon|Tue|Wed|Thu|Fri|Sat) \d\d [A-Z][a-z]{2}<", html)


@pytest.mark.parametrize("lang", LANGS)
def test_each_church_calendar_shows_its_missions(hosted_env, lang):
    import church_history
    assert any("Allakaket" in t and "· Episcopal ·" in t for t, _s in church_history.MISSIONS["episcopal"])
    assert not any("Allakaket" in t for t, _s in church_history.MISSIONS["catholic"])
    key = "ch_which" if lang == "lower_tanana" else "ch_calendar"
    for value, title in ((("episcopal", "Episcopal (Anglican)"), "The Episcopal (Anglican) missions"),
                         (("orthodox", "Alaska Orthodox"), "The Orthodox missions"),
                         (("catholic", "Roman Catholic"), "The Catholic m")):
        at = run_app({"page": "Church", key: value[0] if lang == "lower_tanana" else value[1]}, lang=lang)
        assert not at.exception, [e.message[:300] for e in at.exception]
        assert any(e.label.startswith(title) for e in at.expander), (lang, title, [e.label for e in at.expander])
        html = " ".join(h.value for h in at.get("html"))
        if value[0] == "episcopal":
            assert "Alaska saints and missionaries" in html and "Hudson Stuck" in html and "Harriet Bedell" in html
            card = html.split("Alaska saints and missionaries")[1].split("</details></div>")[0]
            assert "Herman" not in card.split("Peter Trimble Rowe")[0] and "Tikhon" not in card
        elif value[0] == "orthodox":
            assert "Saints of Alaska" in html and "Peter the Aleut" in html and "Olga" in html
        else:
            assert "Alaska saints" in html and "Thérèse of Lisieux, patron saint of Alaska" in html
            assert "Seghers" in html and "not a Servant of God" in html
