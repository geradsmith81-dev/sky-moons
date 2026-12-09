# How Sky Gheldzeey works

> **Sky Moons note.** This page comes from the stand-alone Sky Gheldzeey app, the Tanacross app that is now part of Sky Moons. Its Tanacross files are now in `languages/tanacross/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Sky Gheldzeey is the Tanacross sibling of Sky Dodetili (Lower Tanana) and Sky Unenh (Middle Tanana). It uses the same astronomy, church calendars and layout; the language, the moons, the subsistence notes and the history are Tanacross. *gheldzey* is 'moon' in McRoy's *Beginning Tanacross Dictionary* (1973, p. 6); the Tanacross Learners' Dictionary writes *gheldzeey*.

## The moons

Each moon begins at the place chosen in the settings (the default is Tanacross, 63.3762° N, 143.3570° W; Lake Mansfield, Dihthâad, Ketchumstuk, Dot Lake, Healy Lake, Tok and Fairbanks are also offered).

* **First crescent (default).** For every new moon the app computes, from the NASA JPL DE440s ephemeris, the young crescent at the "best time" after sunset on each of the first evenings (Yallop 1997). The first evening that falls in Yallop's zones A or B (visible to the naked eye; or A to C with "binoculars") is the sighting; the moon's Day 1 is the next day. Days run from midnight to midnight.
* In the far north the young moon often sets before the sun on late-summer and autumn evenings. When no evening up to three days after the new moon passes the test, the moon is given 30 days and the next one begins ("not sighted" in the Year table). A sighting is never accepted before the 29th day, so every moon has 29 or 30 days.
* **Dark moon.** Day 1 is the day after the local date of the astronomical new moon.
* Shaded days at the end of a moon, from the day before the next new moon, are days when no moon is seen. The Tanacross sources have no word for them, so the app names them in English. The phases are named with the Learners' Dictionary's three words: *gheldzeey na'ít-'ąą* 'waxing moon' for every phase before the full moon, *gheldzeey k'énéls̲h̲ąą'* 'full moon', and *gheldzeey nâa'at-'ąą* 'waning moon' for every phase after it.

## The year and the thirteenth moon

No Tanacross account of the start of the year was found in the sources. McKennan's Upper Tanana year began with the moose-rutting moon in the fall, and the Middle Tanana year in September, so a Sky Gheldzeey year begins with the September moon, *wunenh ch'et'ą̆ą' dit-tsiig* 'month when the leaves turn yellow', and is named by the Gregorian years it spans ("2026–27").

* **Solstice rule (default).** The December moon, *wunenh nach'ehjedh*, is always the moon that holds the December solstice at the chosen place. When thirteen new moons separate one December moon from the next, the year has thirteen moons, and the extra moon, *wunenh ch'et'ą̆ą' delt'eł* 'month when the leaves are red' (derived), **ends the year**, after *jeg zaa'* 'berry month'. This follows McKennan's Upper Tanana count, whose thirteenth moon was the one when the leaves turn red. The solstice rule itself is the sibling apps' rule, not a recorded Tanacross one. At Tanacross from 1951 to 2100 this gives 55 years of thirteen moons in 150 (about 7 in 19), and the first moon of a year begins between 25 August and 24 September.
* **Hebrew 19-year cycle.** The March moon, *Ch'es̲h̲ăan' S̲ăa'* 'eagle month', is placed as Sky Dodetili places its Nisan moon: the moon whose Day 1 is nearest 1 Nisan of the fixed Hebrew calendar. The thirteenth moon still ends the year.
* **Hebrew spring rule.** The March moon is the first moon whose 15th day falls on or after the local date of the March equinox.

## The days of the week

Sky Moons numbers the days Day 1 (Sunday) to Day 7 (Saturday); the day names themselves count from Monday. Neither the Tanacross Learners' Dictionary nor McRoy 1973 has names for the days. All seven are derived and flagged: Monday to Friday are 'first' to 'fifth day', the dictionary's numerals with *dzeen* 'day', after the Lower Tanana pattern (Tuesday *notix drana* 'second day' and so on); Saturday *dzeen ts'į' dzeen* follows the Middle Tanana Saturday; Sunday *dzeenyiit* 'inside day' follows Lower Tanana *dranhyit*. See `docs/WORD_SOURCES.md`.

## The moon names

Eleven of the twelve moon names are the month names of the Tanacross Learners' Dictionary (Irene Arnold and Gary Holton, Alaska Native Language Center, 2009; the ANKN Tanacross glossary), in its spelling, with its tone marks and underlined letters. Five are 'X s̲ăa'' ('X month', with the possessed form of *saa* 'sun, month'), four begin with *wunenh* 'month of', and January and July are phrases about the sun. The dictionary gives no literal translation for the December, January and February names; *łdíikeey s̲ăa'* (February) may be 'second month', since *łdíikeyh* is 'two', but that is the app's guess. July's name, *saa dze'edeex dé'*, is nearly the dictionary's phrase for the winter solstice, *saa dzé'edeex de'* 'when the sun divides'.

The dictionary has no name for August. The app derives *jêg s̲ăa'* 'berry month' after the 'X s̲ăa'' names, and the thirteenth moon *wunenh ch'et'ą̆ą' delt'eł* 'month when the leaves are red' after the September name and McKennan's thirteenth Upper Tanana moon. Both are flagged 'derived: check'.

| # | Moon | Meaning | Month | Standing |
|---|---|---|---|---|
| 1 | wunenh ch'et'ą̆ą' dit-tsiig | month when the leaves turn yellow | September | attested |
| 2 | nén' tenh k'et | frozen ground month | October | attested |
| 3 | Demee S̲ăa' | sheep month | November | attested |
| 4 | wunenh nach'ehjedh | December (the TLD gives no literal translation) | December, solstice time | attested |
| 5 | saa xts'i'indeex de' | January (the TLD gives no literal translation) | January | attested |
| 6 | łdíikeey s̲ăa' | February (perhaps 'second month') | February | attested |
| 7 | Ch'es̲h̲ăan' S̲ăa' | eagle month | March | attested |
| 8 | Ch'etthaayh S̲ăa' | red-tailed hawk month | April | attested |
| 9 | Ch'egaay S̲ăa' | baby animal month | May | attested |
| 10 | wunenh ch'et'ą̆ą' nes̲h̲eegh | the month the leaves grow | June | attested |
| 11 | saa dze'edeex dé' | when the sun divides | July | attested |
| 12 | jêg s̲ăa' | berry month | August | derived |
| 13 | wunenh ch'et'ą̆ą' delt'eł | month when the leaves are red | late summer to fall, when needed | derived |

Every attested form was read from the page images of a PDF of the online dictionary (printed 8 December 2026). Each moon's pop-up also gives the Middle Tanana counterpart where there is one, and McKennan's Upper Tanana moon for that time of year (Robert McKennan, *The Upper Tanana Indians*, 1959, as summarized by T. Neil Davis, 1976).

## Tanacross words

Two dictionaries are used. The month names and the moon, sun, sky, season, day and church words come from the **Tanacross Learners' Dictionary** (cited "TLD" with its English headword) and keep its spelling. The harvest, animal and other words come from [Nancy] McRoy, ***Beginning Tanacross Dictionary*** (typescript, August 1973), cited by page, and keep McRoy's older spelling, including McRoy's underlined letters (McRoy *gheldzey*, *xaey*, *ług*; TLD *gheldzeey*, *xey*, *łuug*). A few place and culture words come from the ethnographies. Every form carries a standing: attested (in a source), composed (a phrase of attested words put together by the app) or derived (built from Tanacross words by the word-formation patterns of the *Lower Tanana Dene Dictionary* and the Middle Tanana lexicon). Composed and derived forms carry a yellow 'derived: check' or 'composed: check' flag. The full list, with sources and how each form was built, is in `docs/WORD_SOURCES.md`; `tools/check_tcwords.py` checks it.

## Subsistence notes

Each moon's pop-up lists subsistence first: hunting, fishing, trapping, gathering (berries, roots, greens, medicines, birch sap), wood, bark and other materials (birch bark, spruce bark and roots, spruce for spears, ochre, burning to renew moose browse), preparing and storing food, moving camp, and feasts and potlatches. The notes come from:

* Terry L. Haynes and William E. Simeone, *Upper Tanana Ethnographic Overview and Assessment* (ADF&G Technical Paper 325, 2007): the Mansfield-Ketchumstuk seasonal round (pp. 28-34);
* William E. Simeone, *Identity, History and the Northern Athabaskan Potlatch* (PhD thesis, McMaster University, 1990): the Tanacross year of his 1987 fieldwork, the potlatch and the mission;
* William E. Simeone, "The Northern Athabaskan Potlatch in East-Central Alaska, 1900-1930" (*Arctic Anthropology* 35(2), 1998);
* Gerad M. Smith, *Ethnoarchaeology of the Middle Tanana Valley, Alaska* (PhD dissertation, UAF, 2020): the Tanana seasonal round (pp. 64-78: the round on pp. 70-72, houses, tools and the use of fire). These notes describe the Tanana downriver, or the Tanana Valley in general, and say so;
* the Tanacross Learners' Dictionary, for the birch sap note.

Notes from Haynes and Simeone p. 37 describe the upper Tanana bands to the south (Tetlin, Northway, Nabesna) and say so. The Subsistence page also lists the plant, tree, bark and material words of the Tanacross Learners' Dictionary (all attested, none constructed).

A note is placed in the moon whose month it names; where the source gives only a season, the app places it in a moon of that season. Quotations are the sources' own words, checked against the texts by `tools/check_tcwords.py`. The 13th moon carries the late-summer and early-fall notes.

## The rock art

The figures are traced from J. Louis Giddings' 1940 sketches of the Moose Creek Bluff pictographs (Gutoski and Smith, eds., 2026), as in the sibling apps. **Moose Creek Bluff is downriver, in Middle Tanana country, not in Tanacross country**; the figures are kept as decoration from the Tanana Valley. The monograph's authors read the tally marks of the two sled groups as eight cold and four warm lunar months (pp. 339-340), so the four-mark summer sled is placed on a warm moon and the eight-mark winter sled on a cold one. The rest of the pairing of figures and moons is decoration.

## The Episcopal calendar

Click any feast, fast, saint's day, Sunday, devotion or season name (Advent, Lent, Holy Week and so on) for a short summary. The summaries are in `episcopal_notes.py`, written for this app from the Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024; every one of the 280 calendar names has one, and a test checks that every name the calendar produces finds its summary.

Easter is computed with the Gregorian rule. Principal Feasts, Sundays, Feasts of our Lord, other Major Feasts, fasts, Ember and Rogation days and the lesser feasts follow the precedence and transfer rules of the Book of Common Prayer (1979, pp. 15-18) and Lesser Feasts and Fasts 2024. Colors are customary.

## The Alaska Orthodox calendar

The Church year page opens with a statement on why these calendars are included (Gerad Smith's wording) and a switch, 'Church calendar', that shows one calendar at a time: the Episcopal calendar, or the Alaska Orthodox calendar of the Orthodox Church in America, Diocese of Sitka and Alaska, with the Julian date of each day beside the civil date. The Today page lists the day's Orthodox Pascha, Great Feasts and fasts. The diocese keeps the Julian (Old) calendar, so a fixed feast falls 13 days after its date in the church books (from 1900 to 2099): the Nativity of Christ, 25 December, is 7 January, and St Herman, 13 December, is 26 December. Pascha follows the Orthodox rule (the Julian paschal tables).

The feasts, the four fasts and Great Lent, their names and summaries are taken from Sky Paschalion's tables for the Orthodox Church in America (`orthodox_data.py`, generated from them). All the saints' days in Sky Paschalion's Orthodox Church in America list are included (95 entries, among them St Herman, St Innocent, St Tikhon, St Alexis Toth, St Raphael of Brooklyn and the Synaxis of the Saints of North America), and, added from oca.org, St Jacob Netsvetov (26 July), the Synaxis of All Saints of Alaska (24 September, with the protomartyr Juvenaly and Peter the Aleut) and St Olga of Kwethluk (27 October, 9 November civil). The Church year page lists every one of these holy days when the Alaska Orthodox calendar is chosen; the Moon page and Today card show only Pascha, the Great Feasts and the fasts.

## Which church days are on which page

The Moon page shows only the Episcopal Principal Feasts, Feasts of our Lord, Major Feasts and fasts, and the Orthodox Pascha, Great Feasts and fasts. Sundays, lesser feasts, saints' days, devotions and seasons are on the Church year page. The Today page follows the same rule, and also names the Orthodox fast in progress.

## Church history at Tanacross

On the Church year page each calendar has a short history from Simeone: the Episcopal mission at Tanana Crossing begun at Chief Isaac's request, its first missionaries from 1912, the missionaries' dealings with the potlatch, and Christmas carols sung "in the Tanacross language and in English" (Simeone 1990 pp. 36, 57-58; 1998 p. 123); and, for the Orthodox calendar, the Tanacross ties to the Ahtna of Mentasta, Chistochina and Gulkana and how far the upper Tanana lay from the Russian posts (Simeone 1998 p. 115; 1990 p. 48). The dictionaries have only a few church words (TLD *delttheel* 'bell', *jeliis* 'religious cross', *xexnindeyh* 'he or she prayed'; McRoy *delthel* 'bell'); these are shown in the church pop-up, and feast and season names are in English.

## Sky lore from Cannon 2021

The moon pop-up adds notes from Chris M. Cannon's comparative study of Northern Dene sky knowledge (PhD dissertation, University of Alaska Fairbanks, 2021): how the phases of the moon were described, signs read in the moon, and the solstice. Each note says whose knowledge it is.

## ADF&G seasons

The table is the one compiled for Sky Dodetili and is shared unchanged. Tanacross country is in Game Management Units 12 (Tanacross, Tok, the upper Tanana), 20D (Healy Lake, Dot Lake) and 20E (Ketchumstuk, the Fortymile). **Rows written only for Units 12, 20D or 20E have not been compiled**; these units appear only where a row names them with other units. The default 'Areas' choice, "Units 12, 20D and 20E: Tanacross country", shows those rows. Check the ADF&G booklets for these units.

`data/adfg_seasons.csv` (174 rows) lists the hunting, trapping, fishing and bird seasons for Units 20A, 20B, 20C and 20F and the Tanana River fisheries, each with its source. It was compiled on 8 December 2026, mainly from the Alaska Administrative Code, Title 5, and 50 CFR 92; rows that rely on secondary sightings of the booklets are marked "not confirmed". `docs/ADFG_SOURCES.md` lists the documents, the open questions and the emergency orders known on that date.

The open and close columns keep the regulation's words. Month-day dates are placed in the regulatory year 1 July 2026 to 30 June 2027 (calendar year 2026 for sport fishing). The Moon page marks the days on which a season opens or closes; the Today page lists the seasons open today. Check ADF&G before you go.

## Checks

See `docs/VALIDATION.md` for the checks run and their results.

## The Year wheel picture

The year wheel is drawn as an SVG picture. Streamlit 1.67 removes SVG drawn straight into a page (st.html cleans it out), which left the wheel blank. The wheel is now sent as an image (an `<img>` holding the SVG as a data URI), which Streamlit leaves alone. A test checks that no page sends SVG straight into the page and that the wheel picture is well-formed.
