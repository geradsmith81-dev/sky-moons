# How Sky Dodetili works

> **Sky Moons note.** This page comes from the stand-alone Sky Dodetili app, the Lower Tanana app that is now part of Sky Moons. Its Lower Tanana files are now in `languages/lower_tanana/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

## The moons

Each moon begins at the place chosen in the settings (the default is Troth Yeddha', 64.8584° N, 147.8239° W).

* **First crescent (default).** For every new moon the app computes, from the NASA JPL DE440s ephemeris, the young crescent at the "best time" after sunset on each of the first evenings (Yallop 1997). The first evening that falls in Yallop's zones A or B (visible to the naked eye; or A to C with "binoculars") is the sighting; the moon's Day 1 is the next day. Days run from midnight to midnight.
* In the far north the young moon often sets before the sun on late-summer and autumn evenings. When no evening up to three days after the new moon passes the test, the moon is given 30 days and the next one begins ("not sighted" in the Year table). A sighting is never accepted before the 29th day, so every moon has 29 or 30 days.
* **Dark moon.** Day 1 is the day after the local date of the astronomical new moon.
* Shaded days at the end of a moon, from the day before the next new moon, are *ch'enenh toteget*, 'period with no moon, between (named) months' (LTDD p. 310).

## The year and the leap moon

The year has twelve moons, or thirteen in a leap year. Moon 4, *benenh noxwdetiyi* 'month it crusts' (March), plays the part of the Hebrew month Nisan. The leap moon, *ch'eyona' nondedekdenh* 'when bald eagles fly back' (LTDD p. 112), is placed before it, where the Hebrew calendar adds its second Adar.

* **Hebrew 19-year cycle (default).** The Nisan moon of each spring is the moon whose Day 1 is nearest 1 Nisan of the fixed Hebrew calendar. Leap years are then the Hebrew leap years: years 3, 6, 8, 11, 14, 17 and 19 of the cycle.
* **Hebrew spring rule.** The Nisan moon is the first moon whose 15th day falls on or after the local date of the March equinox (the rule behind the cycle: the equinox may not fall after 15 Nisan).

The year begins with the winter-solstice moon, three moons (four in a leap year) before moon 4, and is named by the Gregorian years it spans ("2026–27").

## The days of the week

Sky Moons numbers the days Day 1 (Sunday) to Day 7 (Saturday); the day names themselves count from Monday. The Lower Tanana names count from Monday, *dranh tl'oghenh* 'the following day': Tuesday is *notix drana* 'second day', and so on to Friday, *oɬts'ena drana* 'the fifth day'. Saturday is *dranh tr'edranh* and Sunday *dranhyit*.

## The moon names

The names are those recorded in the Lower Tanana Dene Dictionary. Several moons have more than one name; the others are shown in the pop-ups. Speakers did not all use the same set, and the match between moon names and Gregorian months is approximate.

| # | Moon | Meaning | Month | LTDD page |
|---|---|---|---|---|
| 1 | tanasro'iltayhde | sun is carried back into water | December, winter solstice | 345 |
| 2 | niɬdrasrodedax de | when the sun divides the days | winter solstice, January | 507 |
| 3 | dega' nosro'uthdenik | when the sun comes back up | February | 116 |
| 13th (leap) | ch'eyona' nondedekdenh | when bald eagles fly back | February, March | 112 |
| 4 | benenh noxwdetiyi | month it crusts | March | 348 |
| 5 | benenh noch'endet'wghi | month birds fly back | April | 310 |
| 6 | benenh totr'iyhtr'elyayhde | month we put canoes in the water | May | 413 |
| 7 | benenh ch'edeghasrde | birds sit on their nests | June | 200 |
| 8 | benenh noch'edeleghi | month fish come back | July | 273 |
| 9 | nothdlaghi nagha' | the late salmon | August-September | 273 |
| 10 | nuchuni nagha' | bull moose month | September (also given as October) | 303 |
| 11 | benenh nosrextelyayi | month hook is carried around | October, November | 503 |
| 12 | benenh notr'exwlniyi | month of telling | December (stories were told in November and December) | 309 |

## Subsistence notes

Each moon's pop-up lists subsistence first. The notes come from the English translations of the dictionary's Lower Tanana examples (quoted exactly) and from the Moose Creek Bluff monograph (summarized). A note is placed in the moon whose month it names; where the source names only a season, the app places it in a moon of that season.

## The rock art

The figures are traced from J. Louis Giddings' 1940 sketches of the Moose Creek Bluff pictographs (Gutoski and Smith, eds., 2026). The monograph's authors read the tally marks of the two sled groups as eight cold and four warm lunar months (pp. 339-340), so the four-mark summer sled is placed on a warm moon (June) and the eight-mark winter sled on a cold one (October). The rest of the pairing of figures and moons is decoration.

## The Episcopal calendar

Easter is computed with the Gregorian rule. Principal Feasts, Sundays, Feasts of our Lord, other Major Feasts, fasts, Ember and Rogation days and the lesser feasts follow the precedence and transfer rules of the Book of Common Prayer (1979, pp. 15-18) and Lesser Feasts and Fasts 2024. Colors are customary.

Every season, Principal Feast, Feast of our Lord, Major Feast, fast, special Sunday, day of devotion and commemoration opens a pop-up with a short summary (church_notes.py). The summaries were written for this app in plain words; they are not the Church's own biographies, which are in Lesser Feasts and Fasts 2024. Ordinary Sundays open the note on their season.

## ADF&G seasons

`data/adfg_seasons.csv` (174 rows) lists the hunting, trapping, fishing and bird seasons for Units 20A, 20B (with the Fairbanks and Minto Flats Management Areas), 20C and 20F and the Tanana River fisheries, each with its source. It was compiled on 8 December 2026, mainly from the Alaska Administrative Code, Title 5, and 50 CFR 92, because the ADF&G booklets could not be downloaded; rows that rely on secondary sightings of the booklets are marked "not confirmed". `docs/ADFG_SOURCES.md` lists the documents, the open questions and the emergency orders known on that date.

The open and close columns keep the regulation's words. Month-day dates are placed in the regulatory year 1 July 2026 to 30 June 2027 (calendar year 2026 for sport fishing); "by emergency order", "year-round" and similar entries are listed but never shown as opening or closing on a day. The Moon page marks the days on which a season opens or closes; the Today page lists the seasons open today. Check ADF&G before you go.

## Checks

See `docs/VALIDATION.md` for the checks run and their results.

## The Alaska Orthodox calendar

The Diocese of Alaska of the Orthodox Church in America keeps the Julian ("old") calendar. Fixed feasts fall on their Julian dates, 13 days later in the civil calendar from 1900 to 2100 (Christmas on 7 January, Theophany on 19 January), and Pascha follows the Julian Paschalion. The feasts, fasts, saints, Church Slavonic names and summaries come from Sky Paschalion's tables for the Orthodox Church in America (tools/build_orthodox.py writes orthodox_data.py); the saints of Alaska that Sky Paschalion does not list (the Synaxis of All Saints of Alaska, Juvenaly, Peter the Aleut, Jacob Netsvetov, Olga of Kwethluk) were added from the Orthodox Church in America. The Moon page shows Pascha, the Great Feasts, the fast days and the first day of each great fast; the Church year page has everything, with each day's old-style date.

## The Moon page and the church

The Moon page lists only the Episcopal Principal Feasts, Feasts of our Lord, Major Feasts and fasts (and the Orthodox equivalents above). Sundays, Holy Week, commemorations of saints and days of devotion are on the Church year page.

## Sky lore and sky signs (Cannon 2021)

The sky pop-ups add the Lower Tanana whole-sky constellation Nogheyoli, the morning and evening stars, northern lights, sundogs and solstice customs, from the Lower Tanana Dene Dictionary (whose appendix H1-6 is Cannon and Engles' Nogheyoli) and Chris Cannon's 2021 dissertation. Notes that Cannon gives for the Northern Dene in general, not for Lower Tanana in particular, say so.

Two signs are computed. The first crescent's tilt is worked out 40 minutes after sunset on the evening of first sighting: "lying back" when the Sun is within 35 degrees of straight below the Moon (the horns point up, like a bowl), "standing upright" when it is 60 degrees or more to the side. The moon's dog is a planet (Jupiter, Venus, Saturn, Mars) or bright star (Aldebaran, Regulus, Spica, Antares, Pollux, the Pleiades) within 6 degrees of the Moon at the darkest of 20:00 to 04:00 local time when the Moon is up and the Sun at least 6 degrees down. The readings of both signs are the elders', as Cannon reports them; the app only says where the crescent and the dog are.

## Plants, medicine and materials

The subsistence notes now include plant harvests through the year (sap in June, wild rhubarb and sedge, fireweed and high-bush cranberries in July, the late-summer berries, Indian potato in the fall, bog cranberries after freeze-up), more fish, birds and small game, and a year-round list of medicines (Labrador tea, sage, spruce pitch) and materials (spruce roots, snowshoe and sled wood, firewood, moss, skins). The year-round list is on the Subsistence page and in the yearly-round pop-up; everything is from the Lower Tanana Dene Dictionary, with quotations exactly as printed.
