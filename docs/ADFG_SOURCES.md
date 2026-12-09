# ADF&G seasons for the Tanana Valley: notes (compiled 8 Dec 2026)

This table and these notes were first compiled for Sky Dodetili (Lower Tanana) and are shared by every language in Sky Moons. They cover Units 20A, 20B, 20C and 20F and the Tanana River fisheries. Units that have not been compiled appear only in rows that name them with other units. Check the ADF&G booklets for them. Each language's coverage gaps are listed in section 4.

Companion to `data/adfg_seasons.csv` (shipped under that name) (174 rows; 13 columns: category, species, area, residency, hunt_type, open, close, limit, notes, reg_year, source_title, source_url, source_page).

## 1. Access problem and the substitute source (read first)

- **ADF&G regulation PDFs and web pages could not be downloaded.** Network access to adfg.alaska.gov was granted. However, every ADF&G URL tried (regulation PDFs, unit pages) returned the site's own firewall page, "Request Rejected", to the sandbox's standard HTTP client. The User-Agent was not changed to get around this. So the 2026-2027 Alaska Hunting Regulations, the 2026-2027 Trapping Regulations, the 2026-2027 Migratory Game Bird Regulations, the 2026 Northern Alaska Sport Fishing Regulations Summary and the ADF&G emergency-order PDFs were **not read in full**.
- **Primary source used instead: the Alaska Administrative Code (5 AAC), official text from the Alaska Legislature BASIS site** (www.akleg.gov/basis/aac.asp, print view, retrieved 8 Dec 2026). The ADF&G booklets are simplified summaries of these sections. Chapters read: 5 AAC 85 (hunting seasons and bag limits), 84.270 (furbearer trapping), 92.520/92.530/92.540 (refuges, management areas, controlled use areas), 01.205-01.249 (Yukon Area subsistence finfish), 05.200 and 05.367 (District 6 boundaries; Tanana River Salmon Management Plan), 77.155-77.190 (Yukon personal use), 74 (Tanana River Area sport fishing), 75 (statewide sport gear) and 99.015 (nonsubsistence areas).
- **AAC currency.** The web text has no history notes or "current through" statement. It does include provisions dated 4/25/2026 (Tanana sport fishing repeals from the Nov 2025 Board of Fisheries meeting) and "before July 1, 2026" sheep provisions, so it reflects at least spring 2026 actions. The Interior Board of Game cycle did not meet in winter 2026. ADF&G's 29 Jun 2026 release says only the winter 2026 **Southeast and Southcentral** Board of Game regulations were not yet in effect, so Unit 20 should be unaffected. This is an inference.
- **Booklet values, 2026 announcements and EO titles** were seen only through search-engine snippets of official ADF&G pages and PDFs, plus federal DOI/BLM bulletins. Rows that rely on a snippet say so in `notes`. They should be checked against the PDFs when access is possible.
- **Page numbers.** The AAC has no pages, so `source_page` gives the AAC section. For the hunting booklet, the Unit 20 section is about pp. 103-107 according to the snippets (not verified). No other booklet page numbers could be confirmed.

## 2. Documents used (version / date)

| Document | Version / date | How accessed |
|---|---|---|
| Alaska Administrative Code, Title 5 (chapters listed above) | Web text retrieved 2026-12-08; includes amendments dated through 4/25/2026 | Full text (akleg.gov) |
| 50 CFR 92.5, 92.11, 92.30, 92.31 (Alaska spring/summer migratory bird subsistence harvest) | eCFR point-in-time 2026-12-04; 92.31 last amended 91 FR 37340, 23 Jun 2026 | Full text (ecfr.gov API) |
| 50 CFR 20.132 (subsistence use of snowy owls/cormorants) | eCFR 2026-12-04 | Full text |
| 2026-2027 Alaska Hunting Regulations (ADF&G), eff. 1 Jul 2026-30 Jun 2027, 144 pp. | 2026-27 | Search snippets only (PDF blocked) |
| 2026-2027 Hunting Regulations: Fur Animals/Small Game section (smgame.pdf) | 2026-27 | Search snippets only |
| 2026-2027 Alaska Migratory Game Bird Hunting Regulations (waterfowl.pdf) | 2026-27 | Search snippets only |
| 2026-2027 Alaska Trapping Regulations | 2026-27 | NOT accessed (the only snippet seen was from an older edition) |
| 2026 Northern Alaska Sport Fishing Regulations Summary | 2026 (issued spring 2026) | NOT accessed; the AAC 5 AAC 74 text was used |
| ADF&G sport-fish release "Tanana River Drainage King Salmon Sport Fishery Closed" (EO 3-KS-U-01-26) | effective 19 Feb 2026 to 30 Sep 2026 | Search snippet |
| ADF&G Interior (Tanana) sport fishing report 2026 (EOs 3-CS-U-09-26, 3-CS-U-17-26) | 2026 | Search snippet |
| ADF&G release on Nov 2025 Board of Fisheries Tanana sport changes | effective with the 2026 booklet | Search snippet |
| ADF&G Wildlife EO and news list (wcnews.main) | viewed via index Dec 2026 | Search snippet (titles only) |
| ADF&G advisory "Fall Fortymile Caribou Season in Zones 1 and 4 to Close August 21" (R3-AA-26-3500) | Aug 2026 | Search snippet |
| ADF&G Yukon Salmon page (District 6 schedules 11 Aug, 1 Sep, 21 Sep 2026; Fall Update #9, 22 Sep 2026) | 2026 | Search snippet (titles only) |
| Federal Subsistence Board / DOI bulletins for TSA 03-KS-08-26, 03-FC-06-26, 03-FC-11-26, the Sep 4 opening and the end-of-season schedule | Jun-Sep 2026 | Search snippets. Each says it matches a named ADF&G advisory announcement |

## 3. What is covered

- **Hunting (GMU 20A, 20B including the Fairbanks Management Area, Creamer's Refuge and the Minto Flats Management Area, 20C, 20F):** moose (all sub-areas, resident and nonresident, registration/drawing/targeted/youth); caribou; black bear; brown bear; Dall sheep; wolf; wolverine; coyote; red fox; lynx; snowshoe hare; grouse; ptarmigan. Special-area rules are recorded from 5 AAC 92.520/92.530/92.540.
- **Trapping:** beaver, coyote, red fox, lynx, marten, mink/weasel, muskrat, land otter, squirrels, wolf, wolverine.
- **Fishing, subsistence:** standing District 6 salmon schedule, gear, permits and limits (6-A, 6-B, Old Minto Area, Kantishna/Toklat); non-salmon; Minto Flats pike plan; the Fairbanks Nonsubsistence Area exclusion; the chronology of 2026 in-season actions.
- **Fishing, personal use:** Subdistrict 6-C salmon; Fairbanks Nonsubsistence Area whitefish/sucker permits.
- **Fishing, sport (Tanana River Area):** general limits; king salmon (regulation and 2026 EO); other salmon; Arctic grayling (Chena upper/lower, general, Chatanika); northern pike (Tolovana/Minto Flats season Apr 15-Oct 14); sheefish; whitefish; burbot; ice fishing and spearing; Piledriver Slough/Moose Creek; Toklat closure.
- **Birds:** fall migratory game bird seasons for Unit 20 (Northern zone); Chena Slough and Creamer's Refuge restrictions; AMBCC/USFWS spring/summer subsistence season for the Interior region, with eligibility notes.

## 4. What is NOT covered or NOT confirmed

- **Middle Tanana:** Unit 20D (Delta, the Goodpaster River and Healy Lake) is not compiled; it appears only in rows that name it with other units.
- **Tanacross:** Units 12 (Tanacross, Tok), 20D (Dot Lake, Healy Lake) and 20E (Ketchumstuk, the Fortymile) are not compiled.
- **Upper Tanana:** Unit 12 (Tetlin, Northway, Tok) and the neighboring Units 20D (Dot Lake, Healy Lake) and 20E (Ketchumstuk, the Fortymile) are not compiled.
- **Koyukon:** Game Management Units 21 (Nulato, Kaltag, Koyukuk, Galena, Ruby) and 24 (Huslia, Hughes, Allakaket), and the Yukon River fisheries of Districts 4 and 5, are not compiled. Only the eastern edge of Koyukon country (Unit 20F at Tanana and Manley, Unit 20C in the Kantishna) is in this table.

1. Actual 2026-27 **lynx trapping** dates for Unit 20, which are set under the lynx harvest tracking strategy. Only the AAC maximum (Nov 1-Mar 15) is given.
2. **Remainder of 20B caribou close date:** the AAC says Sep 30, but a booklet snippet suggests Sep 20.
3. **Fortymile/White Mountains winter caribou (RC867)** state season status on 8 Dec 2026. The fall 2026 legal animal was one bull, not the AAC maximum of "up to 3 caribou".
4. **20A antlerless moose hunts:** the fall 2026 drawing hunts were cancelled (news-release title). The status of the registration antlerless hunts and the 2026-27 reauthorization of other antlerless hunts (20B, Minto Flats, Middle Fork Chena, FMA) was not confirmed.
5. **Targeted moose hunts** (opened by EO) and the **targeted caribou hunt AC999**: no 2026-27 EOs were seen.
6. **Ptarmigan EO R3-8-26:** the EO text was not read. Its dates and bags come from the booklet snippet (Aug 10-Feb 28, 20/40; Mar 1-Apr 30, 5/10).
7. **Brown bear 20C/20F and moose 20C youth/registration:** the AAC web layout is garbled; the values are a best reading.
8. **Chatanika River grayling** spring catch-and-release: present in the 2025 booklet but not found in the current AAC.
9. **Chum salmon sport EO dates** for 3-CS-U-09-26 and 3-CS-U-17-26.
10. **Personal-use 6-C salmon open/close dates:** not fixed in regulation. Whitefish/sucker personal-use permit terms.
11. **AMBCC village eligibility** for Minto, Nenana and Manley Hot Springs (inferred from the excluded-area definitions only). The 2027 spring/summer season could be amended by a 2027 Federal Register rule.
12. **Federal subsistence regulations** for federal public lands (36 CFR 242 / 50 CFR 100; new 2026-27/2027-28 wildlife rule published 27 Oct 2026) are not tabulated. They can differ, e.g. federal lynx seasons.
13. Licence, tag, harvest-ticket, sealing, HIP and duck-stamp requirements, methods-and-means detail, Dalton Highway Corridor rules (20F) and predator-control areas are not tabulated.
14. **No 2027-28 tables** were found published for hunting/trapping. The 2027 drawing-permit supplement (e.g. YC831 for RY2027) exists, but its seasons were not captured.
15. **Effective time of the Fortymile Zone 2 caribou closure** (EO R3-10-26, issued 1 Sep 2026): 5 Sep 2026 at 23:59 according to a news report only (see section 6).

## 5. Seasons set or changed in-season (flag in the app)

- **Yukon/Tanana subsistence and personal-use salmon:** the standing schedule is in regulation, but ADF&G sets the actual periods, gear and closures every summer and fall by EO/advisory announcement (5 AAC 01.210(b), 05.367, 77.173). King salmon have been closed or heavily restricted since 2021. Yukon king directed fishing is under a multi-year rebuilding closure (news coverage; not verified on an official page).
- **Chena/Salcha king salmon sport fishery:** managed by EO (5 AAC 74.060); closed for 2026.
- **Minto Flats pike:** the Chatanika harvest-area ice fishery closes by EO at 1,500 pike (Jan 1 to ice-out). ADF&G may cut sport bags by EO.
- **Hunting:** targeted moose/caribou hunts, Fortymile caribou quotas and zone closures, grouse and ptarmigan bag reductions, and antlerless-hunt cancellations are all set by EO or discretionary permit.

## 6. Emergency orders and actions relevant on 8 December 2026

- **None of the 2026 salmon closures is still in force.** King sport closure EO 3-KS-U-01-26 ran to 30 Sep 2026. The chum sport closure was rescinded. District 6 subsistence restrictions were removed at 08:00 on 22 Sep 2026 (ADF&G Fall Advisory #24, as reported by the federal bulletin). Standing regulations apply.
- **Ptarmigan, Units 12/20/25C: EO R3-8-26 (6 Aug 2026) is in force.** As printed in the booklet: 20/day, 40 in possession through Feb 28; then 5/day, 10 in possession Mar 1-Apr 30.
- **Fortymile caribou:** RC860 fall hunt closed (Zones 1 & 4 on 21 Aug 2026, EO R3-9-26; Zone 2 by EO R3-10-26, issued 1 Sep 2026; effective 5 Sep 2026 23:59 per a news report, not confirmed). EO numbers and titles are from the ADF&G Wildlife EO list (adfg.alaska.gov / awc.adfg.alaska.gov wcnews.main), seen through search snippets; the EO texts were not read. The state winter RC867 status is not confirmed. The federal winter hunt opened 27 Oct 2026 (BLM; federal lands, federally qualified users only).
- **20A antlerless draw moose hunts:** cancelled for fall 2026. Those seasons have ended.
- No Region III wildlife EO dated after 1 Sep 2026 appeared in the snippets seen. The list may be incomplete.

## 7. Caveats for app use

- Month-day values come from regulation. "last day of Feb" is kept as written in regulation.
- Two-period seasons are written as "09-01; 11-21" / "09-30; 11-27" in one row. Year-specific 2026 actions use full dates.
- "General hunt only" or "subsistence hunt only" is kept in `hunt_type` for residents. Subsistence hunts do not apply inside nonsubsistence areas (the Fairbanks Nonsubsistence Area covers the FNSB).
- ADF&G itself warns that booklets are simplified and that EOs take precedence. The app should show users the EO link and the date it last checked.
