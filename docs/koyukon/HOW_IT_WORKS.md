# How Sky Dołt'ol works

> **Sky Moons note.** This page comes from the stand-alone Sky Doltol app, the Koyukon app that is now part of Sky Moons. Its Koyukon files are now in `languages/koyukon/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Sky Dołt'ol is the Koyukon sibling of Sky Dodetili (Lower Tanana), Sky Unenh (Middle Tanana), Sky Gheldzeey (Tanacross) and Sky Ch'aldzeek (Upper Tanana). It uses the same astronomy, pages and pop-ups, with Koyukon words from Jetté and Jones's *Koyukon Athabaskan Dictionary* (2000; KAD), a Koyukon seasonal round from Loyens (1966) and Gudgel-Holmes (1991), and a Roman Catholic calendar added from Sky Paschalion.

## The moons

Each moon begins at the place chosen in the settings (the default is Nulato, 64.7194° N, 158.1031° W; Kaltag, Koyukuk, Galena, Ruby, Huslia, Hughes, Allakaket, Tanana, Rampart, Stevens Village, Lake Minchumina and Fairbanks are offered, and any town can be searched for).

* **First crescent (default).** For every new moon the app computes, from the NASA JPL DE440s ephemeris, the young crescent at the "best time" after sunset on each evening from the new moon on, and applies Yallop's q test (naked eye: zones A and B; or with binoculars: A to C). Day 1 of the moon is the day after the first evening that passes.
* In the far north the young moon often sets before the sun on late-summer and autumn evenings. When no evening up to three days after the new moon passes the test, the moon is given 30 days and the next one begins ("not sighted"). A moon always has 29 or 30 days.
* **Dark moon.** Day 1 is the day after the local date of the astronomical new moon.
* Shaded days at the end of a moon, from the day before the next new moon, are days when no moon is seen: *k'edotlt'ole* 'the moon is not out' (KAD p. 550).

## The year and the embolismal months

Fr. Jules Jetté, S.J., at Nulato and Kokrines from 1898 to 1927, recorded sixteen Koyukon month names: twelve regular months and four embolismal months, "one for each season of the year. Any of these may be inserted when necessary." The position of the additional month "is not indifferent, but must be such as to preserve their significance to the names of the other months" (KAD p. 739). The first month, *Benenh Nots'eghededeyhdlee*, "includes the winter solstice, and is the first in the cycle" (KAD p. 470), and *hʉyh kk'aatl'ot* is 'winter solstice, the new year' (KAD p. 276). Jetté also wrote that the Koyukon "virtually assume that the series of lunations runs more or less independently from the successive solar years" (KAD p. 739).

So in Sky Dołt'ol:

* **The year begins** with the moon in which the local date of the December solstice falls, and runs to the day before the next such moon. It is labelled by the Gregorian years it spans (2026–27 = December 2026 to November or December 2027).
* **A year has thirteen moons** when thirteen new moons separate one solstice moon from the next (about 7 years in 19). One embolismal month is then added.
* **Which embolismal month.** Jetté does not say how the need was judged. The app reads the months through in Jetté's order and, at each embolismal slot, looks at the moon that would take the next regular month's name. If that moon would end before the day given below, the months are running ahead of the sun, and the embolismal month goes in there. If no check fails first, the winter one (m16) ends the year.

| Embolismal month | Comes before | The next month must run to at least | Why |
|---|---|---|---|
| Benenh Neełkk'aadzaanhyedelaayee (m02, winter) | Telel Zo'ʉ | the solstice + 32 days (about 22 January) | Ełts'eeyh Zo'ʉ / Telel Zo'ʉ is "about late January through February" (KAD p. 671) |
| Menenh Tohʉdelegee (m06, spring) | Benenh Tots'eeyhleyaayee | the solstice + 124 days (about 24 April) | the canoe month comes after the ice goes out in May (KAD p. 658) |
| Saanlaagh Noghe' (m11, summer) | Nołdlaagh Noghe' | the solstice + 245 days (about 23 August) | "It begins in our August, and ends in September" (KAD p. 381) |
| Benenh Ĥaał Etl'ok'eghelyaaghee (m16, fall/winter) | the next year's first month | the next December solstice | the first month holds the solstice (KAD p. 470) |

The days were chosen so that the earlier a year begins, the sooner the drift is noticed, and each of the four is used in about a quarter of leap years. **This rule is the app's own proposal, not a documented Koyukon practice.** At Nulato, the years 2020–2045 that take an embolismal month are: 2019–20 (Saanlaagh Noghe'), 2022–23 (Menenh Tohʉdelegee), 2025–26 (Benenh Neełkk'aadzaanhyedelaayee), 2027–28 (Benenh Ĥaał Etl'ok'eghelyaaghee), 2030–31 (Menenh Tohʉdelegee), 2033–34 (Benenh Neełkk'aadzaanhyedelaayee), 2035–36 (Benenh Ĥaał Etl'ok'eghelyaaghee), 2038–39 (Saanlaagh Noghe'), 2041–42 (Menenh Tohʉdelegee), 2044–45 (Benenh Neełkk'aadzaanhyedelaayee).

## The months

All sixteen names are attested in the dictionary; the app shows the Central Koyukon headword, with the dialect forms and other names the dictionary gives in the pop-up.

| # | Name | Meaning | Gregorian | Source | Used |
|---|---|---|---|---|---|
| 12 | Benenh Nots'eghededeyhdlee | the month during which we gather | December (holds the winter solstice) | KAD p. 470 | every year |
| 1 | Benenh Neełkk'aadzaanhyedelaayee | the month in which the days are separated | January (embolismal) | KAD p. 164 | embolismal |
| 2 | Telel Zo'ʉ | month of the eagle | February | KAD p. 416 | every year |
| 3 | Kk'olkk'eey Zo'ʉ | month of the hawk | March | KAD p. 353 | every year |
| 4 | Dets'en Zo'ʉ | moon of the geese, or of the birds | April | KAD p. 664 | every year |
| 5 | Menenh Tohʉdelegee | month of the thawing | May (embolismal) | KAD p. 401 | embolismal |
| 5 | Benenh Tots'eeyhleyaayee | month (we) put canoes in the water | May | KAD p. 658 | every year |
| 6 | Benenh K'et'on' Nełyaaghee | month of the growth of leaves | late May to June | KAD p. 698 | every year |
| 6 | Ggaał Noghe' | king salmon month | June | KAD p. 487 | every year |
| 7 | Noolaaghe Noghe' | dog salmon month | July | KAD p. 381 | every year |
| 8 | Saanlaagh Noghe' | month of the silver salmon | August (embolismal) | KAD p. 381 | embolismal |
| 9 | Nołdlaagh Noghe' | fall salmon month | September | KAD p. 381 | every year |
| 9 | Hʉyts'en' Lookk'e Noghe' | fall fish month | September | KAD p. 420 | every year |
| 10 | Benenh Dedeteeyee | month of the freezing (of the Yukon River) | October | KAD p. 511 | every year |
| 11 | Benenh K'ets'ooneelaa'ee | month when something is caught | November | KAD p. 378 | every year |
| 12 | Benenh Ĥaał Etl'ok'eghelyaaghee | the month during which something (marten) rubs its buttocks against the traps | early December (embolismal) | KAD p. 280 | embolismal |

## The days of the week

Sky Moons numbers the days Day 1 (Sunday) to Day 7 (Saturday); the day names themselves count from Monday. All seven Koyukon names are in the dictionary (KAD pp. 164, 287): Sunday is *Dzaanh Yeet* 'in the day', Monday *Dzaanh Tl'oghʉnh* 'after the day', Tuesday 'two days after the day', Wednesday *Dzaanh Dotʉkk'ʉt* 'between the days', Thursday and Friday are named from the Friday abstinence from meat, and Saturday is *Dzaanhts'e Dzaanh* 'day toward the day'.

## Koyukon words and word formation

Every Koyukon word comes from the *Koyukon Athabaskan Dictionary* (Jetté and Jones 2000), read from the page images of the printed dictionary (its OCR loses ł, ʉ and ĥ), and is cited by printed page. As Gerad Smith directed, where a form had to be built, the grammar and word-formation rules of the *Lower Tanana Dene Dictionary* (Kari 2024) were to be applied. In the end only one use needed that: *k'edołt'oł* 'the moon is shining' (KAD p. 550) is used for the growing (gibbous) moon, for which the dictionary has no word of its own; it is flagged "derived: check". Everything is listed in `docs/WORD_SOURCES.md`.

## Subsistence notes

Each moon's pop-up lists subsistence first. The notes come from Loyens's study of the Nulato Lower Koyukon (1966; the round at Nulato and the Kaiyuh, pp. 29-50 and 146-154), Gudgel-Holmes's account of the Kantishna seasonal cycle (1991, pp. 19-29), and Jetté's notes in the dictionary. A note is placed in the moon whose month it names; where the source gives only a season, in a moon of that season. The embolismal moons carry notes for their season.

## The Roman Catholic calendar

The Church year page opens with the Roman Catholic calendar, the church of most Koyukon villages since the Jesuits came to Nulato in 1887 (Loyens 1966). The feasts, seasons, saints' days, names and summaries come from Sky Paschalion's Latin Church tables (`catholic_data.py`); `catholic.py` places them:

* Easter by the Gregorian rule; Ash Wednesday, Palm Sunday, the Triduum, the Ascension, Pentecost, Trinity Sunday, Corpus Christi, the Sacred Heart and the Immaculate Heart from it; Advent from Christmas; Christ the King the Sunday before Advent; the Holy Family the Sunday after Christmas (30 December when there is none).
* **Transfers** (which Sky Paschalion does not make), from the General Norms for the Liturgical Year and the Calendar: the Annunciation out of Holy Week and the Easter octave to the Monday after the Second Sunday of Easter (25 March 2027, Holy Thursday, moves to 5 April), or off a Sunday of Lent to the Monday; St Joseph out of Holy Week to the Saturday before Palm Sunday, or off a Sunday of Lent to the Monday; the Immaculate Conception off the Second Sunday of Advent to 9 December; the Nativity of St John the Baptist off the Sacred Heart to 23 June.
* **United States (default, switchable in Settings):** Epiphany on the Sunday between 2 and 8 January (and the Baptism of the Lord on the Monday after, when Epiphany is 7 or 8 January); the Ascension on the Seventh Sunday of Easter (all US provinces but Boston, Hartford, New York, Newark, Philadelphia and Omaha); Corpus Christi on the Sunday after Trinity Sunday; Our Lady of Guadalupe (12 December) as a feast. Holy days of obligation follow canon 1246 and the USCCB's 1991 decree.
* **Our Lady of the Snows, 5 August**, is shown as Nulato's patronal feast: the mission was renamed "Mission of Our Lady of the Snows" in 1950, and "This liturgical feast is celebrated on August 5th every year" (Loyens 1966 pp. 173-175).
* Sundays are named (Advent, Lent, Easter, Ordinary Time counted back from Christ the King, the 34th Sunday). Saints' days on a Sunday, a solemnity, in Holy Week, the Easter octave or on Ash Wednesday are shown in gray as not kept; in Lent memorials are only commemorated. Each day has its customary color (rose on Gaudete and Laetare Sundays).

The Moon page and Today card show the Catholic Easter, solemnities, Triduum, Ash Wednesday and the patronal feast. The Episcopal and Alaska Orthodox calendars are offered as in the sibling apps (Episcopal: Book of Common Prayer 1979 and Lesser Feasts and Fasts 2024; Orthodox: the Julian calendar of the Diocese of Sitka and Alaska from Sky Paschalion); their major feasts appear on the Moon page when turned on in Settings.

## Church history

Each calendar has a short history: the Catholic mission at Nulato (Loyens 1966), the Episcopal and Anglican work among the Upper Koyukon at Fort Adams and Tanana (KAD introduction), and the Russian post at Nulato, 1838, with Orthodox baptisms (Loyens 1966).

## The rock art

The figures are traced from J. Louis Giddings' 1940 sketches of the Moose Creek Bluff pictographs (Gutoski and Smith, eds., 2026), as in the sibling apps. **Moose Creek Bluff is on the Tanana River, not in Koyukon country**; the figures are decoration from the Tanana Valley, and their pairing with the moons is the app's.

## ADF&G seasons

The table is the one compiled for the Tanana Valley apps and is shared unchanged. It covers Units 20A, 20B, 20C and 20F and the Tanana River fisheries, which reach only the eastern edge of Koyukon country (Tanana, Manley, the Kantishna). **Units 21 and 24 and the Yukon River fisheries are not compiled.** `docs/ADFG_SOURCES.md` lists the documents and open questions. Check ADF&G before you go.

## Checks

See `docs/VALIDATION.md` for the checks run and their results.

## The Year wheel picture

The year wheel is drawn as an SVG picture and sent to the page as an image (an `<img>` holding the SVG as a data URI), because Streamlit 1.67 removes SVG drawn straight into a page. A test checks this.
