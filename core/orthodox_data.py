# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Alaska Orthodox calendar: the feasts, fasts and Alaskan saints of the Orthodox Church in America,
Diocese of Sitka and Alaska.

The Diocese of Alaska keeps the Julian (Old) calendar for fixed feasts (Sky Paschalion, sects.py, Orthodox Church
in America entry; OrthoChristian, 2023: "the only diocese in the OCA that is entirely on the old calendar"), and the
Orthodox Paschalion for Pascha. Every month and day below is a Julian date; orthodox.py converts it to the civil
(Gregorian) date, 13 days later from 1900 to 2099.

FIXED and MOVABLE are taken from Sky Paschalion (feasts.py, entries that apply to the Orthodox Church in America),
with their English names (names.py) and summaries (explain.py, written for Sky Paschalion). SAINTS are all the saints'
days that Sky Paschalion's saints_data.py gives for the Orthodox Church in America (texts and sources from there),
with St. Tikhon placed on his Julian date, plus entries added for the Sky apps (St. Jacob Netsvetov, the Synaxis of
All Saints of Alaska, St. Olga of Kwethluk, St. Juvenaly and St. Peter the Aleut; sources given). A saint entry with weekday/n falls on the first such
weekday after its date (0 = Monday ... 6 = Sunday).
Generated from Sky Paschalion's tables on 8 December 2026; edit by regenerating, not by hand.
"""

FIXED = [{'key': 'church_new_year',
  'name': 'Church New Year (Indiction)',
  'month': 9,
  'day': 1,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'end': None,
  'note': 'Indiction - beginning of the church year.',
  'text': '1 September, the Indiction: the start of the Byzantine church year, inherited from the Roman tax cycle. '
          'The Gospel tells of Christ reading Isaiah in the synagogue of Nazareth; since 1989 it is also a day of '
          'prayer for the environment.'},
 {'key': 'nativity_theotokos',
  'name': 'Nativity of the Theotokos',
  'month': 9,
  'day': 8,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': 'The birth of the Virgin Mary to Joachim and Anna, as told in the 2nd-century Protoevangelium of James. In '
          'the Byzantine year it is the first great feast after the new year of 1 September.'},
 {'key': 'exaltation_cross',
  'name': 'Exaltation of the Holy Cross',
  'month': 9,
  'day': 14,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': 'Also a strict fast day.',
  'text': 'The finding of the True Cross in Jerusalem by the Empress Helena (c. 326), the dedication of the Church '
          'of the Holy Sepulchre (335), and its recovery from the Persians by the emperor Heraclius (630). The Cross '
          'is raised and venerated, and Byzantine churches keep it as a fast day.'},
 {'key': 'protection_theotokos',
  'name': 'Protection of the Theotokos (Pokrov)',
  'month': 10,
  'day': 1,
  'rank': 'great',
  'kind': 'feast',
  'end': None,
  'note': 'Pokrov - kept chiefly in Slavic and Romanian use.',
  'text': 'Pokrov: the vision of St. Andrew the Fool-for-Christ in the Blachernae church at Constantinople (10th '
          'century), in which the Mother of God spread her veil over the people in protection. It is especially '
          'loved in the Slavic churches and Romania.'},
 {'key': 'entry_theotokos',
  'name': 'Entry of the Theotokos into the Temple',
  'month': 11,
  'day': 21,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': 'The presentation of the child Mary in the Temple at Jerusalem by her parents Joachim and Anna, where she '
          'was dedicated to God; the story comes from the Protoevangelium of James.'},
 {'key': 'nativity_fast',
  'name': 'Nativity Fast',
  'month': 11,
  'day': 15,
  'rank': 'great_fast',
  'kind': 'fast',
  'end': (12, 24),
  'note': "Philip's Fast, 40 days. Some Melkite use shortens it to 10-24 Dec (not applied).",
  'text': 'A fast of preparation for the Nativity of Christ, the Eastern counterpart of Advent. Its length varies: '
          "forty days in the Byzantine rite (Philip's Fast, from 15 November), forty-three in the Coptic Church, and "
          'shorter fasts in the Syriac churches.'},
 {'key': 'nativity',
  'name': 'Nativity of Christ',
  'month': 12,
  'day': 25,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': 'The birth of Jesus at Bethlehem (Matthew 1-2, Luke 2). Rome attests 25 December in 336; churches that '
          'follow the Julian calendar keep the same date, which now falls on 7 January civil, and the Coptic Church '
          'keeps it in the month of Koiak, also on 7 January civil.'},
 {'key': 'circumcision',
  'name': 'Circumcision of the Lord',
  'month': 1,
  'day': 1,
  'rank': 'great',
  'kind': 'feast',
  'end': None,
  'note': 'With St. Basil the Great.',
  'text': 'The circumcision and naming of Jesus on the eighth day after his birth (Luke 2:21). Byzantine churches '
          'keep St. Basil the Great on the same day.'},
 {'key': 'theophany_eve',
  'name': 'Eve of Theophany',
  'month': 1,
  'day': 5,
  'rank': 'fast_day',
  'kind': 'fast',
  'end': None,
  'note': '',
  'text': 'The eve of Theophany, a strict fast day in the Byzantine rite. The Great Blessing of Water is often '
          'served on this day as well as on the feast.'},
 {'key': 'theophany',
  'name': 'Theophany',
  'month': 1,
  'day': 6,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': "The Baptism of Christ in the Jordan, when the Trinity was revealed: the Father's voice and the Spirit as "
          'a dove (Matthew 3). Water is solemnly blessed and in many places a cross is thrown into a river or the '
          'sea.'},
 {'key': 'meeting_of_the_lord',
  'name': 'Meeting of the Lord (Presentation)',
  'month': 2,
  'day': 2,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': "The Byzantine name for the Presentation: the 'meeting' (Hypapante) of the infant Christ with the elder "
          "Simeon in the Temple forty days after his birth, when Simeon sang 'Lord, now lettest thou thy servant "
          "depart in peace' (Luke 2)."},
 {'key': 'annunciation',
  'name': 'Annunciation',
  'month': 3,
  'day': 25,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': "The archangel Gabriel's announcement to the Virgin Mary that she would conceive the Son of God, and her "
          'consent (Luke 1:26-38). It falls nine months before the Nativity, and even in Lent it is kept as a '
          'feast.'},
 {'key': 'nativity_john_baptist',
  'name': 'Nativity of St. John the Baptist',
  'month': 6,
  'day': 24,
  'rank': 'great',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': 'The birth of John the Baptist to the aged Zechariah and Elizabeth (Luke 1), six months before Christmas. '
          'He is one of the very few saints whose birth, not death, is celebrated.'},
 {'key': 'peter_paul',
  'name': 'Sts Peter and Paul',
  'month': 6,
  'day': 29,
  'rank': 'great',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': 'The apostles Peter and Paul, by tradition martyred in Rome under Nero in the 60s: Peter crucified and '
          "Paul beheaded. In the Byzantine rite the feast ends the Apostles' Fast."},
 {'key': 'dormition_fast',
  'name': 'Dormition Fast',
  'month': 8,
  'day': 1,
  'rank': 'great_fast',
  'kind': 'fast',
  'end': (8, 14),
  'note': '',
  'text': 'The two-week fast of 1-14 August before the Dormition of the Theotokos, kept as strictly as Great Lent '
          'except on the Transfiguration (6 August), when fish is allowed.'},
 {'key': 'transfiguration',
  'name': 'Transfiguration',
  'month': 8,
  'day': 6,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': 'Christ shone with divine light on a mountain (traditionally Tabor) before Peter, James and John, with '
          'Moses and Elijah beside him (Matthew 17). Byzantine churches bless grapes and other first fruits.'},
 {'key': 'dormition',
  'name': 'Dormition of the Theotokos',
  'month': 8,
  'day': 15,
  'rank': 'great_feast',
  'kind': 'feast',
  'end': None,
  'note': '',
  'text': "The 'falling asleep' of the Mother of God: her death in the presence of the apostles and, in tradition, "
          'her being taken bodily into heaven. It is the last great feast of the Byzantine year.'},
 {'key': 'beheading_john_baptist',
  'name': 'Beheading of St. John the Baptist',
  'month': 8,
  'day': 29,
  'rank': 'great',
  'kind': 'feast',
  'end': None,
  'note': 'Also a strict fast day.',
  'text': "The martyrdom of John the Baptist, beheaded by Herod Antipas at the request of Herodias's daughter (Mark "
          '6). In the Byzantine rite it is a strict fast day.'}]

MOVABLE = [{'key': 'zacchaeus_sunday',
  'name': 'Sunday of Zacchaeus',
  'offset': -77,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': 'Slavic usage: Sunday before the Triodion.',
  'text': 'In Slavic and Antiochian usage, the Gospel of the tax collector Zacchaeus, who climbed a tree to see '
          'Christ and repented (Luke 19). It is the first signal that the Lenten season is approaching.'},
 {'key': 'publican_pharisee',
  'name': 'Sunday of the Publican and the Pharisee',
  'offset': -70,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': 'Triodion begins.',
  'text': 'The parable of the humble tax collector and the boastful Pharisee (Luke 18). It opens the Lenten Triodion '
          'and is followed by a week without fasting, to discourage pride in fasting.'},
 {'key': 'prodigal_son',
  'name': 'Sunday of the Prodigal Son',
  'offset': -63,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The parable of the son who squandered his inheritance and was welcomed home (Luke 15): the second '
          "pre-Lenten Sunday, on repentance and the father's forgiveness."},
 {'key': 'meatfare_sunday',
  'name': 'Meatfare Sunday',
  'offset': -56,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The Sunday of the Last Judgment (Matthew 25), the last day on which meat is eaten before Pascha. The '
          "following week is 'cheese-fare': dairy, eggs and fish are still allowed."},
 {'key': 'cheesefare_sunday',
  'name': 'Cheesefare (Forgiveness) Sunday',
  'offset': -49,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': 'Forgiveness Sunday.',
  'text': "Forgiveness Sunday, recalling Adam's expulsion from Paradise; the last day for dairy and eggs. At Vespers "
          "clergy and people ask one another's forgiveness, and Great Lent begins the next day (Clean Monday)."},
 {'key': 'great_lent',
  'name': 'Great Lent',
  'offset': -48,
  'rank': 'great_fast',
  'kind': 'fast',
  'days': 48,
  'end_fixed': None,
  'note': 'Clean Monday to Holy Saturday (40 days + Lazarus Saturday, Palm Sunday and Holy Week).',
  'text': "The forty-day fast before Holy Week and Pascha, recalling Christ's forty days in the desert. "
          'Traditionally meat, dairy, eggs, fish, wine and oil are given up on most days, with relaxations at '
          'weekends and on certain feasts; it is a season of long services and almsgiving.'},
 {'key': 'lazarus_saturday',
  'name': 'Lazarus Saturday',
  'offset': -8,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The raising of Lazarus from the dead at Bethany (John 11), read as a pledge of the general resurrection. '
          'With Palm Sunday it forms the bridge between the forty days of Lent and Holy Week.'},
 {'key': 'palm_sunday',
  'name': 'Palm Sunday',
  'offset': -7,
  'rank': 'great_feast',
  'kind': 'feast',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': "Christ's entry into Jerusalem a week before the Resurrection, greeted by crowds with palm branches and "
          "cries of 'Hosanna' (in all four Gospels). It opens Holy Week; palms, olive or willow branches are blessed "
          'and carried in procession.'},
 {'key': 'holy_thursday',
  'name': 'Holy Thursday',
  'offset': -3,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': "The Last Supper: Christ's institution of the Eucharist, his washing of the disciples' feet and his "
          'betrayal in Gethsemane. Many rites wash feet during the service; the Latin Church also blesses the holy '
          'oils, and in Kerala the day is Pesaha Thursday, marked with a special unleavened bread.'},
 {'key': 'good_friday',
  'name': 'Good Friday',
  'offset': -2,
  'rank': 'fast_day',
  'kind': 'fast',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The Crucifixion, death and burial of Christ, kept as the strictest fast day of the year. Byzantine '
          'churches carry the Epitaphios (an embroidered image of Christ in the tomb) in procession; the Latin '
          'Church holds the Celebration of the Passion with veneration of the Cross and no Mass.'},
 {'key': 'holy_saturday',
  'name': 'Holy Saturday',
  'offset': -1,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The day Christ lay in the tomb and, in Christian belief, descended to the dead to free them. Night ends '
          'with the Easter Vigil; in Jerusalem the Orthodox receive the Holy Fire from the Holy Sepulchre that '
          'afternoon.'},
 {'key': 'pascha',
  'name': 'Pascha (Easter)',
  'offset': 0,
  'rank': 'feast_of_feasts',
  'kind': 'feast',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The Resurrection of Christ on the third day after the Crucifixion, the oldest and greatest Christian '
          "feast ('Feast of Feasts'). Its name comes from the Hebrew Pesach, Passover. Since the Council of Nicaea "
          '(325) it is kept on the Sunday after the first full moon of spring, but Western and Eastern churches '
          'compute that date with different calendars and tables, so the two Easters often fall on different '
          'Sundays.'},
 {'key': 'thomas_sunday',
  'name': 'Thomas Sunday',
  'offset': 7,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The Sunday after Pascha, recalling the apostle Thomas, who doubted until he touched the wounds of the '
          "risen Christ and confessed 'My Lord and my God' (John 20). Byzantine books also call it Antipascha."},
 {'key': 'mid_pentecost',
  'name': 'Mid-Pentecost',
  'offset': 24,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': "The 25th day after Pascha, half-way to Pentecost, recalling Christ teaching in the Temple 'in the midst "
          "of the feast' (John 7) and offering living water. In Greek practice water is often blessed on this day."},
 {'key': 'ascension',
  'name': 'Ascension',
  'offset': 39,
  'rank': 'great_feast',
  'kind': 'feast',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': "Christ's ascension into heaven forty days after the Resurrection, in the sight of the apostles on the "
          'Mount of Olives (Acts 1). It falls on a Thursday; some Latin dioceses move it to the following Sunday.'},
 {'key': 'pentecost',
  'name': 'Pentecost',
  'offset': 49,
  'rank': 'great_feast',
  'kind': 'feast',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The descent of the Holy Spirit on the apostles fifty days after Pascha, when they began to preach in many '
          'languages (Acts 2); often called the birthday of the Church. Byzantine churches keep it as Trinity Day, '
          'with kneeling prayers at Vespers after fifty days without kneeling.'},
 {'key': 'all_saints_sunday',
  'name': 'Sunday of All Saints',
  'offset': 56,
  'rank': 'commemoration',
  'kind': 'commemoration',
  'days': None,
  'end_fixed': None,
  'note': '',
  'text': 'The first Sunday after Pentecost in the Byzantine rite, honoring all the saints as the fruit of the Holy '
          "Spirit's descent. The Apostles' Fast begins the next day."},
 {'key': 'apostles_fast',
  'name': "Apostles' Fast",
  'offset': 57,
  'rank': 'great_fast',
  'kind': 'fast',
  'days': None,
  'end_fixed': (6, 28),
  'note': 'Monday after All Saints to 28 June; may vanish in New-Calendar years with a late Pascha.',
  'text': 'A fast after Pentecost before the feast of Sts Peter and Paul, recalling that the apostles fasted before '
          'setting out to preach. Its length depends on the date of Pascha: in the Byzantine rite it runs from the '
          "Monday after All Saints' Sunday to 28 June and may be very short or vanish."}]

SAINTS = [{'key': 's_basil_great',
  'name': 'St. Basil the Great',
  'rank': 'major',
  'note': '',
  'text': 'Archbishop of Caesarea in Cappadocia (c. 330-379), one of the three Cappadocian Fathers. He defended the '
          'divinity of the Holy Spirit against the Arians, wrote rules that still shape Eastern monasticism, and '
          'founded a large complex for the poor and sick. A Divine Liturgy bearing his name is served on several '
          "great days of the year, and in Greek homes the New Year 'Vasilopita' cake is cut in his honor.",
  'sources': ['https://www.oca.org/saints/lives/2026/01/01',
              'https://en.wikipedia.org/wiki/January_1_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 1},
 {'key': 's_john_baptist',
  'name': 'St. John the Baptist (the Forerunner)',
  'rank': 'saint',
  'note': '',
  'text': 'The prophet who prepared the way for Christ, preached repentance by the Jordan and baptized Jesus; he was '
          'beheaded at the order of Herod Antipas. Eastern Christians call him the Forerunner (Prodromos) and give '
          'him the place beside Christ on the icon screen opposite the Theotokos. Besides his nativity and '
          'beheading, the Church keeps a synaxis in his honor the day after Theophany and feasts of the finding of '
          'his head.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/07',
              'https://en.wikipedia.org/wiki/January_7_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 7},
 {'key': 's_gregory_of_nyssa',
  'name': 'St. Gregory of Nyssa',
  'rank': 'saint',
  'note': '',
  'text': 'Bishop of Nyssa (c. 335-c. 395), younger brother of Basil the Great and one of the three Cappadocian '
          'Fathers. A bold speculative theologian, he helped shape the Trinitarian faith confirmed at the Council of '
          "Constantinople in 381 and wrote influential works on the soul's endless ascent toward God, such as the "
          'Life of Moses.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/10',
              'https://en.wikipedia.org/wiki/January_10_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 10},
 {'key': 's_theodosius_cenobiarch',
  'name': 'St. Theodosius the Cenobiarch',
  'rank': 'saint',
  'note': '',
  'text': 'Palestinian monk (c. 423-529) who founded a great community (koinobion) in the Judaean desert near '
          'Bethlehem, with guesthouses and hospitals for pilgrims, the sick and the elderly. He was named head of '
          'all the cenobitic monks of Palestine, beside St. Sabbas for the hermits, and supported the Council of '
          'Chalcedon.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/11',
              'https://en.wikipedia.org/wiki/January_11_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 11},
 {'key': 's_anthony_great',
  'name': 'St. Anthony the Great',
  'rank': 'major',
  'note': '',
  'text': 'Anthony (c. 251–356) was an Egyptian Christian who gave away his inheritance and withdrew into the '
          'desert, living for decades as a hermit near the Red Sea. His Life, written by St. Athanasius, spread the '
          'monastic ideal across the Christian world, and he is called the Father of Monks. He is usually shown with '
          'a staff, a bell and sometimes a pig, and in many places animals are blessed on his day.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/17',
              'https://en.wikipedia.org/wiki/January_17_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 17},
 {'key': 's_athanasius',
  'name': 'St. Athanasius',
  'rank': 'saint',
  'note': '',
  'text': "Athanasius (c. 296–373) was patriarch of Alexandria and the leading defender of the Council of Nicaea's "
          'teaching that the Son is of one being with the Father, against Arianism. He was exiled five times for his '
          'stand. His writings include On the Incarnation and the Life of Anthony, and his Easter letter of 367 is '
          'the earliest list of exactly the 27 books of the New Testament. He is called the Apostolic and a pillar '
          'of Orthodoxy.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/18',
              'https://en.wikipedia.org/wiki/January_18_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 18},
 {'key': 's_cyril_of_alexandria',
  'name': 'St. Cyril of Alexandria',
  'rank': 'saint',
  'note': '',
  'text': 'Patriarch of Alexandria (412-444) who led the defence of the title Theotokos (Mother of God) against '
          'Nestorius and presided at the Council of Ephesus in 431. His formula of the one incarnate nature of God '
          'the Word became a touchstone of Christology, and his writings are claimed as authoritative by '
          'Chalcedonian and non-Chalcedonian churches alike.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/18',
              'https://en.wikipedia.org/wiki/January_18_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 18},
 {'key': 's_macarius_great',
  'name': 'St. Macarius the Great',
  'rank': 'saint',
  'note': '',
  'text': 'Egyptian desert father (c. 300-391), a disciple of St. Anthony, who founded the monastic settlement of '
          "Scetis in the Wadi Natrun. Known as the 'spirit-bearer' for his gentleness and gifts of discernment, he "
          'is associated with the sayings of the Desert Fathers and with homilies on the prayer of the heart; the '
          'monastery bearing his name still flourishes in Egypt.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/19',
              'https://en.wikipedia.org/wiki/January_19_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 19},
 {'key': 's_euthymius_great',
  'name': 'St. Euthymius the Great',
  'rank': 'saint',
  'note': '',
  'text': 'Armenian-born monk (377-473) who founded lavras in the Judaean desert and became a spiritual father of '
          'Palestinian monasticism. Tradition holds that he brought many Arab nomads to baptism and that his support '
          'for the Council of Chalcedon won over the empress Eudocia; St. Sabbas was among his disciples.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/20',
              'https://en.wikipedia.org/wiki/January_20_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 20},
 {'key': 's_maximus_confessor',
  'name': 'St. Maximus the Confessor',
  'rank': 'saint',
  'note': '',
  'text': 'Byzantine monk and theologian (c. 580-662) who defended the teaching that Christ has a fully human will '
          'as well as a divine one. For refusing the imperial Monothelete policy he had his tongue and right hand '
          'cut off and died in exile; the Sixth Ecumenical Council (680-681) vindicated him. His writings on '
          'deification and the liturgy are central to Orthodox spirituality.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/21',
              'https://en.wikipedia.org/wiki/January_21_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 21},
 {'key': 's_gregory_nazianzen',
  'name': 'St. Gregory Nazianzen',
  'rank': 'major',
  'note': '',
  'text': 'Gregory of Nazianzus (c. 329–390), a Cappadocian bishop and friend of St. Basil, briefly led the Church of '
          'Constantinople and presided for a time over the Council of 381. His five Theological Orations on the '
          "Trinity earned him the title 'the Theologian' in the East, and he is also counted among the Doctors of "
          'the Church in the West. He wrote much poetry and is honored as a master of Christian rhetoric.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/25',
              'https://en.wikipedia.org/wiki/January_25_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 25},
 {'key': 's_john_chrysostom',
  'name': 'St. John Chrysostom',
  'rank': 'saint',
  'note': '',
  'text': 'John (c. 347–407), a priest of Antioch, became archbishop of Constantinople in 398 and was famed for '
          "preaching that earned him the name Chrysostom, 'golden-mouthed'. His criticism of the court and the "
          'wealthy led to two exiles, and he died on the road in Pontus. His homilies on Scripture are among the '
          'most read works of the Church Fathers; the Divine Liturgy most used in the Byzantine rite bears his name, '
          'and he is a Doctor of the Church.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/27',
              'https://en.wikipedia.org/wiki/January_27_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 27},
 {'key': 's_ephrem',
  'name': 'St. Ephrem the Syrian',
  'rank': 'saint',
  'note': '',
  'text': 'Ephrem (c. 306–373) was a deacon, teacher and poet of Nisibis and later Edessa in Mesopotamia. His '
          'hundreds of hymns and verse homilies in Syriac, teaching doctrine through poetry and images, earned him '
          "the title 'Harp of the Holy Spirit'. He is honored by all the Syriac Churches and by the Byzantine "
          'tradition, and in 1920 he was declared a Doctor of the Church.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/28',
              'https://en.wikipedia.org/wiki/January_28_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 28},
 {'key': 's_three_hierarchs',
  'name': 'Synaxis of the Three Hierarchs',
  'rank': 'major',
  'note': '',
  'text': 'A joint feast of Basil the Great, Gregory the Theologian and John Chrysostom, the three great teachers of '
          'the Greek Church. Tradition holds that it was set in the 11th century to settle a dispute among the '
          'faithful about which of the three was greatest. In Greece the day is also honored as a feast of '
          'education and letters.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/30',
              'https://en.wikipedia.org/wiki/January_30_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 1,
  'day': 30},
 {'key': 's_haralambos',
  'name': 'St. Haralambos (Charalampos)',
  'rank': 'saint',
  'note': '',
  'text': 'Priest of Magnesia in Asia Minor who, tradition holds, was martyred at a very great age under Septimius '
          'Severus around 202. He is invoked against plague and sickness, and in Bulgaria honey is blessed in church '
          'on his feast.',
  'sources': ['https://www.oca.org/saints/lives/2026/02/10',
              'https://en.wikipedia.org/wiki/February_10_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 2,
  'day': 10},
 {'key': 's_polycarp',
  'name': 'St. Polycarp',
  'rank': 'saint',
  'note': '',
  'text': 'Polycarp (c. 69–155) was bishop of Smyrna in Asia Minor and, by tradition, a disciple of the Apostle '
          'John, which makes him a living link between the apostles and later generations. His Letter to the '
          'Philippians survives, and the Martyrdom of Polycarp, describing his death by fire in old age, is the '
          'oldest detailed account of a Christian martyrdom. He is honored as a martyr and Apostolic Father by '
          'Churches of both East and West.',
  'sources': ['https://www.oca.org/saints/lives/2026/02/23',
              'https://en.wikipedia.org/wiki/February_23_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 2,
  'day': 23},
 {'key': 's_forty_martyrs_of_sebaste',
  'name': 'The Forty Martyrs of Sebaste',
  'rank': 'saint',
  'note': '',
  'text': 'The Forty Martyrs were Roman soldiers of the Twelfth Legion who, tradition holds, were left to freeze on '
          'a frozen lake at Sebaste in Lesser Armenia around AD 320 for refusing to renounce Christ under Licinius. '
          'When one of them gave up, a guard who had witnessed the scene took his place, keeping their number at '
          'forty. Their story was preached by Basil the Great and is honored in almost every ancient church.',
  'sources': ['https://www.oca.org/saints/lives/2026/03/09',
              'https://en.wikipedia.org/wiki/March_9_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 3,
  'day': 9},
 {'key': 's_gregory_the_great',
  'name': 'St. Gregory the Great',
  'rank': 'saint',
  'note': '',
  'text': 'Gregory (c. 540–604), a Roman prefect turned monk, became Pope in 590 and governed Rome through plague, '
          'famine and Lombard invasion. He sent Augustine of Canterbury to evangelise the English, wrote the '
          "Pastoral Rule and the Dialogues, and gave his name to Gregorian chant. Called 'the Dialogist' in the "
          'East, he is a Doctor of the Church; 3 September is the day of his consecration as Pope.',
  'sources': ['https://www.oca.org/saints/lives/2026/03/12',
              'https://en.wikipedia.org/wiki/March_12_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 3,
  'day': 12},
 {'key': 's_gabriel_archangel',
  'name': 'St. Gabriel the Archangel',
  'rank': 'saint',
  'note': '',
  'text': "The archangel who in Scripture interprets Daniel's visions, announces the birth of John the Baptist to "
          'Zechariah and brings the Annunciation to the Virgin Mary. Eastern churches keep a synaxis in his honor '
          "the day after the Annunciation, and he is depicted with Michael on the deacons' doors of the icon screen.",
  'sources': ['https://www.oca.org/saints/lives/2026/03/26',
              'https://en.wikipedia.org/wiki/March_26_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 3,
  'day': 26},
 {'key': 's_athanasius',
  'name': 'St. Athanasius',
  'rank': 'saint',
  'note': '',
  'text': "Athanasius (c. 296–373) was patriarch of Alexandria and the leading defender of the Council of Nicaea's "
          'teaching that the Son is of one being with the Father, against Arianism. He was exiled five times for his '
          'stand. His writings include On the Incarnation and the Life of Anthony, and his Easter letter of 367 is '
          'the earliest list of exactly the 27 books of the New Testament. He is called the Apostolic and a pillar '
          'of Orthodoxy.',
  'sources': ['https://www.oca.org/saints/lives/2026/05/02',
              'https://en.wikipedia.org/wiki/May_2_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 5,
  'day': 2},
 {'key': 's_john_apostle',
  'name': 'St. John the Apostle',
  'rank': 'major',
  'note': '',
  'text': 'John, son of Zebedee and brother of James, was one of the Twelve and is traditionally identified with the '
          "'disciple whom Jesus loved', who stood by the cross and was entrusted with the care of Mary. The Gospel, "
          'three Letters and the Book of Revelation are attributed to him. Tradition holds that he lived at Ephesus '
          'and died there in old age; the East calls him the Theologian, and his symbol is the eagle.',
  'sources': ['https://www.oca.org/saints/lives/2026/05/08',
              'https://en.wikipedia.org/wiki/May_8_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 5,
  'day': 8},
 {'key': 's_simon_zealot',
  'name': 'St. Simon the Zealot',
  'rank': 'saint',
  'note': '',
  'text': "One of the Twelve, called 'the Zealot' or 'the Canaanite' to distinguish him from Simon Peter. Byzantine "
          'tradition identifies him with the bridegroom of the wedding at Cana and holds that he preached around the '
          'Black Sea and was martyred in Abkhazia, where a cave and church at New Athos bear his name.',
  'sources': ['https://www.oca.org/saints/lives/2026/05/10',
              'https://en.wikipedia.org/wiki/May_10_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 5,
  'day': 10},
 {'key': 's_cyril_and_methodius',
  'name': 'Sts Cyril and Methodius',
  'rank': 'major',
  'note': '',
  'text': 'Cyril (Constantine, 827–869) and his brother Methodius (815–885), Greeks from Thessalonica, were sent in '
          '863 as missionaries to Great Moravia. They translated the Scriptures and the liturgy into Old Church '
          'Slavonic, for which the Glagolitic alphabet was devised, and so laid the foundation of Slavic Christian '
          'culture. Honored as Apostles to the Slavs and Equals to the Apostles, they are also co-patrons of '
          'Europe.',
  'sources': ['https://www.oca.org/saints/lives/2026/05/11',
              'https://en.wikipedia.org/wiki/May_11_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 5,
  'day': 11},
 {'key': 's_pachomius',
  'name': 'St. Pachomius the Great',
  'rank': 'saint',
  'note': '',
  'text': 'Egyptian former soldier (c. 292-348) who founded the first communities of monks living under a common '
          'rule at Tabennisi in the Thebaid. His rule, with its shared work, prayer and meals, became the model for '
          'cenobitic monasticism in East and West, and his foundations grew to thousands of monks and nuns in his '
          'lifetime.',
  'sources': ['https://www.oca.org/saints/lives/2026/05/15',
              'https://en.wikipedia.org/wiki/May_15_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 5,
  'day': 15},
 {'key': 's_constantine_and_helen',
  'name': 'Sts Constantine and Helen',
  'rank': 'major',
  'note': '',
  'text': 'Constantine the Great (d. 337), the first Christian Roman emperor, ended the persecution, called the '
          'First Council of Nicaea and founded Constantinople; his mother Helen (d. c. 330) made a pilgrimage to the '
          'Holy Land, where tradition holds that she found the True Cross. The Eastern churches honor both as '
          'Equals-to-the-Apostles.',
  'sources': ['https://www.oca.org/saints/lives/2026/05/21',
              'https://en.wikipedia.org/wiki/May_21_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 5,
  'day': 21},
 {'key': 's_bartholomew',
  'name': 'St. Bartholomew the Apostle',
  'rank': 'saint',
  'note': '',
  'text': 'Bartholomew, one of the Twelve and often identified with Nathanael of Cana, is traditionally said to have '
          'preached in India, Armenia and other lands. Tradition holds that he was flayed and martyred. He is '
          'commemorated as an apostle and martyr.',
  'sources': ['https://www.oca.org/saints/lives/2026/06/11',
              'https://en.wikipedia.org/wiki/June_11_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 6,
  'day': 11},
 {'key': 's_jude_apostle',
  'name': 'St. Jude the Apostle, brother of the Lord',
  'rank': 'saint',
  'note': '',
  'text': 'Apostle called Jude (Thaddeus or Lebbaeus in some lists), traditionally the author of the short Epistle '
          "of Jude. Byzantine use honors him as a 'brother of the Lord' and holds that he preached in Mesopotamia "
          'and was martyred; in the West he is kept with Simon and is invoked in desperate causes.',
  'sources': ['https://www.oca.org/saints/lives/2026/06/19',
              'https://en.wikipedia.org/wiki/June_19_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 6,
  'day': 19},
 {'key': 's_twelve_apostles',
  'name': 'Synaxis of the Twelve Apostles',
  'rank': 'saint',
  'note': '',
  'text': 'A joint commemoration of the Twelve on the day after the feast of Peter and Paul, honoring the whole '
          'apostolic college whose preaching founded the churches. Byzantine tradition counts Peter, Andrew, James '
          'and John (sons of Zebedee), Philip, Bartholomew, Thomas, Matthew, James son of Alphaeus, Jude, Simon the '
          'Zealot and Matthias.',
  'sources': ['https://www.oca.org/saints/lives/2026/06/30',
              'https://en.wikipedia.org/wiki/June_30_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 6,
  'day': 30},
 {'key': 's_marina',
  'name': 'St. Marina (Margaret) the Great-martyr',
  'rank': 'saint',
  'note': '',
  'text': 'Virgin martyr of Antioch in Pisidia who, tradition holds, was beheaded under Diocletian after defeating a '
          'demon in her prison cell. Known as Margaret in the West, she is especially loved in Greece, Cyprus and '
          'Lebanon, and many churches and villages there bear her name.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/17',
              'https://en.wikipedia.org/wiki/July_17_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 7,
  'day': 17},
 {'key': 's_elijah_prophet',
  'name': 'St. Elijah the Prophet',
  'rank': 'major',
  'note': '',
  'text': 'Elijah the Tishbite was a prophet of the northern kingdom of Israel in the 9th century BC who opposed the '
          'worship of Baal under King Ahab. According to the Books of Kings he was carried up into heaven in a '
          'chariot of fire, and he appears with Moses at the Transfiguration. He is a model for monks and hermits '
          'and a much-loved patron in the Middle East.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/20',
              'https://en.wikipedia.org/wiki/July_20_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 7,
  'day': 20},
 {'key': 's_mary_magdalene',
  'name': 'St. Mary Magdalene',
  'rank': 'major',
  'note': '',
  'text': 'Mary of Magdala was a Galilean disciple of Jesus who, according to the Gospels, stood by the cross and '
          'was the first to see the risen Christ and announce his resurrection to the apostles. She is therefore '
          "called 'Apostle to the Apostles' and, in the East, Equal to the Apostles and Myrrh-bearer. Tradition "
          'holds that she later lived at Ephesus, while a Western tradition links her to Provence; an Eastern '
          'tradition holds that she gave a red egg to the emperor Tiberius.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/22',
              'https://en.wikipedia.org/wiki/July_22_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 7,
  'day': 22},
 {'key': 's_paraskevi',
  'name': 'St. Paraskevi of Rome',
  'rank': 'saint',
  'note': '',
  'text': 'Virgin martyr of the second century who, tradition holds, was born to Christian parents on a Friday '
          '(Paraskevi in Greek), preached the faith and was beheaded under Antoninus Pius. She is invoked for '
          'healing of the eyes, and countless chapels in Greece and the Balkans bear her name.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/26',
              'https://en.wikipedia.org/wiki/July_26_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 7,
  'day': 26},
 {'key': 's_panteleimon',
  'name': 'St. Panteleimon the Great-martyr and Healer',
  'rank': 'major',
  'note': '',
  'text': 'Physician of Nicomedia who, tradition holds, treated the sick without payment and was martyred under '
          "Diocletian in 305. He heads the Eastern list of 'unmercenary' healer-saints and is invoked in the "
          'blessing of oil for the sick; the Russian monastery on Mount Athos bears his name.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/27',
              'https://en.wikipedia.org/wiki/July_27_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 7,
  'day': 27},
 {'key': 's_james_son_of_zebedee',
  'name': 'St. James, son of Zebedee',
  'rank': 'saint',
  'note': '',
  'text': 'James, son of Zebedee and brother of John, was a Galilean fisherman and one of the Twelve, present with '
          'Peter and John at the Transfiguration and in Gethsemane. Beheaded by Herod Agrippa around 44, he was the '
          'first apostle to die as a martyr. A medieval tradition holds that his body lies at Santiago de Compostela '
          'in Spain, the goal of the great pilgrimage route, the Camino; he is called James the Great.',
  'sources': ['https://www.oca.org/saints/lives/2026/04/30',
              'https://en.wikipedia.org/wiki/April_30_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 4,
  'day': 30},
 {'key': 's_matthias',
  'name': 'St. Matthias',
  'rank': 'saint',
  'note': '',
  'text': 'Matthias was chosen by lot, as told in the Acts of the Apostles, to take the place of Judas Iscariot '
          'among the Twelve, having followed Jesus from his baptism to the Ascension. Little else is known of his '
          'life; traditions place his preaching and martyrdom variously in Judaea, Ethiopia or Colchis. Relics '
          'claimed as his are kept at Trier in Germany.',
  'sources': ['https://www.oca.org/saints/lives/2026/08/09',
              'https://en.wikipedia.org/wiki/August_9_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 8,
  'day': 9},
 {'key': 's_moses_the_black',
  'name': 'St. Moses the Black',
  'rank': 'saint',
  'note': '',
  'text': 'Moses (c. 330-405) was, by tradition, an Ethiopian slave turned robber in Egypt who repented and became a '
          "monk in Scetis. He was famed for humility and gentleness towards others' faults and was ordained priest. "
          'Tradition holds he refused to flee when raiders attacked the monastery and was killed with several '
          'companions.',
  'sources': ['https://www.oca.org/saints/lives/2026/08/28',
              'https://en.wikipedia.org/wiki/August_28_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 8,
  'day': 28},
 {'key': 's_simeon_stylites',
  'name': 'St. Simeon the Stylite',
  'rank': 'saint',
  'note': '',
  'text': 'Simeon (c. 390-459) was a Syrian ascetic who spent about 37 years living on top of a pillar near Aleppo, '
          'praying and counselling the crowds who came to him. He was the first and best-known of the stylites, and '
          'his example was followed by many later pillar-dwellers. The ruins of the great church built around his '
          "pillar, Qal'at Sim'an, survive in northern Syria.",
  'sources': ['https://www.oca.org/saints/lives/2026/09/01',
              'https://en.wikipedia.org/wiki/September_1_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 9,
  'day': 1},
 {'key': 's_michael_archangel',
  'name': 'St. Michael the Archangel',
  'rank': 'saint',
  'note': '',
  'text': "Michael, whose Hebrew name means 'Who is like God?', appears in the Books of Daniel and Revelation and in "
          'the Letter of Jude as the leader of the angels against the forces of evil. He is honored in Judaism, '
          'Christianity and Islam, and Christians invoke him as protector of the Church and of the dying. He is '
          'usually shown in armour with a sword or spear, standing over a dragon or Satan.',
  'sources': ['https://www.oca.org/saints/lives/2026/09/06',
              'https://en.wikipedia.org/wiki/September_6_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 9,
  'day': 6},
 {'key': 's_anne_and_joachim',
  'name': 'Sts Joachim and Anne',
  'rank': 'saint',
  'note': '',
  'text': 'Joachim and Anne are, by tradition, the parents of the Virgin Mary and grandparents of Jesus. Their names '
          "and story, including Mary's birth after long childlessness, come from the second-century Protoevangelium "
          'of James, not from the New Testament. Churches of East and West honor them as models of faithful married '
          'life, and Anne is especially popular as a patron of mothers and grandparents.',
  'sources': ['https://www.oca.org/saints/lives/2026/09/09',
              'https://en.wikipedia.org/wiki/September_9_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 9,
  'day': 9},
 {'key': 's_euphemia',
  'name': 'St. Euphemia the All-praised',
  'rank': 'saint',
  'note': '',
  'text': 'Young martyr of Chalcedon who, tradition holds, died in the arena around 303 under Diocletian. The Fourth '
          'Ecumenical Council met in her basilica at Chalcedon in 451, and Byzantine tradition holds that the '
          'Orthodox definition placed in her reliquary was found in her hand; her relics are kept at the Ecumenical '
          'Patriarchate.',
  'sources': ['https://www.oca.org/saints/lives/2026/09/16',
              'https://en.wikipedia.org/wiki/September_16_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 9,
  'day': 16},
 {'key': 's_thecla',
  'name': 'St. Thecla',
  'rank': 'saint',
  'note': '',
  'text': 'Disciple of the Apostle Paul from Iconium whose story is told in the second-century Acts of Paul and '
          'Thecla: tradition holds that she survived fire and wild beasts and lived as a hermit near Seleucia. The '
          'East calls her Protomartyr among women and Equal-to-the-Apostles, and her shrine at Maaloula in Syria '
          'remains a place of pilgrimage.',
  'sources': ['https://www.oca.org/saints/lives/2026/09/24',
              'https://en.wikipedia.org/wiki/September_24_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 9,
  'day': 24},
 {'key': 's_john_apostle',
  'name': 'St. John the Apostle',
  'rank': 'major',
  'note': '',
  'text': 'John, son of Zebedee and brother of James, was one of the Twelve and is traditionally identified with the '
          "'disciple whom Jesus loved', who stood by the cross and was entrusted with the care of Mary. The Gospel, "
          'three Letters and the Book of Revelation are attributed to him. Tradition holds that he lived at Ephesus '
          'and died there in old age; the East calls him the Theologian, and his symbol is the eagle.',
  'sources': ['https://www.oca.org/saints/lives/2026/09/26',
              'https://en.wikipedia.org/wiki/September_26_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 9,
  'day': 26},
 {'key': 's_romanos_melodist',
  'name': 'St. Romanos the Melodist',
  'rank': 'saint',
  'note': '',
  'text': 'Hymnographer from Emesa (Homs) in Syria who served as a deacon in Constantinople in the 6th century. '
          'Tradition holds that the Theotokos gave him the gift of song in a dream, after which he composed the '
          'Christmas kontakion and many other long verse sermons; he is the patron of church singers.',
  'sources': ['https://www.oca.org/saints/lives/2026/10/01',
              'https://en.wikipedia.org/wiki/October_1_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 10,
  'day': 1},
 {'key': 's_thomas_apostle',
  'name': 'St. Thomas the Apostle',
  'rank': 'saint',
  'note': '',
  'text': "Thomas, called Didymus ('the Twin'), was one of the Twelve Apostles. In John's Gospel he doubts the "
          "resurrection until he sees the risen Christ, then confesses 'My Lord and my God'. Tradition holds that he "
          'preached in Mesopotamia, Persia and India and was martyred near Mylapore (Chennai); the Saint Thomas '
          'Christians of India trace their Church to him, and Edessa long kept his relics.',
  'sources': ['https://www.oca.org/saints/lives/2026/10/06',
              'https://en.wikipedia.org/wiki/October_6_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 10,
  'day': 6},
 {'key': 's_sergius_and_bacchus',
  'name': 'Sts Sergius and Bacchus',
  'rank': 'saint',
  'note': '',
  'text': 'Sergius and Bacchus were Roman officers martyred in Syria in the early 4th century; tradition holds that '
          'Sergius was beheaded at Resafa, which became a major pilgrimage city named Sergiopolis. They were among '
          'the most popular saints of the Syriac-speaking Christians and of the Arab Christian tribes. Many churches '
          'in the Middle East bear their names.',
  'sources': ['https://www.oca.org/saints/lives/2026/10/07',
              'https://en.wikipedia.org/wiki/October_7_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 10,
  'day': 7},
 {'key': 's_james_son_of_alphaeus',
  'name': 'St. James, son of Alphaeus',
  'rank': 'saint',
  'note': '',
  'text': 'One of the Twelve, named in every list of the apostles. Byzantine tradition distinguishes him from James '
          'the brother of the Lord and holds that he preached in Gaza and Egypt and was crucified; he is sometimes '
          'called the brother of Matthew.',
  'sources': ['https://www.oca.org/saints/lives/2026/10/09',
              'https://en.wikipedia.org/wiki/October_9_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 10,
  'day': 9},
 {'key': 's_luke',
  'name': 'St. Luke',
  'rank': 'saint',
  'note': '',
  'text': "Luke, described by St. Paul as 'the beloved physician', was a companion of Paul on his journeys and is the "
          'traditional author of the Gospel of Luke and the Acts of the Apostles. His Gospel gives the fullest '
          'account of the infancy of Jesus and many of the best-known parables. Tradition holds that he painted the '
          'first icon of the Virgin Mary; his symbol is the ox, and he is patron of physicians and artists.',
  'sources': ['https://www.oca.org/saints/lives/2026/10/18',
              'https://en.wikipedia.org/wiki/October_18_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 10,
  'day': 18},
 {'key': 's_demetrius',
  'name': 'St. Demetrius of Thessalonica',
  'rank': 'major',
  'note': '',
  'text': 'Christian deacon or soldier of Thessalonica who, tradition holds, was speared to death in prison under '
          'Galerius around 306. As patron and defender of Thessalonica he became one of the great soldier-saints of '
          'the East, called the Myrrh-streamer because his tomb was said to give off fragrant oil.',
  'sources': ['https://www.oca.org/saints/lives/2026/10/26',
              'https://en.wikipedia.org/wiki/October_26_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 10,
  'day': 26},
 {'key': 's_cosmas_and_damian',
  'name': 'Sts Cosmas and Damian',
  'rank': 'saint',
  'note': '',
  'text': 'Cosmas and Damian were, by tradition, twin brothers and physicians from Arabia who practiced in Syria and '
          'Cilicia and treated the sick without payment, so the East calls them the Holy Unmercenaries. They were '
          'martyred probably under Diocletian, and their cult spread from Cyrrhus in Syria across the Christian '
          'world. They are patrons of physicians, surgeons and pharmacists and are named in the Roman Canon of the '
          'Mass.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/01',
              'https://en.wikipedia.org/wiki/November_1_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 11,
  'day': 1},
 {'key': 's_michael_archangel',
  'name': 'St. Michael the Archangel',
  'rank': 'major',
  'note': '',
  'text': "Michael, whose Hebrew name means 'Who is like God?', appears in the Books of Daniel and Revelation and in "
          'the Letter of Jude as the leader of the angels against the forces of evil. He is honored in Judaism, '
          'Christianity and Islam, and Christians invoke him as protector of the Church and of the dying. He is '
          'usually shown in armour with a sword or spear, standing over a dragon or Satan.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/08',
              'https://en.wikipedia.org/wiki/November_8_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 11,
  'day': 8},
 {'key': 's_menas',
  'name': 'St. Menas',
  'rank': 'saint',
  'note': '',
  'text': 'Menas was an Egyptian soldier in the Roman army who, according to tradition, left the army, confessed his '
          'faith and was beheaded about 309. His shrine at Abu Mena near Alexandria became one of the great '
          "pilgrimage centers of late antiquity, known for clay flasks of holy oil. He is called 'the Wonderworker'.",
  'sources': ['https://www.oca.org/saints/lives/2026/11/11',
              'https://en.wikipedia.org/wiki/November_11_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 11,
  'day': 11},
 {'key': 's_john_chrysostom',
  'name': 'St. John Chrysostom',
  'rank': 'major',
  'note': '',
  'text': 'John (c. 347–407), a priest of Antioch, became archbishop of Constantinople in 398 and was famed for '
          "preaching that earned him the name Chrysostom, 'golden-mouthed'. His criticism of the court and the "
          'wealthy led to two exiles, and he died on the road in Pontus. His homilies on Scripture are among the '
          'most read works of the Church Fathers; the Divine Liturgy most used in the Byzantine rite bears his name, '
          'and he is a Doctor of the Church.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/13',
              'https://en.wikipedia.org/wiki/November_13_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 11,
  'day': 13},
 {'key': 's_philip_apostle',
  'name': 'St. Philip the Apostle',
  'rank': 'saint',
  'note': '',
  'text': "Philip, from Bethsaida in Galilee, was one of the Twelve Apostles; in John's Gospel he brings Nathanael "
          "to Jesus and asks him, 'Lord, show us the Father'. Tradition holds that he preached in Asia Minor and "
          'died as a martyr at Hierapolis in Phrygia, where his tomb was identified by archaeologists in 2011. He is '
          'distinct from Philip the Deacon of the Acts of the Apostles.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/14',
              'https://en.wikipedia.org/wiki/November_14_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 11,
  'day': 14},
 {'key': 's_matthew',
  'name': 'St. Matthew',
  'rank': 'saint',
  'note': '',
  'text': 'Matthew, also called Levi, was a tax collector at Capernaum whom Jesus called to be one of the Twelve '
          'Apostles. The first Gospel is traditionally attributed to him and was long considered to have been '
          'written for Jewish Christians. Traditions about his later preaching and martyrdom point to Ethiopia, '
          'Persia or other lands; his symbol as Evangelist is a winged man.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/16',
              'https://en.wikipedia.org/wiki/November_16_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 11,
  'day': 16},
 {'key': 's_andrew',
  'name': 'St. Andrew',
  'rank': 'major',
  'note': '',
  'text': 'Andrew, a fisherman of Bethsaida and brother of Simon Peter, was first a disciple of John the Baptist and '
          "is called in the East the Protokletos, the 'First-called' of the apostles. Tradition holds that he "
          'preached around the Black Sea and in Greece and was crucified at Patras, on an X-shaped cross in later '
          'tradition. The Ecumenical Patriarchate of Constantinople regards him as its founder, and he is patron of '
          'Scotland, Russia, Ukraine and Romania.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/30',
              'https://en.wikipedia.org/wiki/November_30_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 11,
  'day': 30},
 {'key': 's_barbara',
  'name': 'St. Barbara',
  'rank': 'saint',
  'note': '',
  'text': 'Barbara was, according to tradition, a young woman of the 3rd century who was imprisoned in a tower by '
          'her pagan father and beheaded by him for her Christian faith. She is invoked against sudden death and is '
          'a patron of miners, gunners and firefighters. In Lebanon and Syria her feast is kept with boiled wheat '
          'and masks, somewhat like Halloween.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/04',
              'https://en.wikipedia.org/wiki/December_4_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 12,
  'day': 4},
 {'key': 's_john_of_damascus',
  'name': 'St. John of Damascus',
  'rank': 'saint',
  'note': '',
  'text': 'Arab Christian monk and priest (c. 675-749) of the Mar Saba monastery near Jerusalem, formerly an '
          'official of the Umayyad court. He wrote the classic defence of holy icons against Byzantine iconoclasm, a '
          'summary of the Orthodox faith and many hymns, including the Paschal canon still sung today.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/04',
              'https://en.wikipedia.org/wiki/December_4_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 12,
  'day': 4},
 {'key': 's_sabbas',
  'name': 'St. Sabbas the Sanctified',
  'rank': 'saint',
  'note': '',
  'text': 'Cappadocian monk (439-532) who founded the Great Lavra of Mar Saba in the Judaean desert, still inhabited '
          'today. A disciple of Euthymius, he led the hermits of Palestine and defended the Council of Chalcedon; '
          'the Jerusalem typikon of his lavra became the basis of Byzantine daily worship.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/05',
              'https://en.wikipedia.org/wiki/December_5_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 12,
  'day': 5},
 {'key': 's_nicholas',
  'name': 'St. Nicholas',
  'rank': 'major',
  'note': '',
  'text': 'Nicholas was a fourth-century bishop of Myra in Lycia (now Demre, Turkey), remembered as a defender of '
          'the faith and of the wrongly condemned. Tradition holds that he secretly gave dowries to three poor '
          'girls, which gave rise to his role as a bringer of gifts and to the figure of Santa Claus. His relics '
          'were taken to Bari in 1087; he is patron of children, sailors and Russia, and is called the Wonderworker.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/06',
              'https://en.wikipedia.org/wiki/December_6_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 12,
  'day': 6},
 {'key': 's_spyridon',
  'name': 'St. Spyridon of Trimythous',
  'rank': 'saint',
  'note': '',
  'text': 'Shepherd who became Bishop of Trimythous in Cyprus (c. 270-348) and, tradition holds, confounded a '
          'philosopher at the Council of Nicaea by squeezing a brick into fire, water and clay as an image of the '
          'Trinity. His incorrupt relics rest in Corfu, whose patron he is, and he is invoked as a wonderworker '
          'across the Greek world.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/12',
              'https://en.wikipedia.org/wiki/December_12_(Eastern_Orthodox_liturgics)'],
  'month': 12,
  'day': 12},
 {'key': 's_ignatius_of_antioch',
  'name': 'St. Ignatius of Antioch',
  'rank': 'saint',
  'note': '',
  'text': 'Ignatius (died c. 107–110) was an early bishop of Antioch who was taken under guard to Rome to be thrown '
          'to the beasts. On the journey he wrote seven letters to churches, which stress unity around the bishop '
          "and the reality of Christ's flesh in the Eucharist, and contain the earliest known use of the phrase "
          "'Catholic Church'. He is honored as an Apostolic Father by Churches of East and West and is called "
          "Theophoros, 'God-bearer'.",
  'sources': ['https://www.oca.org/saints/lives/2026/12/20',
              'https://en.wikipedia.org/wiki/December_20_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 12,
  'day': 20},
 {'key': 's_stephen',
  'name': 'St. Stephen',
  'rank': 'saint',
  'note': '',
  'text': 'Stephen was one of the seven deacons chosen by the apostles in Jerusalem to serve the community, as told '
          'in the Acts of the Apostles. Accused of blasphemy, he was stoned to death after a speech before the '
          'Sanhedrin, praying for his killers, while the young Saul (later St. Paul) looked on. He is honored as the '
          'Protomartyr, the first Christian martyr, and as an archdeacon.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/27',
              'https://en.wikipedia.org/wiki/December_27_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 12,
  'day': 27},
 {'key': 's_holy_innocents',
  'name': 'Holy Innocents',
  'rank': 'saint',
  'note': '',
  'text': 'The Holy Innocents are the children of Bethlehem whom, according to the Gospel of Matthew, King Herod '
          'ordered to be killed in his attempt to destroy the newborn Jesus. Christians have honored them since '
          'early times as the first martyrs for Christ, who died in his place. Their day falls in the season of '
          'Christmas, and in some countries it is a day of prayer for children.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/29',
              'https://en.wikipedia.org/wiki/December_29_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 12,
  'day': 29},
 {'key': 's_george',
  'name': 'St. George',
  'rank': 'major',
  'note': 'In Greek usage moved to Bright Monday when it falls before Pascha (not modelled).',
  'text': 'George was a soldier martyred at Lydda (Lod) in Palestine, probably under Diocletian around 303, and was '
          'venerated there from early times. He is one of the most popular saints of both East and West, called the '
          'Great-martyr and Trophy-bearer, and patron of soldiers and of many lands and cities, among them England, '
          'Georgia and Moscow. Tradition, spread in the Middle Ages, holds that he slew a dragon, the image by which '
          'he is usually shown.',
  'sources': ['https://www.oca.org/saints/lives/2026/04/23',
              'https://en.wikipedia.org/wiki/April_23_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 4,
  'day': 23},
 {'key': 's_mark',
  'name': 'St. Mark',
  'rank': 'saint',
  'note': '',
  'text': 'Mark the Evangelist is traditionally identified with John Mark of the Acts of the Apostles, a companion '
          'of Paul and Barnabas and later of Peter, whose preaching his Gospel is said to record. His Gospel is '
          'generally held to be the earliest of the four. Tradition holds that he founded the Church of Alexandria '
          'and was martyred there; his symbol is the winged lion, and Venice, which claims his relics, took him as '
          'patron.',
  'sources': ['https://www.oca.org/saints/lives/2026/04/25',
              'https://en.wikipedia.org/wiki/April_25_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 4,
  'day': 25},
 {'key': 's_barnabas',
  'name': 'St. Barnabas',
  'rank': 'saint',
  'note': '',
  'text': "Barnabas, a Levite from Cyprus named Joseph, was given his name, meaning 'son of encouragement', by the "
          'apostles. As told in the Acts of the Apostles, he introduced the newly converted Paul to the Church of '
          'Jerusalem and traveled with him on the first missionary journey. Though not one of the Twelve, he is '
          'called an apostle; tradition holds that he was martyred at Salamis, and he is the founder and patron of '
          'the Church of Cyprus.',
  'sources': ['https://www.oca.org/saints/lives/2026/06/11',
              'https://en.wikipedia.org/wiki/June_11_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 6,
  'day': 11},
 {'key': 's_athanasius_athonite',
  'name': 'St. Athanasius the Athonite',
  'rank': 'saint',
  'note': '',
  'text': 'Byzantine monk (c. 920-1003) who in 963 founded the Great Lavra, the first great monastery of Mount '
          'Athos, with the support of the emperor Nikephoros Phokas. His typikon organized communal life on the Holy '
          'Mountain, and he is honored as the father of Athonite monasticism; tradition holds that he died when a '
          'church dome collapsed during construction.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/05',
              'https://en.wikipedia.org/wiki/July_5_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 7,
  'day': 5},
 {'key': 's_james_brother_of_the_lord',
  'name': 'St. James, brother of the Lord',
  'rank': 'saint',
  'note': '',
  'text': "Leader of the church of Jerusalem after the Ascension, called 'brother of the Lord' and 'the Just', who "
          'spoke decisively at the Apostolic Council (Acts 15). He is traditionally the author of the Epistle of '
          'James and was killed in Jerusalem around 62; the ancient Liturgy of St. James, still served on his feast, '
          'bears his name.',
  'sources': ['https://www.oca.org/saints/lives/2026/10/23',
              'https://en.wikipedia.org/wiki/October_23_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 10,
  'day': 23},
 {'key': 's_catherine_of_alexandria',
  'name': 'St. Catherine of Alexandria',
  'rank': 'major',
  'note': 'Slavic usage; Greek-usage churches keep 25 November.',
  'text': 'Catherine was, by tradition, a learned young woman of Alexandria who confounded pagan philosophers in '
          'debate and was martyred in the early fourth century after being condemned to be broken on a spiked wheel. '
          'Her relics are venerated at the Monastery of St. Catherine at Mount Sinai. She is called Great-martyr in '
          'the East and was one of the most popular saints of medieval Europe, patron of philosophers, students and '
          'wheelwrights.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/24',
              'https://en.wikipedia.org/wiki/November_24_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html',
              'https://ugcc.ua/data/tserkovnyy-kalendar-ugkts-na-2024-rik-3911/',
              'https://bg-patriarshia.bg/calendar/2026-11',
              'https://kalendarcrkveni.com/kalendar/2026/12/'],
  'month': 11,
  'day': 24},
 {'key': 's_mercurius',
  'name': 'St. Mercurius',
  'rank': 'saint',
  'note': '',
  'text': 'Mercurius was a Roman officer martyred at Caesarea in Cappadocia in the mid-third century. Tradition '
          "holds that an angel gave him a second sword to defeat the empire's enemies, so Copts call him Abu Sefein, "
          "'father of the two swords', and Ethiopians call him Merkorios. He is venerated in both East and West as a "
          'soldier-martyr.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/24',
              'https://en.wikipedia.org/wiki/November_24_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html',
              'https://ugcc.ua/data/tserkovnyy-kalendar-ugkts-na-2024-rik-3911/',
              'https://bg-patriarshia.bg/calendar/2026-11',
              'https://kalendarcrkveni.com/kalendar/2026/12/'],
  'month': 11,
  'day': 24},
 {'key': 's_theodore_tyro',
  'name': 'St. Theodore the Recruit (Tyron)',
  'rank': 'saint',
  'note': 'First Saturday of Great Lent (miracle of the kollyva).',
  'text': 'Soldier of Amasea in Pontus martyred by fire around 306. Byzantine tradition holds that in 362 he '
          'appeared to the Archbishop of Constantinople and warned the faithful not to buy market food that Julian '
          'the Apostate had sprinkled with sacrificial blood, telling them to eat boiled wheat instead; the first '
          'Saturday of Great Lent recalls this with blessed kollyva.',
  'sources': ['https://www.oca.org/saints/lives/2025/03/08', 'https://www.oca.org/saints/lives/2026/02/28'],
  'offset': -43},
 {'key': 's_gregory_palamas',
  'name': 'St. Gregory Palamas',
  'rank': 'major',
  'note': 'Second Sunday of Great Lent.',
  'text': 'Athonite monk and Archbishop of Thessalonica (1296-1359) who defended the hesychasts and their prayer of '
          "the heart, teaching that God's uncreated energies can truly be known while his essence remains beyond "
          'reach. Councils of 1341-1351 upheld his teaching, and the Byzantine rite keeps the second Sunday of Great '
          "Lent in his honor as a 'second Sunday of Orthodoxy'.",
  'sources': ['https://www.oca.org/saints/lives/2025/03/16', 'https://www.oca.org/saints/lives/2026/03/08'],
  'offset': -35},
 {'key': 's_john_climacus',
  'name': 'St. John Climacus (of the Ladder)',
  'rank': 'major',
  'note': 'Fourth Sunday of Great Lent.',
  'text': 'Abbot of the monastery of Mount Sinai in the 7th century, author of The Ladder of Divine Ascent, which '
          'describes the spiritual life as thirty rungs from renunciation to love. The book is read in Orthodox '
          'monasteries during Great Lent, and its author is honored on the fourth Sunday of the fast.',
  'sources': ['https://www.oca.org/saints/lives/2025/03/30', 'https://www.oca.org/saints/lives/2026/03/22'],
  'offset': -21},
 {'key': 's_mary_of_egypt',
  'name': 'St. Mary of Egypt',
  'rank': 'major',
  'note': 'Fifth Sunday of Great Lent.',
  'text': 'Mary of Egypt (c. 344-421) was, according to her Life, a woman of Alexandria who lived dissolutely until '
          'a conversion in Jerusalem. She then spent decades as a penitent hermit in the desert beyond the Jordan. '
          'She is honored as a model of repentance.',
  'sources': ['https://www.oca.org/saints/lives/2025/04/06', 'https://www.oca.org/saints/lives/2026/03/29'],
  'offset': -14},
 {'key': 's_myrrhbearers',
  'name': 'Sunday of the Holy Myrrhbearers',
  'rank': 'saint',
  'note': 'Third Sunday of Pascha.',
  'text': 'Commemoration of the women who came to the tomb with spices on Easter morning and were the first to hear '
          'of the Resurrection, together with Joseph of Arimathea and Nicodemus, who buried Christ. Kept on the '
          'third Sunday of Pascha, it is often treated as a day honoring the work of Christian women.',
  'sources': ['https://www.oca.org/saints/lives/2025/05/04', 'https://www.oca.org/saints/lives/2026/04/26'],
  'offset': 14},
 {'key': 's_fathers_first_council',
  'name': 'Holy Fathers of the First Ecumenical Council',
  'rank': 'saint',
  'note': 'Sunday after the Ascension.',
  'text': 'Commemoration of the 318 bishops who met at Nicaea in 325, condemned the teaching of Arius and formulated '
          "the first part of the Creed confessing the Son 'of one essence with the Father'. The Byzantine rite "
          'honors them on the Sunday after the Ascension.',
  'sources': ['https://www.oca.org/saints/lives/2025/06/01', 'https://www.oca.org/saints/lives/2026/05/24'],
  'offset': 42},
 {'key': 's_fathers_fourth_council',
  'name': 'Holy Fathers of the Fourth Ecumenical Council',
  'rank': 'saint',
  'note': 'Sunday between 13 and 19 July; in Slavic usage the Fathers of the first six councils.',
  'text': 'Commemoration of the 630 bishops of the Council of Chalcedon (451), which taught that Christ is one '
          'person in two natures, divine and human, without confusion or separation. In Slavic usage the same Sunday '
          'is kept for the Fathers of the first six councils.',
  'sources': ['https://www.oca.org/saints/lives/2025/07/13',
              'https://www.oca.org/saints/lives/2026/07/19',
              'https://en.wikipedia.org/wiki/Council_of_Chalcedon'],
  'month': 7,
  'day': 12,
  'weekday': 6,
  'n': 1},
 {'key': 's_fathers_seventh_council',
  'name': 'Holy Fathers of the Seventh Ecumenical Council',
  'rank': 'saint',
  'note': 'Sunday between 11 and 17 October.',
  'text': 'Commemoration of the bishops of the Second Council of Nicaea (787), which ended the first period of '
          'iconoclasm and affirmed that holy icons may be venerated because the Word truly became flesh. The '
          'Byzantine rite honors them on a Sunday in mid-October.',
  'sources': ['https://www.oca.org/saints/lives/2025/10/12',
              'https://www.oca.org/saints/lives/2026/10/11',
              'https://en.wikipedia.org/wiki/October_11_(Eastern_Orthodox_liturgics)'],
  'month': 10,
  'day': 10,
  'weekday': 6,
  'n': 1},
 {'key': 's_sergius_of_radonezh',
  'name': 'St. Sergius of Radonezh',
  'rank': 'major',
  'note': '',
  'text': 'Russian monk (c. 1314-1392) who founded the Holy Trinity Lavra north of Moscow and renewed communal '
          'monastic life in Russia; his disciples founded dozens of monasteries. Tradition holds that he blessed '
          "Prince Dmitry Donskoy before the battle of Kulikovo in 1380, and he is honored as the 'Abbot of all "
          "Russia' and a patron of the nation.",
  'sources': ['https://www.oca.org/saints/lives/2026/09/25',
              'https://en.wikipedia.org/wiki/September_25_(Eastern_Orthodox_liturgics)'],
  'month': 9,
  'day': 25},
 {'key': 's_seraphim_of_sarov',
  'name': 'St. Seraphim of Sarov',
  'rank': 'major',
  'note': '',
  'text': 'Russian monk (1754-1833) of the Sarov monastery who after years of solitude and prayer became a '
          "much-sought elder, greeting every visitor with 'Christ is risen, my joy!'. He taught that the aim of the "
          'Christian life is the acquisition of the Holy Spirit; he was glorified in 1903 and is one of the most '
          'loved saints of modern Orthodoxy.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/02',
              'https://en.wikipedia.org/wiki/January_2_(Eastern_Orthodox_liturgics)',
              'https://alba24.ro/calendar-ortodox-2026-toate-sarbatorile-din-an-randuieli-bisericesti-zile-de-post-si-cu-dezlegare-la-peste-untdelemn-si-vin-1113672.html'],
  'month': 1,
  'day': 2},
 {'key': 's_seraphim_of_sarov',
  'name': 'St. Seraphim of Sarov',
  'rank': 'saint',
  'note': 'Uncovering of the relics (1903).',
  'text': 'Russian monk (1754-1833) of the Sarov monastery who after years of solitude and prayer became a '
          "much-sought elder, greeting every visitor with 'Christ is risen, my joy!'. He taught that the aim of the "
          'Christian life is the acquisition of the Holy Spirit; he was glorified in 1903 and is one of the most '
          'loved saints of modern Orthodoxy.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/19',
              'https://en.wikipedia.org/wiki/July_19_(Eastern_Orthodox_liturgics)'],
  'month': 7,
  'day': 19},
 {'key': 's_vladimir_great',
  'name': 'St. Vladimir the Great',
  'rank': 'saint',
  'note': '',
  'text': 'Grand Prince of Kyiv (c. 958-1015) who was baptized around 988 and brought the Christian faith of '
          'Byzantium to his people, with the mass baptism of Kyivans in the Dnieper. Honored as '
          "Equal-to-the-Apostles and baptizer of Rus', he is claimed as a founder by the churches of Ukraine, Russia "
          'and Belarus, and his feast is a state holiday in Ukraine.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/15',
              'https://en.wikipedia.org/wiki/July_15_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html'],
  'month': 7,
  'day': 15},
 {'key': 's_olga_of_kyiv',
  'name': 'St. Olga of Kyiv',
  'rank': 'saint',
  'note': '',
  'text': 'Princess and regent of Kyiv (c. 890-969), widow of Prince Igor, who was baptized in Constantinople around '
          "957 with the name Helen. The first ruler of Rus' to become Christian, she prepared the way for the "
          'baptism of her grandson Vladimir and is honored as Equal-to-the-Apostles.',
  'sources': ['https://www.oca.org/saints/lives/2026/07/11',
              'https://en.wikipedia.org/wiki/July_11_(Eastern_Orthodox_liturgics)',
              'https://ugcc.ua/data/tserkovnyy-kalendar-ugkts-na-2024-rik-3911/',
              'https://www.rbc.ua/rus/news/shcho-vidznachayut-ukrayintsi-lipni-ptsu-1751353543.html'],
  'month': 7,
  'day': 11},
 {'key': 's_xenia_of_petersburg',
  'name': 'St. Xenia of St. Petersburg',
  'rank': 'saint',
  'note': '',
  'text': 'Widow (c. 1719-c. 1803) who after the sudden death of her husband gave away her property and lived as a '
          'fool-for-Christ on the streets of St. Petersburg, wearing his clothes and answering to his name. Tradition '
          'credits her with prayers and foresight that helped the poor, and her chapel at the Smolensk cemetery is a '
          'place of pilgrimage.',
  'sources': ['https://www.oca.org/saints/lives/2026/01/24',
              'https://en.wikipedia.org/wiki/January_24_(Eastern_Orthodox_liturgics)'],
  'month': 1,
  'day': 24},
 {'key': 's_tikhon_of_moscow',
  'name': 'St. Tikhon of Moscow',
  'rank': 'major',
  'note': 'Repose (7 April 1925). In the Julian calendar this is 25 March, the day of the Annunciation; the OCA '
          'honors him as Enlightener of North America.',
  'text': 'Vasily Bellavin (1865-1925), archbishop of the North American diocese from 1898 to 1907 and in 1917 the '
          'first Patriarch of Moscow elected after the restoration of the patriarchate. He led the Russian Church '
          'through the early Soviet persecution, was imprisoned and died under pressure; he was glorified in 1989 '
          'and is also honored as Enlightener of North America.',
  'sources': ['https://www.oca.org/saints/lives/2026/04/07'],
  'month': 3,
  'day': 25},
 {'key': 's_john_of_kronstadt',
  'name': 'St. John of Kronstadt',
  'rank': 'saint',
  'note': '',
  'text': 'Russian priest (1829-1908) who served for over fifty years in the naval town of Kronstadt, celebrating '
          "the liturgy daily, founding a 'House of Industry' for the poor and drawing crowds from all Russia. His "
          'diary My Life in Christ is a classic of Orthodox devotion.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/20',
              'https://en.wikipedia.org/wiki/December_20_(Eastern_Orthodox_liturgics)'],
  'month': 12,
  'day': 20},
 {'key': 's_nicholas',
  'name': 'St. Nicholas',
  'rank': 'saint',
  'note': 'Translation of the relics to Bari (1087).',
  'text': 'Nicholas was a fourth-century bishop of Myra in Lycia (now Demre, Turkey), remembered as a defender of '
          'the faith and of the wrongly condemned. Tradition holds that he secretly gave dowries to three poor '
          'girls, which gave rise to his role as a bringer of gifts and to the figure of Santa Claus. His relics '
          'were taken to Bari in 1087; he is patron of children, sailors and Russia, and is called the Wonderworker.',
  'sources': ['https://www.oca.org/saints/lives/2026/05/09',
              'https://en.wikipedia.org/wiki/May_9_(Eastern_Orthodox_liturgics)',
              'https://mci.archpitt.org/liturgy/Calendar_of_Saints.html',
              'https://ugcc.ua/data/tserkovnyy-kalendar-ugkts-na-2024-rik-3911/'],
  'month': 5,
  'day': 9},
 {'key': 's_nektarios_of_aegina',
  'name': 'St. Nektarios of Aegina',
  'rank': 'saint',
  'note': '',
  'text': 'Greek bishop (1846-1920), Metropolitan of Pentapolis under the Patriarchate of Alexandria, who after '
          'being removed from Egypt by intrigues lived in poverty in Greece as a preacher and teacher and founded a '
          'convent on Aegina. He was glorified in 1961, is invoked for healing, and his shrine on Aegina is one of '
          'the busiest in Greece.',
  'sources': ['https://www.oca.org/saints/lives/2026/11/09',
              'https://en.wikipedia.org/wiki/November_9_(Eastern_Orthodox_liturgics)',
              'https://en.wikipedia.org/wiki/Nectarios_of_Aegina'],
  'month': 11,
  'day': 9},
 {'key': 's_herman_of_alaska',
  'name': 'St. Herman of Alaska',
  'rank': 'major',
  'note': '',
  'text': 'Russian monk (c. 1756-1837) of the Valaam monastery who came to Alaska with the mission of 1794 and lived '
          'for decades on Spruce Island, teaching and protecting the native Alutiiq people. Glorified in 1970, he '
          'was the first saint of the Orthodox Church in America and is called Wonderworker of All America.',
  'sources': ['https://www.oca.org/saints/lives/2026/12/13',
              'https://en.wikipedia.org/wiki/December_13_(Eastern_Orthodox_liturgics)'],
  'month': 12,
  'day': 13},
 {'key': 's_herman_of_alaska',
  'name': 'St. Herman of Alaska',
  'rank': 'saint',
  'note': 'Glorification (1970).',
  'text': 'Russian monk (c. 1756-1837) of the Valaam monastery who came to Alaska with the mission of 1794 and lived '
          'for decades on Spruce Island, teaching and protecting the native Alutiiq people. Glorified in 1970, he '
          'was the first saint of the Orthodox Church in America and is called Wonderworker of All America.',
  'sources': ['https://www.oca.org/saints/lives/2026/08/09',
              'https://en.wikipedia.org/wiki/August_9_(Eastern_Orthodox_liturgics)'],
  'month': 8,
  'day': 9},
 {'key': 's_innocent_of_alaska',
  'name': 'St. Innocent of Alaska',
  'rank': 'saint',
  'note': '',
  'text': 'Priest John Veniaminov (1797-1879) who served as a missionary in the Aleutians and Alaska, learned the '
          'Unangan language and translated the Gospel and liturgy into it. He became bishop of Kamchatka, the Kurils '
          'and the Aleutians and finally Metropolitan of Moscow; he is honored as Enlightener of the Aleuts and '
          'Apostle to America.',
  'sources': ['https://www.oca.org/saints/lives/2026/03/31',
              'https://en.wikipedia.org/wiki/March_31_(Eastern_Orthodox_liturgics)'],
  'month': 3,
  'day': 31},
 {'key': 's_innocent_of_alaska',
  'name': 'St. Innocent of Alaska',
  'rank': 'saint',
  'note': 'Glorification (1977).',
  'text': 'Priest John Veniaminov (1797-1879) who served as a missionary in the Aleutians and Alaska, learned the '
          'Unangan language and translated the Gospel and liturgy into it. He became bishop of Kamchatka, the Kurils '
          'and the Aleutians and finally Metropolitan of Moscow; he is honored as Enlightener of the Aleuts and '
          'Apostle to America.',
  'sources': ['https://www.oca.org/saints/lives/2026/10/06',
              'https://en.wikipedia.org/wiki/October_6_(Eastern_Orthodox_liturgics)'],
  'month': 10,
  'day': 6},
 {'key': 's_alexis_toth',
  'name': 'St. Alexis Toth',
  'rank': 'saint',
  'note': '',
  'text': 'Rusyn Greek Catholic priest (1854-1909) who, after a dispute with the Latin Catholic bishop of St. Paul in '
          '1889, led his Minneapolis parish into the Russian Orthodox mission and helped bring many Carpatho-Rusyn '
          'immigrants into Orthodoxy. Glorified in 1994, he is called Defender of Orthodoxy in America.',
  'sources': ['https://www.oca.org/saints/lives/2026/05/07',
              'https://en.wikipedia.org/wiki/May_7_(Eastern_Orthodox_liturgics)'],
  'month': 5,
  'day': 7},
 {'key': 's_raphael_of_brooklyn',
  'name': 'St. Raphael of Brooklyn',
  'rank': 'saint',
  'note': '',
  'text': 'Syrian-born priest Raphael Hawaweeny (1860-1915) who came to New York to serve Arab Orthodox immigrants '
          'and in 1904 became the first Orthodox bishop consecrated in North America. He founded St. Nicholas '
          'Cathedral in Brooklyn and dozens of parishes; he was glorified in 2000.',
  'sources': ['https://www.oca.org/saints/lives/2026/02/27',
              'https://en.wikipedia.org/wiki/February_27_(Eastern_Orthodox_liturgics)'],
  'month': 2,
  'day': 27},
 {'key': 's_saints_of_north_america',
  'name': 'Synaxis of the Saints of North America',
  'rank': 'saint',
  'note': 'Second Sunday after Pentecost.',
  'text': 'Commemoration of all saints who shone in North America, among them Herman and Innocent of Alaska, Tikhon '
          'of Moscow, Alexis Toth, Raphael of Brooklyn and the martyrs Peter the Aleut and Juvenal. The Orthodox '
          'Church in America keeps it on the second Sunday after Pentecost.',
  'sources': ['https://www.oca.org/saints/lives/2025/06/22', 'https://www.oca.org/saints/lives/2026/06/14'],
  'offset': 63},
 {'key': 's_jacob_netsvetov',
  'name': 'St. Jacob Netsvetov, Enlightener of the Peoples of Alaska',
  'rank': 'saint',
  'note': 'Repose (1864).',
  'month': 7,
  'day': 26,
  'text': 'Priest Jacob Netsvetov (1802-1864), born on St. George Island to a Russian father and an Unangan (Aleut) '
          'mother, served for decades on Atka and then along the Yukon and Kuskokwim rivers, where he founded the '
          'mission at Russian Mission (Ikogmiut). He translated scripture into Unangan and was glorified by the '
          'Orthodox Church in America in 1994.',
  'sources': ['https://www.oca.org/saints/lives/2016/07/26/102091-repose-of-st-jacob-netsvetov-the-enlightener-of-the-peoples-of-a']},
 {'key': 's_saints_of_alaska',
  'name': 'Synaxis of All Saints of Alaska',
  'rank': 'saint',
  'note': '',
  'month': 9,
  'day': 24,
  'text': 'Kept on the anniversary of the arrival of the Russian missionaries in Alaska in 1794. It honors together '
          'St. Herman, St. Innocent, St. Jacob Netsvetov, the protomartyr Juvenaly, the martyr Peter the Aleut and St '
          'Olga of Kwethluk.',
  'sources': ['https://www.oca.org/saints/lives/2026/09/24/102712-synaxis-of-all-saints-of-alaska']},
 {'key': 's_olga_of_kwethluk',
  'name': 'St. Olga of Kwethluk (Matushka Olga Michael)',
  'rank': 'saint',
  'note': 'Kept on 27 October; in the Julian calendar of the Diocese of Alaska that is 9 November.',
  'month': 10,
  'day': 27,
  'text': "Olga Michael (1916-1979), a Yup'ik midwife and wife of the priest of Kwethluk, known for her care for "
          'mothers, the sick and the grieving. She was glorified in 2025 as the first woman saint of North America '
          "and the first Yup'ik saint.",
  'sources': ['https://www.oca.org/News/headline-news/announcement-regarding-matushka-olgas-canonization-services-and-feast-day']}]

# St Juvenaly and St Peter the Aleut, from Sky Dodetili's Orthodox tables (merged into Sky Moons, 9 December 2026).
SAINTS += [{'key': 's_juvenaly_alaska',
  'name': 'St. Juvenaly of Alaska',
  'rank': 'saint',
  'note': '',
  'month': 9,
  'day': 24,
  'text': 'Hieromonk of the 1794 Valaam mission (1761-1796) who baptized many people on Kodiak and the Alaska '
          'Peninsula and was killed on a missionary journey in 1796. Glorified in 1980 as a martyr.',
  'sources': ["Sky Dodetili's Orthodox tables (Orthodox Church in America)"]},
 {'key': 's_peter_aleut',
  'name': 'St. Peter the Aleut',
  'rank': 'saint',
  'note': '',
  'month': 9,
  'day': 24,
  'text': 'A young Alutiiq (Sugpiaq) man from Kodiak, captured with other hunters near San Francisco in 1815; '
          'tradition holds that he was tortured and killed for refusing to give up his Orthodox faith. Glorified in '
          '1980 as a martyr.',
  'sources': ["Sky Dodetili's Orthodox tables (Orthodox Church in America)"]}]

# Church Slavonic names of the feasts and fasts, from Sky Dodetili's Orthodox tables (Sky Paschalion).
SLAVONIC = {'all_saints_sunday': 'Недѣлѧ всѣхъ святыхъ',
 'annunciation': 'Благовѣщеніе Пресвятыѧ Богородицы',
 'apostles_fast': 'Петровъ постъ',
 'ascension': 'Вознесеніе Господне',
 'beheading_john_baptist': 'Оусѣкновеніе главы Іоанна Предтечи',
 'cheesefare_sunday': 'Недѣлѧ сыропустнаѧ',
 'church_new_year': 'Начало индикта',
 'circumcision': 'Обрѣзаніе Господне',
 'dormition': 'Оуспеніе Пресвятыѧ Богородицы',
 'dormition_fast': 'Оуспенскій постъ',
 'entry_theotokos': 'Введеніе во храмъ Пресвятыѧ Богородицы',
 'exaltation_cross': 'Воздвиженіе Креста Господнѧ',
 'good_friday': 'Великій пѧтокъ',
 'great_lent': 'Великій постъ',
 'holy_saturday': 'Великаѧ суббота',
 'holy_thursday': 'Великій четвертокъ',
 'lazarus_saturday': 'Лазарева суббота',
 'meatfare_sunday': 'Недѣлѧ мѧсопустнаѧ',
 'meeting_of_the_lord': 'Срѣтеніе Господне',
 'mid_pentecost': 'Преполовеніе',
 'nativity': 'Рождество Христово',
 'nativity_fast': 'Рождественскій постъ',
 'nativity_john_baptist': 'Рождество Іоанна Предтечи',
 'nativity_theotokos': 'Рождество Пресвятыѧ Богородицы',
 'palm_sunday': 'Входъ Господень во Іерусалимъ',
 'pascha': 'Пасха',
 'pentecost': 'Пѧтьдесѧтница',
 'peter_paul': 'Святыхъ апостоловъ Петра и Павла',
 'prodigal_son': 'Недѣлѧ о блуднѣмъ сынѣ',
 'protection_theotokos': 'Покровъ Пресвятыѧ Богородицы',
 'publican_pharisee': 'Недѣлѧ о мытари и фарисеи',
 'theophany': 'Богоявленіе',
 'theophany_eve': 'Навечеріе Богоявленіѧ',
 'thomas_sunday': 'Антипасха',
 'transfiguration': 'Преображеніе Господне',
 'zacchaeus_sunday': 'Недѣлѧ о Закхеѣ'}
