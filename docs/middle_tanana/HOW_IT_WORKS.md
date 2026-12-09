# How Sky Unenh works

> **Sky Moons note.** This page comes from the stand-alone Sky Unenh app, the Middle Tanana app that is now part of Sky Moons. Its Middle Tanana files are now in `languages/middle_tanana/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

## The moons

Each moon begins at the place chosen in the settings (the default is Salcha, Sah Cheeget, 64.5225° N, 146.9269° W).

* **First crescent (default).** For every new moon the app computes, from the NASA JPL DE440s ephemeris, the young crescent at the "best time" after sunset on each of the first evenings (Yallop 1997). The first evening that falls in Yallop's zones A or B (visible to the naked eye; or A to C with "binoculars") is the sighting; the moon's Day 1 is the next day. Days run from midnight to midnight.
* In the far north the young moon often sets before the sun on late-summer and autumn evenings. When no evening up to three days after the new moon passes the test, the moon is given 30 days and the next one begins ("not sighted" in the Year table). A sighting is never accepted before the 29th day, so every moon has 29 or 30 days.
* **Dark moon.** Day 1 is the day after the local date of the astronomical new moon.
* Shaded days at the end of a moon, from the day before the next new moon, are days when no moon is seen. The lexicon has no word for them; the app uses the composed phrase *tetth zaa' naaghiłgheetl* 'the moon got dark', flagged for checking.

## The year and the thirteenth moon

The Salcha year began in September (Andrews 1975, p. 69; Smith 2022, p. 80). A Sky Unenh year therefore begins with *ninchuundeeghi* 'bull moose rutting time' and is named by the Gregorian years it spans ("2026–27").

* **Solstice rule (default).** *saa tsidl* 'small sun' (December, "solstice time") is always the moon that holds the December solstice at the chosen place. When thirteen new moons separate one *saa tsidl* from the next, the year between them has thirteen moons, and the extra moon, *ninchuun naaghe'* 'bull moose's eye', which the lexicon records as the intercalary moon (line 3772), follows the first moon in the fall. The lexicon does not say where the extra moon went; its place after the first moon is the app's choice. At Fairbanks from 1950 to 2100 this gives 56 years of thirteen moons in 151 (about 7 in 19), and the first moon of a year begins between 15 August and 13 September.
* **Hebrew 19-year cycle.** The March moon, *ch'etthaa zaa'*, is placed as Sky Dodetili places its Nisan moon: the moon whose Day 1 is nearest 1 Nisan of the fixed Hebrew calendar. The thirteenth moon still follows the first moon.
* **Hebrew spring rule.** The March moon is the first moon whose 15th day falls on or after the local date of the March equinox.

## The days of the week

Sky Moons numbers the days Day 1 (Sunday) to Day 7 (Saturday); the day names themselves count from Monday. The lexicon records only Saturday, *dzeenh ts'ę' dzeen*. The other names are derived from the Lower Tanana pattern (Tuesday to Friday are the 'second' to 'fifth day'; Sunday the 'inside day') with Middle Tanana words, and are flagged in the app: Monday *dzeenyiit tl'ąą*, Tuesday *naatiix dzeen*, Wednesday *taax dzeen*, Thursday *deneyh dzeen*, Friday *ałts'en dzeen*, Sunday *dzeenyiit*. See `docs/WORD_SOURCES.md`.

## The moon names

The names are those recorded in the Middle Tanana lexicon (James Kari, version 2.3), chiefly from Mertie Baggen's notes (MBn), Janice Gould's 1982 notes (JGn) and Andrews 1975 (EA). Several moons have more than one name; the others are shown in the pop-ups. Speakers did not all use the same set, and the match between moon names and Gregorian months is approximate.

| # | Moon | Meaning | Month (lexicon gloss) | Lexicon line | Sources |
|---|---|---|---|---|---|
| 1 | ninchuundeeghi | bull moose rutting | September | 3765 | MBn, JGn |
| 13th (added) | ninchuun naaghe' | bull moose's eye | fall: moose season, big moon time, fall moon | 3769 | EA, CMC |
| 2 | unenh taazeexdeegh | slush ice moves down | October | 26013 | MBn, EA |
| 3 | unenh tatedetiigi | it starts to freeze | October, November | 17819 | MBn, JGn, EA |
| 4 | saa tsidl | small sun | December, solstice time | 25765 | MBn, EA |
| 5 | unen saa noch'eteedlchaax | sun grows larger | January | 25772 | EA 1975 |
| 6 | ch'eyaan' zaa' | eagle sun | February | 25776 |  |
| 7 | ch'etthaa zaa' | hawk sun | February-March | 22650 | MBn, JGn, EA |
| 8 | unenh xwluu dezeeghi | snow goes soft | April | 26007 | EA |
| 9 | ch'et'ąą' zaa' | leaves come out | May-June | 18482 | MBn, EA |
| 10 | unenh ch'edegaayi | animals give birth | June | 8062 | JGn |
| 11 | unenh ch'eleghi | fish are running | July | 14131 | MBn, JGn |
| 12 | ch'et'ąą' tsiik zaa' | leaves turn yellow | August | 21101 | JGn |

## Words not in the lexicon

Every Middle Tanana form carries a standing: attested (in the lexicon, with its line), composed (a phrase of attested words put together by the app) or derived (built from Middle Tanana roots by Lower Tanana word-formation patterns). Composed and derived forms carry a yellow "check" flag. The list for speakers to check is in `docs/WORD_SOURCES.md`.

## Subsistence notes

Each moon's pop-up lists subsistence first. The notes come from the lexicon's example sentences (quoted exactly, with their line), from Smith 2022 (quoted exactly, with the page), from Andrews 1975 (paraphrased, because the available copy is an OCR text) and from the Moose Creek Bluff monograph (summarized). A note is placed in the moon whose month it names; where the source names only a season, the app places it in a moon of that season.

## The rock art

The figures are traced from J. Louis Giddings' 1940 sketches of the Moose Creek Bluff pictographs (Gutoski and Smith, eds., 2026). Moose Creek Bluff, *Ddheł Edeeniileni*, is in Middle Tanana country; the lexicon notes "Yochukh made drawings here" (line 14271). The monograph's authors read the tally marks of the two sled groups as eight cold and four warm lunar months (pp. 339-340), so the four-mark summer sled is placed on a warm moon (June) and the eight-mark winter sled on a cold one (October). The rest of the pairing of figures and moons is decoration.

## The Episcopal calendar

Click any feast, fast, saint's day, Sunday, devotion or season name (Advent, Lent, Holy Week and so on) for a short summary. The summaries are in `episcopal_notes.py`, written for this app from the Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024; every one of the 280 calendar names has one, and a test checks that every name the calendar produces finds its summary.

Easter is computed with the Gregorian rule. Principal Feasts, Sundays, Feasts of our Lord, other Major Feasts, fasts, Ember and Rogation days and the lesser feasts follow the precedence and transfer rules of the Book of Common Prayer (1979, pp. 15-18) and Lesser Feasts and Fasts 2024. Colors are customary.

## The Alaska Orthodox calendar

The Church year page opens with a statement on why these calendars are included (Gerad Smith's wording) and a switch, 'Church calendar', that shows one calendar at a time: the Episcopal calendar, or the Alaska Orthodox calendar of the Orthodox Church in America, Diocese of Sitka and Alaska, with the Julian date of each day beside the civil date. The Today page lists the day's Orthodox Pascha, Great Feasts and fasts. The diocese keeps the Julian (Old) calendar, so a fixed feast falls 13 days after its date in the church books (from 1900 to 2099): the Nativity of Christ, 25 December, is 7 January, and St Herman, 13 December, is 26 December. Pascha follows the Orthodox rule (the Julian paschal tables).

The feasts, the four fasts and Great Lent, their names and summaries are taken from Sky Paschalion's tables for the Orthodox Church in America (`orthodox_data.py`, generated from them). All the saints' days in Sky Paschalion's Orthodox Church in America list are included (95 entries, among them St Herman, St Innocent, St Tikhon, St Alexis Toth, St Raphael of Brooklyn and the Synaxis of the Saints of North America), and, added from oca.org, St Jacob Netsvetov (26 July), the Synaxis of All Saints of Alaska (24 September, with the protomartyr Juvenaly and Peter the Aleut) and St Olga of Kwethluk (27 October, 9 November civil). The Church year page lists every one of these holy days when the Alaska Orthodox calendar is chosen; the Moon page and Today card show only Pascha, the Great Feasts and the fasts.

## Which church days are on which page

The Moon page shows only the Episcopal Principal Feasts, Feasts of our Lord, Major Feasts and fasts, and the Orthodox Pascha, Great Feasts and fasts. Sundays, lesser feasts, saints' days, devotions and seasons are on the Church year page. The Today page follows the same rule, and also names the Orthodox fast in progress.

## Goodpaster and Big Delta notes from Mishler 1986

Craig Mishler's *Born With the River* (Alaska Division of Geological and Geophysical Surveys, 1986) records the yearly round of the Goodpaster and Big Delta band, the Salcha people's upriver neighbors, chiefly from Abraham Luke. Its notes are added to the moons with their page: the early-fall dispersal for sheep, moose and caribou; the chum salmon run at Big Delta from mid-October to early December; the November dances at Goodpaster village; ducks wintering on the open water; the late-winter move to Healy Lake and Mt. Harper for caribou; muskrat and beaver in the spring; the July king salmon traps and the fermented-fish caches; silver salmon at Clearwater Creek. The Subsistence & ADF&G page and the Reading Middle Tanana page list the fishing, food and house words in his report as the lexicon writes them, with his spelling and page beside each (for example lexicon *ushyii ch'elegh* 'fish trap', l. 14138, Mishler *uushii ch'elegh*). Quotations keep Mishler's spelling. On the Church year page, each calendar has a short history from the report: the Russian Orthodox crosses on the graves at Goodpaster village around 1900, the first Episcopal missionaries (Jules Prevost, 1892-93), Margaret Wightman at Salchaket (1909) and the mission of 1912.

The copy of the report used is an OCR text. Page numbers are the report's printed page numbers.

## Plants and other materials

The Subsistence & ADF&G page opens its moon list with a card of plants, medicines and materials used at many times of the year (spruce pitch, birch fungus and bark, willow, cottonwood, Labrador tea, eye medicines, wild iris, moss and horsetail, ochre, tended trees, ground squirrels), followed by 22 plant and material words as the lexicon writes them. Notes tied to a season are placed in the moons: berries and bear grease in the fall; the wild potato cache in October and November; old cranberries as spring medicine and winter berries at the thaw; geese and ducks, wild potato and wormwood medicine in May; birch sap, wild rhubarb and the beaver rule in June; the king salmon run and the roe cache in July; cranberries and the fall dipnet fishery in August. Sources: Andrews 1975 pp. 42-68 (paraphrased), the lexicon (speakers' words quoted with their line), Smith 2022 pp. 77-86 and Mishler 1986 p. 41. Cannon 2021 has no plant notes for this area, so none were taken from it.

## Sky lore from Cannon 2021

The moon pop-up adds notes from Chris M. Cannon's comparative study of Northern Dene sky knowledge (PhD dissertation, University of Alaska Fairbanks, 2021): how the phases of the moon were described, signs read in the moon, halos, sundogs and falling stars, and the Middle Tanana sky words that Cannon compares (star, the Traveler, northern lights, meteors, rainbow, the ring around the moon), each with its lexicon line and Cannon's page. The saa tsidl pop-up and the 12 and 13 moons page add his notes on the solstice and the months. Most of these notes come from neighboring peoples (Upper and Lower Tanana, Tanacross and others), and each says whose knowledge it is.

## ADF&G seasons

The table is the one compiled for Sky Dodetili and is shared unchanged. Middle Tanana country reaches from Salcha (Unit 20B) up the Tanana to the Goodpaster River and Healy Lake (Unit 20D). **Rows written only for Unit 20D have not been compiled**; 20D appears only where a row names it with other units. Check the ADF&G booklets for 20D.

`data/adfg_seasons.csv` (174 rows) lists the hunting, trapping, fishing and bird seasons for Units 20A, 20B (with the Fairbanks and Minto Flats Management Areas), 20C and 20F and the Tanana River fisheries, each with its source. It was compiled on 8 December 2026, mainly from the Alaska Administrative Code, Title 5, and 50 CFR 92, because the ADF&G booklets could not be downloaded; rows that rely on secondary sightings of the booklets are marked "not confirmed". `docs/ADFG_SOURCES.md` lists the documents, the open questions and the emergency orders known on that date.

The open and close columns keep the regulation's words. Month-day dates are placed in the regulatory year 1 July 2026 to 30 June 2027 (calendar year 2026 for sport fishing); "by emergency order", "year-round" and similar entries are listed but never shown as opening or closing on a day. The Moon page marks the days on which a season opens or closes; the Today page lists the seasons open today. Check ADF&G before you go.

## Checks

See `docs/VALIDATION.md` for the checks run and their results.

## The Year wheel picture

The year wheel is drawn as an SVG picture. Streamlit 1.67 removes SVG drawn straight into a page (st.html cleans it out), which left the wheel blank. The wheel is now sent as an image (an `<img>` holding the SVG as a data URI), which Streamlit leaves alone. A test checks that no page sends SVG straight into the page and that the wheel picture is well-formed.
