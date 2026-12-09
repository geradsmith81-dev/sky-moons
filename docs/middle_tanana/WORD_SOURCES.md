# Middle Tanana words in Sky Unenh: sources and forms to check

> **Sky Moons note.** This page comes from the stand-alone Sky Unenh app, the Middle Tanana app that is now part of Sky Moons. Its Middle Tanana files are now in `languages/middle_tanana/`, the shared engine is in `core/`, and the tests are in `tests/`. Where this page names a file in the old layout, look for it there. Church and mission history has been corrected since (see `core/church_history.py` and the top-level HOW_IT_WORKS.md).

Every Middle Tanana form in the app is listed in `mt_words.py` with its standing. This file lists the forms that are **not** written in the lexicon, so that speakers and linguists can check them. It is generated from `mt_words.py`; `tools/check_mtlex.py` confirms that every attested form, and every attested part of a composed or derived form, is on the cited line of the lexicon file.

Source of the attested forms: James Kari (compiler), Middle Tanana Dene lexicon, Toolbox file `MTlexicon-current-july10.lex`, version 2.3 (2019). Line numbers are lines of that file, counted from 1. The file is not shipped with the app.

Standing of a form:

* **attested**: written in the lexicon at the line given;
* **composed**: a phrase put together by the app from attested words. Each word is attested; the phrase is not;
* **derived**: a word the lexicon lacks, built from attested Middle Tanana roots by the word-formation patterns of the Lower Tanana Dene Dictionary (Kari 2024). A proposal only.

In the app, composed and derived forms carry a yellow flag reading 'composed: check' or 'derived: check'.

## Composed and derived forms

| Form | Meaning | Standing | Built from (lexicon line) | How |
|---|---|---|---|---|
| dzeenyiit tl'ąą | after Sunday | derived | dzeen (7404); -yiit (25129); tl'ąą (15600) | Lower Tanana dranh tl'oghenh 'the following day' has no Middle Tanana match in the lexicon. Built from the derived Sunday name and tl'ąą 'after' (MT lexicon l. 15600). The least certain of the day names. |
| naatiix dzeen | second day | derived | naatiix (17986); dzeen (7404) | Lower Tanana notix drana 'second day'. naatiix 'twice' (MT lexicon l. 17986, EM37) matches LT notix; dzeen is 'day' (l. 7404). |
| taax dzeen | third day | derived | taaxu deetaan (17080); taaxde (25220); dzeen (7404) | Lower Tanana tox drana. taax- 'three times' is in taaxu deetaan 'thirty' (MT lexicon l. 17080) and taaxde 'three times' (l. 25220). |
| deneyh dzeen | fourth day | derived | deneyhxu deetaan (5513); dzeen (7404) | Lower Tanana deneyh drana. deneyh- 'four times' is in deneyhxu deetaan 'forty' (MT lexicon l. 5513). |
| ałts'en dzeen | fifth day | derived | ałts'en uk'et (1265); ałts'enxu deetaan (1267); dzeen (7404) | Lower Tanana oɬts'ena drana 'the fifth day'. ałts'en- 'five' is in ałts'en uk'et 'fifteen' (MT lexicon l. 1265) and ałts'enxu deetaan 'fifty' (l. 1267). |
| dzeenyiit | Sunday, holiday | derived | dzeen (7404); -yiit (25129) | Lower Tanana dranhyit 'Sunday, holiday': LT dranh 'day' matches MT dzeen; LT -yit 'inside' matches MT -yiit 'inside P' (MT lexicon l. 25130). |
| tetth zaa' naaghiłgheetl | the moon got dark: new moon, no moon seen | composed | tetth zaa' (17956); naaghiłgheetl (9471) | tetth zaa' 'moon' + naaghiłgheetl 'it got dark' (MT lexicon l. 9471, NMn). |
| tetth zaa' noch'eteedlchaax | the moon starts to get larger: waxing crescent | composed | tetth zaa' (17956); unen saa noch'eteedlchaax (25772) | From the January name unen saa noch'eteedlchaax 'month sun starts to get larger' (MT lexicon l. 25772), with tetth zaa' 'moon' in place of saa 'sun'. |
| tetth zaa' teełchox | the moon is kind of big: waxing gibbous | composed | tetth zaa' (17956); teełchox (3284) | teełchox 'it is kinda big' (MT lexicon l. 3284). |
| tetth zaa' dlebaaddhe | the moon is round: full moon | composed | tetth zaa' (17956); dlebaaddhe (2493) | dlebaaddhe 'it is round' (MT lexicon l. 2493). |
| tetth zaa' naateetlgheetl | the moon is starting to get dark: waning gibbous | composed | tetth zaa' (17956); naateetlgheetl (9475) | naateetlgheetl 'it is starting to get dark' (MT lexicon l. 9475, NMn). |
| tetth zaa' naaghełgheł | the moon is getting dark: waning crescent | composed | tetth zaa' (17956); naaghełgheł (9473) | naaghełgheł 'it is getting dark' (MT lexicon l. 9473, NMn). |

## Fishing, food and house words (Mishler 1986)

All attested. The lexicon form is shown; Craig Mishler's spelling from Abraham Luke (Goodpaster dialect) is given beside it.

| Form | Meaning | Lexicon line | Mishler 1986 |
|---|---|---|---|
| ushyii ch'elegh | fish trap (Goodpaster), lit. '(fish) swim in it' | 14138 (JGa, Mishler 86) | uushii ch'elegh, p. 15 |
| hwtsith | fish weir, fish fence | 21290 | hwtseth, p. 17 |
| dzennax | whole fermented fish; storage pit for fermented fish (Goodpaster) | 7647 (AL6) | dzanax, p. 16 |
| łuuge che'e | king salmon | 14587 | king salmon, p. 15 |
| thiyi | 'dog' salmon, late chum salmon | 6896 | chum or dog salmon, p. 18 |
| dlaat shyex | moss house, winter house (Goodpaster) | 7030 (Mishler 86) | dlaat zhax, p. 29 |
| -dheth | skin, skin house (Goodpaster) | 6819 (RMa) | ch'edheth zhax, p. 29 |
| Xuteth Cheeg Xut'een | Delta River mouth people (can include the Goodpaster band) | 17914 | Teth Chaege 'Big Delta village', p. 15 |

## Plant and material words

All attested, as the lexicon writes them.

| Form | Meaning | Lexicon line |
|---|---|---|
| tth'iigha' jige' | blueberry, lit. 'real berries' | 10769 |
| ntl'et | lowbush cranberry | 19894 (MBn) |
| neełteedzi | bog cranberry, lit. 'one that reclines' | 17740 (NMn) |
| jiiz naaghe' | crowberry, red bearberry, lit. 'camprobber's eye' | 10756 (AL5) |
| naandenuuy | red currants | 16794 |
| xos t'ąą' | rose | 10196 |
| tsaath | wild potato (Hedysarum alpinum) | 20552 (MBn) |
| guuth | wild rhubarb | 8728 |
| ch'elaak'iy' | large Hudson Bay tea (Labrador tea) | 12911 (MBn) |
| tth'enhmene' | wormwood, artemisia | 2910 |
| k'iiyh | birch, birch bark | 12596 |
| k'iił | birch sap | 12614 |
| dzeex | spruce pitch | 7376 |
| łts'iyh | birch fungus, fungus ashes | 22478 (RMa) |
| k'iy' | willow | 12891 |
| ch'elaataane' | inner willow bark, cambium | 17311 (JGa, Al5) |
| xeyh | spruce roots | 10002 (RMa) |
| dlaat | moss | 7021 (NMn) |
| t'egheth | cottonwood | 9909 |
| duuł | dry wood, firewood, fuel | 5989 (JGa, NMn, RMa) |
| tsiyh | ochre | 21090 (MBn) |
| ch'eniye' | mushroom | 16362 (JGa) |

## Day names

The lexicon records only Saturday, *dzeenh ts'ę' dzeen* (line 7411). The other six names follow the Lower Tanana pattern (LTDD p. 164), in which Tuesday to Friday are the 'second' to 'fifth day' and Sunday is the 'inside day' (holiday). Monday is the least certain: the Lower Tanana *dranh tl'oghenh* 'the following day' has no Middle Tanana match in the lexicon.

## The calendar of moons

The twelve moon names and the thirteenth moon are attested; see the table in `HOW_IT_WORKS.md`. Their order and the September start follow Andrews (1975, p. 69) and Smith (2022, p. 80). Placing the thirteenth moon, *ninchuun naaghe'*, after the first moon is the app's choice; the lexicon says only that it is the intercalary moon (line 3772).

## Spelling

Forms are written as the lexicon writes them, in Unicode NFC with the straight apostrophe and the barred l (ł). Where the lexicon gives two spellings of a name (for example *unenh* and *unen*), the app keeps the spelling of the entry it cites.
