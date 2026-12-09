# How Sky Ch'aldzeek works

> **Sky Moons note.** This page comes from the stand-alone Sky Chaldzeek app, the Upper Tanana app that is now part of Sky Moons. Its Upper Tanana files are now in `languages/upper_tanana/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Sky Ch'aldzeek is the Upper Tanana sibling of Sky Dodetili (Lower Tanana), Sky Unenh (Middle Tanana) and Sky Gheldzeey (Tanacross). It uses the same astronomy, church calendars and layout; the language, the moons and the subsistence sentences are Upper Tanana, from Paul Milanowski's *Nee'aaneegn' Tetlin Dictionary* (2007; cited "TD"). *ch'aldzeek* is 'moon' (TD NV p. 13).

## The moons

Each moon begins at the place chosen in the settings (the default is Tetlin, 63.1369° N, 142.5203° W; Northway Village, Naabia Niign, Tok, Tanacross, Lake Mansfield, Dihthaadn, and Fairbanks are also offered).

* **First crescent (default).** For every new moon the app computes, from the NASA JPL DE440s ephemeris, the young crescent at the "best time" after sunset on each of the first evenings (Yallop 1997). The first evening that falls in Yallop's zones A or B (visible to the naked eye; or A to C with "binoculars") is the sighting; the moon's Day 1 is the next day. Days run from midnight to midnight.
* In the far north the young moon often sets before the sun on late-summer and autumn evenings. When no evening up to three days after the new moon passes the test, the moon is given 30 days and the next one begins ("not sighted" in the Year table). A sighting is never accepted before the 29th day, so every moon has 29 or 30 days.
* **Dark moon.** Day 1 is the day after the local date of the astronomical new moon.
* Shaded days at the end of a moon, from the day before the next new moon, are days when no moon is seen. The Tetlin dictionary has no words for the phases of the moon, so the app composes five phrases from attested words, all flagged 'composed: check': *ch'aldzeek kol* 'no moon' (new), *ch'aldzeek hǫǫts'eek* 'the moon is narrow' (crescent), *ch'aldzeek elk'aa* 'the moon is fat' (growing toward the full), *ch'aldzeek tatnelts'ak* 'the moon is full', and *ch'aldzeek hǫǫtsuul* 'the moon is small' (waning). Their parts and pages are in `docs/WORD_SOURCES.md`.

## The year and the thirteenth moon

The Upper Tanana year, as Robert McKennan recorded it (*The Upper Tanana Indians*, 1959, pp. 111-112), began in October with the moon of the bull-moose rut, and had a thirteenth, intercalary moon. A Sky Ch'aldzeek year therefore begins with the October moon, *niichuun saa* (McKennan's *nitcun-sa*, 'moon when the bull moose ruts'), and is named by the Gregorian years it spans ("2026–27").

* **Solstice rule (default).** The December moon, *ch'ǫǫ saa* (McKennan's *tcitciun-sa*, 'hook-game moon'), is always the moon that holds the December solstice at the chosen place. When thirteen new moons separate one December moon from the next, the year has thirteen moons, and the extra moon, *ch'it'ąą' deltal saa* (McKennan's *tcitan-sea-sa*, 'moon when the leaves turn red'), **ends the year**, after the September moon, where McKennan lists his intercalary moon; the solstice rule itself is the sibling apps' rule, not a recorded Upper Tanana one. At Tetlin from 1951 to 2100 this gives 55 years of thirteen moons in 150 (about 7 in 19), and the first moon of a year begins between 24 September and 23 October.
* **Hebrew 19-year cycle.** The March moon, *ch'ishyaann' saa* (McKennan's *jishan-sa*, 'eagle moon'), is placed as Sky Dodetili places its Nisan moon: the moon whose Day 1 is nearest 1 Nisan of the fixed Hebrew calendar. The thirteenth moon still ends the year.
* **Hebrew spring rule.** The March moon is the first moon whose 15th day falls on or after the local date of the March equinox.

## The days of the week

Sky Moons numbers the days Day 1 (Sunday) to Day 7 (Saturday); the day names themselves count from Monday. The Tetlin dictionary has no names for the days. All seven are derived and flagged: Monday to Friday are 'first' to 'fifth day', the dictionary's *ch'ittheh* 'first' and numerals with *dziin* 'day' (TD NV pp. 6, 18), after the Lower Tanana pattern (Tuesday *notix drana* 'second day' and so on); Saturday *dziin ts'ą' dziin* 'the day toward the day' follows the Middle Tanana and Tanacross Saturday; Sunday *dziin shiit choh* is the dictionary's word for a holiday, 'day of special significance' (TD NV p. 9), used in the place of Lower Tanana *dranhyit*. See `docs/WORD_SOURCES.md`.

## The moon names

The moon names are the Upper Tanana calendar that Robert McKennan recorded in 1929-30 from three old men (*The Upper Tanana Indians*, 1959, pp. 111-112). "These calendars, while taken at different times of the year, all started with October; and they agreed in the sequence of the months and in most of the names, but not in all." McKennan wrote them in his own spelling (his *c* is the *ch* sound) and noted that "the suffix *sa* is the native term for moon"; Tetlin *saa* is 'sun' (TD NV p. 13). For January, March, August, September and the intercalary moon he gives two names.

The Tetlin dictionary has no month names. As Gerad Smith chose, the app **shows each moon first in a Tetlin-spelling form** built from McKennan's name and meaning with attested Tetlin words, flagged 'derived: check', and **McKennan's recorded form beside it** with its page:

* Where McKennan's first word matches a Tetlin word, the app writes that word with *saa*: *nitcun-sa* → *niichuun saa* (*niichuun* 'bull moose'), *tabe-sa* → *dibee saa*, *tcitciun-sa* → *ch'ǫǫ saa* (*ch'ǫǫ* the old-time Christmas hook), *satco* → *saa choh* 'big moon', *jishan-sa* → *ch'ishyaann' saa* 'eagle moon', *tcit-thai-sa* → *ch'itthaayh saa* 'hawk moon', *tcikai-sa* → *ch'igaay saa*, *tcitan-sea-sa* → *ch'it'ąą' deltal saa* 'red leaves moon'.
* Where McKennan's name is a description with no clear Tetlin match, the app writes the description with Tetlin words and the Lower Tanana pattern of a clause with *de'* 'when' (TD NV p. 14; LTDD p. 507): *dziin nniah de'* 'when the day is long' (McKennan's *niltce-atc-dec* itself ends in *-dec*), *dhüh nanelshąą de' saa* 'moon when the fur grows again' (his *hatca-de-sa* has the same clause + *de* + *sa* shape), *diniign elk'aa de' saa*, *dhüh łtaanihshąą de' saa*. May is *chiidn saa* 'soft snow moon'.
* For March and the intercalary moon the app writes McKennan's second name, whose first word it can match (*jishan-sa*, *tcitan-sea-sa*); his first names (*tcit-thia-sa* 'moon of the cold winds', *dinde-ditcin-kla-sa* 'moon when the moose horn peels and turns white') are shown beside them.

| # | Moon (Tetlin spelling, derived) | McKennan's name (page) | McKennan's meaning | Month |
|---|---|---|---|---|
| 1 | niichuun saa | nitcun-sa (p. 111) | moon when the bull moose ruts | October |
| 2 | dibee saa | tabe-sa (p. 111) | moon when the sheep ruts | November |
| 3 | ch'ǫǫ saa | tcitciun-sa (p. 111) | hook-game moon | December, solstice time |
| 4 | saa choh | satco (p. 111) | big moon. The sun begins to appear again after a long sleep | January |
| 5 | dziin nniah de' | niltce-atc-dec (p. 112) | moon when the days grow longer | February |
| 6 | ch'ishyaann' saa | jishan-sa (p. 112) | eagle moon | March |
| 7 | ch'itthaayh saa | tcit-thai-sa (p. 112) | hawk moon | April |
| 8 | chiidn saa | ulthlua-sa (p. 112) | moon when the snow is soft during the day but freezes at night | May |
| 9 | ch'igaay saa | tcikai-sa (p. 112) | moon when the young animals are born | June |
| 10 | dhüh nanelshąą de' saa | hatca-de-sa (p. 112) | moon when the new hair appears on animals. The moose comes down off the hill | July |
| 11 | diniign elk'aa de' saa | natcel-ka-sa (p. 112) | moon when the moose fat is ready | August |
| 12 | dhüh łtaanihshąą de' saa | nadil-be-sa (p. 112) | moon when the animals take on their winter coats | September |
| 13 | ch'it'ąą' deltal saa | tcitan-sea-sa (p. 112) | moon when the leaves turn red | early fall, when needed |

Every Tetlin form was read from the page images of the scanned dictionary (supplied by Gerad Smith), not from its OCR text; McKennan's names were read from the page images of the 1959 book.

## Upper Tanana words

All the Upper Tanana words come from Paul Milanowski, ***Nee'aaneegn' Tetlin Dictionary*** (2007, derived and updated from the Tetlin Junior Dictionary of 1979), cited by section and printed page: "TD NV p. N" (Non-Verb Section), "TD V p. N" (Verb Section, General Category) and "TD VS p. N" (Verb Section, Special Category). The dictionary's spelling is kept, with its hooks (ą, ę, į, ǫ), ł and ü. Every form carries a standing: attested (in the dictionary at the page given), composed (a phrase of attested words put together by the app) or derived (built from Tetlin words by Lower Tanana word-formation patterns). Composed and derived forms carry a yellow 'composed: check' or 'derived: check' flag. The full list, with sources and how each form was built, is in `docs/WORD_SOURCES.md`; `tools/check_utwords.py` checks it.

## Subsistence notes

Each moon's pop-up lists subsistence first, in three groups:

1. **Tetlin Dictionary sentences** about the work of that time of year (setting traps, fishing, berry picking, drying fish and so on), quoted with their English and page. The dictionary's sentences do not name a month: the app places each in the moon whose work it describes.
2. **McKennan's Upper Tanana notes**, for every month: from *The Upper Tanana Indians* (1959), chiefly Animal Food and Vegetable Food (pp. 32-37), Chief Sam's account of the yearly round (pp. 46-47), Hunting, Snares and Fishing (pp. 47-62) and the hook-game moon (pp. 103-105); and from his 1929-30 field journals at Chisana, Nabesna and Tetlin (Craig Mishler and William E. Simeone, eds., *Tanana and Chandalar: The Alaska Field Journals of Robert A. McKennan*, University of Alaska Press, 2006), each journal note giving the place and date of the entry. They cover caribou drives and fences, moose, sheep, hares, muskrats, ducks and geese, the July whitefish weirs, and the plants: the spring roots (probably *Hedysarum*), the muskrat's root caches, willow buds, blueberries and highbush cranberries.
3. **The neighbors' notes**, labelled: the Tanacross people's round (Haynes and Simeone 2007; Simeone 1990, 1998) and the Tanana downriver (Smith 2020).

The Subsistence page also lists the dictionary's plant words (its Berries and Plant categories, NV pp. 3, 15) and McKennan's notes on plants used as medicine and material (McKennan 1959 pp. 37-38, 40-41, 49, 62, 69, 109). Quotations from McKennan and the journals were checked word for word against text copies of the PDFs by `tools/check_utwords.py`.

## The rock art

The figures are traced from J. Louis Giddings' 1940 sketches of the Moose Creek Bluff pictographs (Gutoski and Smith, eds., 2026), as in the sibling apps. **Moose Creek Bluff is downriver, in Middle Tanana country, well downriver of the upper Tanana**; the figures are kept as decoration from the Tanana Valley. The monograph's authors read the tally marks of the two sled groups as eight cold and four warm lunar months (pp. 339-340), so the four-mark summer sled is placed on a warm moon and the eight-mark winter sled on a cold one. The rest of the pairing of figures and moons is decoration.

## The Episcopal calendar

Click any feast, fast, saint's day, Sunday, devotion or season name (Advent, Lent, Holy Week and so on) for a short summary. The summaries are in `episcopal_notes.py`, written for this app from the Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024; every one of the 280 calendar names has one, and a test checks that every name the calendar produces finds its summary.

Easter is computed with the Gregorian rule. Principal Feasts, Sundays, Feasts of our Lord, other Major Feasts, fasts, Ember and Rogation days and the lesser feasts follow the precedence and transfer rules of the Book of Common Prayer (1979, pp. 15-18) and Lesser Feasts and Fasts 2024. Colors are customary.

## The Alaska Orthodox calendar

The Church year page opens with a statement on why these calendars are included (Gerad Smith's wording) and a switch, 'Church calendar', that shows one calendar at a time: the Episcopal calendar, or the Alaska Orthodox calendar of the Orthodox Church in America, Diocese of Sitka and Alaska, with the Julian date of each day beside the civil date. The Today page lists the day's Orthodox Pascha, Great Feasts and fasts. The diocese keeps the Julian (Old) calendar, so a fixed feast falls 13 days after its date in the church books (from 1900 to 2099): the Nativity of Christ, 25 December, is 7 January, and St Herman, 13 December, is 26 December. Pascha follows the Orthodox rule (the Julian paschal tables).

The feasts, the four fasts and Great Lent, their names and summaries are taken from Sky Paschalion's tables for the Orthodox Church in America (`orthodox_data.py`, generated from them). All the saints' days in Sky Paschalion's Orthodox Church in America list are included (95 entries, among them St Herman, St Innocent, St Tikhon, St Alexis Toth, St Raphael of Brooklyn and the Synaxis of the Saints of North America), and, added from oca.org, St Jacob Netsvetov (26 July), the Synaxis of All Saints of Alaska (24 September, with the protomartyr Juvenaly and Peter the Aleut) and St Olga of Kwethluk (27 October, 9 November civil). The Church year page lists every one of these holy days when the Alaska Orthodox calendar is chosen; the Moon page and Today card show only Pascha, the Great Feasts and the fasts.

## Which church days are on which page

The Moon page shows only the Episcopal Principal Feasts, Feasts of our Lord, Major Feasts and fasts, and the Orthodox Pascha, Great Feasts and fasts. Sundays, lesser feasts, saints' days, devotions and seasons are on the Church year page. The Today page follows the same rule, and also names the Orthodox fast in progress.

## Church history

On the Church year page each calendar has a short history from Simeone. The nearest mission history in the app's sources is that of Tanacross, next door, and each note says so: the Episcopal mission at Tanana Crossing begun at Chief Isaac's request, its first missionaries from 1912, the missionaries' dealings with the potlatch, and Christmas carols sung "in the Tanacross language and in English" (Simeone 1990 pp. 36, 57-58; 1998 p. 123); and, for the Orthodox calendar, the upper Tanana ties to the Ahtna of Mentasta, Chistochina and Gulkana and how far the upper Tanana lay from the Russian posts (Simeone 1998 p. 115; 1990 p. 48). The Tetlin dictionary has several church words (*T'oodįht'ay* 'God', *T'oodįht'ay xaah hach'uuneltan shyah* 'church', *gįįhee* 'missionary, preacher', *jiliis* 'cross', *deltheel* 'bell', *dagn nan' k'et* 'heaven'; TD NV pp. 3-12); these are shown in the church pop-up, and feast and season names are in English.

## Sky lore from Cannon 2021

The moon pop-up adds notes from Chris M. Cannon's comparative study of Northern Dene sky knowledge (PhD dissertation, University of Alaska Fairbanks, 2021): how the phases of the moon were described, signs read in the moon, and the solstice. Each note says whose knowledge it is.

## ADF&G seasons

The table is the one compiled for Sky Dodetili and is shared unchanged. Upper Tanana country is in Game Management Unit 12 (Tetlin, Northway, Tok, Tanacross, the upper Tanana), with 20D (Dot Lake, Healy Lake) and 20E (Ketchumstuk, the Fortymile) next door. **Rows written only for Units 12, 20D or 20E have not been compiled**; these units appear only where a row names them with other units. The default 'Areas' choice, "Unit 12 (with 20D and 20E): Upper Tanana country", shows those rows. Tetlin National Wildlife Refuge has federal subsistence rules of its own. Check the ADF&G booklets and the Federal Subsistence Board regulations for these units.

`data/adfg_seasons.csv` (174 rows) lists the hunting, trapping, fishing and bird seasons for Units 20A, 20B, 20C and 20F and the Tanana River fisheries, each with its source. It was compiled on 8 December 2026, mainly from the Alaska Administrative Code, Title 5, and 50 CFR 92; rows that rely on secondary sightings of the booklets are marked "not confirmed". `docs/ADFG_SOURCES.md` lists the documents, the open questions and the emergency orders known on that date.

The open and close columns keep the regulation's words. Month-day dates are placed in the regulatory year 1 July 2026 to 30 June 2027 (calendar year 2026 for sport fishing). The Moon page marks the days on which a season opens or closes; the Today page lists the seasons open today. Check ADF&G before you go.

## Checks

See `docs/VALIDATION.md` for the checks run and their results.

## The Year wheel picture

The year wheel is drawn as an SVG picture. Streamlit 1.67 removes SVG drawn straight into a page (st.html cleans it out), which left the wheel blank. The wheel is now sent as an image (an `<img>` holding the SVG as a data URI), which Streamlit leaves alone. A test checks that no page sends SVG straight into the page and that the wheel picture is well-formed.
