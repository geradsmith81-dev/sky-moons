# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""The Roman Catholic (Latin Church) calendar data for Sky Dołt'ol.

FEASTS: the feasts, fasts and seasons that Sky Paschalion gives for the Latin Church (feasts.py, tradition
'latin_catholic'), with their English names (names.py) and summaries (explain.py, written for Sky Paschalion).
The dates are worked out in catholic.py. SAINTS: every saint's day that Sky Paschalion's saints_data.py gives for
the Latin Church, with its fixed date and summary. EXTRA: entries added for Sky Dołt'ol (sources given).
Generated from Sky Paschalion's tables on 9 December 2026; edit by regenerating, not by hand (EXTRA excepted).
"""

FEASTS = {'advent_1': {'kind': 'feast',
              'name': 'First Sunday of Advent',
              'rank': 'season',
              'text': 'The beginning of the Latin liturgical year and of Advent: four Sundays of preparation for '
                      "Christmas and for Christ's second coming. Violet vestments are worn and a wreath of candles "
                      'is often lit week by week.'},
 'all_saints': {'kind': 'feast',
                'name': 'All Saints',
                'rank': 'solemnity',
                'text': 'All the saints, known and unknown. The feast was fixed on 1 November in Rome in the 8th to '
                        '9th centuries.'},
 'all_souls': {'kind': 'commemoration',
               'name': 'All Souls',
               'rank': 'commemoration',
               'text': 'Prayer for all the faithful departed. The day spread through the Western Church from the '
                       'abbey of Cluny around the year 1000; families visit and decorate graves.'},
 'annunciation': {'kind': 'feast',
                  'name': 'Annunciation',
                  'rank': 'solemnity',
                  'text': "The archangel Gabriel's announcement to the Virgin Mary that she would conceive the Son "
                          'of God, and her consent (Luke 1:26-38). It falls nine months before the Nativity, and '
                          'even in Lent it is kept as a feast.'},
 'ascension': {'kind': 'feast',
               'name': 'Ascension',
               'rank': 'solemnity',
               'text': "Christ's ascension into heaven forty days after the Resurrection, in the sight of the "
                       'apostles on the Mount of Olives (Acts 1). It falls on a Thursday; some Latin dioceses move '
                       'it to the following Sunday.'},
 'ash_wednesday': {'kind': 'fast',
                   'name': 'Ash Wednesday',
                   'rank': 'fast_day',
                   'text': 'The first day of Lent in the Latin Church. Ashes are marked on the forehead with the '
                           "words 'Remember that you are dust', and it is a day of fasting and abstinence from "
                           'meat.'},
 'assumption': {'kind': 'feast',
                'name': 'Assumption of the Virgin',
                'rank': 'solemnity',
                'text': "The end of the Virgin Mary's earthly life and her being taken body and soul into heaven. "
                        'For Catholics, it has been dogma since 1950 (Pius XII); the Coptic and Syriac churches keep '
                        'it after the Fast of the Virgin.'},
 'baptism_of_the_lord': {'kind': 'feast',
                         'name': 'Baptism of the Lord',
                         'rank': 'feast',
                         'text': "Christ's baptism by John in the Jordan, when the Spirit descended as a dove and "
                                 "the Father's voice was heard (Matthew 3). In the Latin Church it closes the "
                                 'Christmas season on the Sunday after Epiphany.'},
 'christ_the_king': {'kind': 'feast',
                     'name': 'Christ the King',
                     'rank': 'solemnity',
                     'text': 'The last Sunday of the Latin liturgical year, proclaiming Christ as ruler of all '
                             'creation. Pius XI instituted it in 1925, amid rising secularism and nationalism.'},
 'corpus_christi': {'kind': 'feast',
                    'name': 'Corpus Christi',
                    'rank': 'solemnity',
                    'text': 'The feast of the Body and Blood of Christ, honoring his presence in the Eucharist, '
                            'instituted in 1264 after the visions of St. Juliana of Liège. Processions carry the '
                            'consecrated Host through the streets; in many countries it is moved to the following '
                            'Sunday.'},
 'divine_mercy': {'kind': 'feast',
                  'name': 'Divine Mercy Sunday',
                  'rank': 'feast',
                  'text': 'The Second Sunday of Easter in the Catholic Church, named in 2000 by Pope John Paul II '
                          "after the devotion to God's mercy promoted by the Polish nun St. Faustina Kowalska (d. "
                          '1938).'},
 'epiphany': {'kind': 'feast',
              'name': 'Epiphany',
              'rank': 'solemnity',
              'text': 'The manifestation of Christ to the nations, centered in the West on the visit of the Magi '
                      '(Matthew 2), traditionally also recalling his baptism and the wedding at Cana. Kept on 6 '
                      'January or the Sunday between 2 and 8 January.'},
 'exaltation_cross': {'kind': 'feast',
                      'name': 'Exaltation of the Holy Cross',
                      'rank': 'feast',
                      'text': 'The finding of the True Cross in Jerusalem by the Empress Helena (c. 326), the '
                              'dedication of the Church of the Holy Sepulchre (335), and its recovery from the '
                              'Persians by the emperor Heraclius (630). The Cross is raised and venerated, and '
                              'Byzantine churches keep it as a fast day.'},
 'good_friday': {'kind': 'fast',
                 'name': 'Good Friday',
                 'rank': 'triduum',
                 'text': 'The Crucifixion, death and burial of Christ, kept as the strictest fast day of the year. '
                         'Byzantine churches carry the Epitaphios (an embroidered image of Christ in the tomb) in '
                         'procession; the Latin Church holds the Celebration of the Passion with veneration of the '
                         'Cross and no Mass.'},
 'holy_family': {'kind': 'feast',
                 'name': 'Holy Family',
                 'rank': 'feast',
                 'text': 'The family of Jesus, Mary and Joseph, kept on the Sunday after Christmas (or 30 December) '
                         'as a model for Christian family life. It became a feast of the whole Latin Church in '
                         '1921.'},
 'holy_saturday': {'kind': 'commemoration',
                   'name': 'Holy Saturday',
                   'rank': 'triduum',
                   'text': 'The day Christ lay in the tomb and, in Christian belief, descended to the dead to free '
                           'them. Night ends with the Easter Vigil; in Jerusalem the Orthodox receive the Holy Fire '
                           'from the Holy Sepulchre that afternoon.'},
 'holy_thursday': {'kind': 'feast',
                   'name': 'Holy Thursday',
                   'rank': 'triduum',
                   'text': "The Last Supper: Christ's institution of the Eucharist, his washing of the disciples' "
                           'feet and his betrayal in Gethsemane. Many rites wash feet during the service; the Latin '
                           'Church also blesses the holy oils, and in Kerala the day is Pesaha Thursday, marked with '
                           'a special unleavened bread.'},
 'immaculate_conception': {'kind': 'feast',
                           'name': 'Immaculate Conception',
                           'rank': 'solemnity',
                           'text': 'The Catholic belief that Mary was preserved from original sin from the moment of '
                                   'her conception (not the virgin birth of Christ). Pius IX defined it as dogma in '
                                   '1854.'},
 'immaculate_heart': {'kind': 'feast',
                      'name': 'Immaculate Heart of Mary',
                      'rank': 'memorial',
                      'text': "A memorial of the Virgin Mary's love for God and humanity, kept the day after the "
                              'Sacred Heart. The devotion grew after the Fátima apparitions (1917) and was extended '
                              'to the whole Latin Church in 1944.'},
 'joseph': {'kind': 'feast',
            'name': 'St. Joseph',
            'rank': 'solemnity',
            'text': 'St. Joseph, husband of the Virgin Mary and guardian of Jesus. Pius IX declared him patron of the '
                    'universal Church in 1870.'},
 'lent': {'kind': 'fast',
          'name': 'Lent',
          'rank': 'season',
          'text': 'The forty days of prayer, fasting and almsgiving before Easter in the Latin Church, recalling '
                  "Christ's forty days in the desert. It runs from Ash Wednesday to the Mass of the Lord's Supper on "
                  'Holy Thursday; Sundays are not fast days.'},
 'mary_mother_of_god': {'kind': 'feast',
                        'name': 'Mary, Mother of God',
                        'rank': 'solemnity',
                        'text': 'The octave day of Christmas in the Latin Church, honoring Mary as Mother of God '
                                '(Theotokos), the title affirmed at the Council of Ephesus (431). It is also the '
                                'World Day of Peace.'},
 'nativity': {'kind': 'feast',
              'name': 'Nativity of Christ',
              'rank': 'solemnity',
              'text': 'The birth of Jesus at Bethlehem (Matthew 1-2, Luke 2). Rome attests 25 December in 336; '
                      'churches that follow the Julian calendar keep the same date, which now falls on 7 January '
                      'civil, and the Coptic Church keeps it in the month of Koiak, also on 7 January civil.'},
 'nativity_john_baptist': {'kind': 'feast',
                           'name': 'Nativity of St. John the Baptist',
                           'rank': 'solemnity',
                           'text': 'The birth of John the Baptist to the aged Zechariah and Elizabeth (Luke 1), six '
                                   'months before Christmas. He is one of the very few saints whose birth, not '
                                   'death, is celebrated.'},
 'nativity_theotokos': {'kind': 'feast',
                        'name': 'Nativity of the Theotokos',
                        'rank': 'feast',
                        'text': 'The birth of the Virgin Mary to Joachim and Anna, as told in the 2nd-century '
                                'Protoevangelium of James. In the Byzantine year it is the first great feast after '
                                'the new year of 1 September.'},
 'palm_sunday': {'kind': 'feast',
                 'name': 'Palm Sunday',
                 'rank': 'solemnity',
                 'text': "Christ's entry into Jerusalem a week before the Resurrection, greeted by crowds with palm "
                         "branches and cries of 'Hosanna' (in all four Gospels). It opens Holy Week; palms, olive or "
                         'willow branches are blessed and carried in procession.'},
 'pascha': {'kind': 'feast',
            'name': 'Pascha (Easter)',
            'rank': 'feast_of_feasts',
            'text': 'The Resurrection of Christ on the third day after the Crucifixion, the oldest and greatest '
                    "Christian feast ('Feast of Feasts'). Its name comes from the Hebrew Pesach, Passover. Since the "
                    'Council of Nicaea (325) it is kept on the Sunday after the first full moon of spring, but '
                    'Western and Eastern churches compute that date with different calendars and tables, so the two '
                    'Easters often fall on different Sundays.'},
 'pentecost': {'kind': 'feast',
               'name': 'Pentecost',
               'rank': 'solemnity',
               'text': 'The descent of the Holy Spirit on the apostles fifty days after Pascha, when they began to '
                       'preach in many languages (Acts 2); often called the birthday of the Church. Byzantine '
                       'churches keep it as Trinity Day, with kneeling prayers at Vespers after fifty days without '
                       'kneeling.'},
 'peter_paul': {'kind': 'feast',
                'name': 'Sts Peter and Paul',
                'rank': 'solemnity',
                'text': 'The apostles Peter and Paul, by tradition martyred in Rome under Nero in the 60s: Peter '
                        "crucified and Paul beheaded. In the Byzantine rite the feast ends the Apostles' Fast."},
 'presentation_of_the_lord': {'kind': 'feast',
                              'name': 'Presentation of the Lord',
                              'rank': 'feast',
                              'text': 'The presentation of the infant Jesus in the Temple forty days after his birth '
                                      'and the purification of Mary, when the aged Simeon and the prophetess Anna '
                                      "recognized him (Luke 2:22-40). Candles are blessed ('Candlemas'); in Armenia "
                                      'bonfires are lit on its eve (Trndez).'},
 'sacred_heart': {'kind': 'feast',
                  'name': 'Sacred Heart of Jesus',
                  'rank': 'solemnity',
                  'text': 'A Latin solemnity honoring the love of Christ, symbolised by his heart, on the Friday '
                          'after the second Sunday after Pentecost. It spread from the 17th-century visions of St '
                          'Margaret Mary Alacoque and became universal in 1856.'},
 'transfiguration': {'kind': 'feast',
                     'name': 'Transfiguration',
                     'rank': 'feast',
                     'text': 'Christ shone with divine light on a mountain (traditionally Tabor) before Peter, James '
                             'and John, with Moses and Elijah beside him (Matthew 17). Byzantine churches bless '
                             'grapes and other first fruits.'},
 'trinity_sunday': {'kind': 'feast',
                    'name': 'Trinity Sunday',
                    'rank': 'solemnity',
                    'text': 'The Sunday after Pentecost in the Latin Church, honoring the doctrine of the Trinity: '
                            'one God in Father, Son and Holy Spirit. It was extended to the whole Western Church in '
                            '1334.'}}

SAINTS = [{'day': 2,
  'key': 's_basil_great',
  'month': 1,
  'name': 'St. Basil the Great',
  'rank': 'saint',
  'text': 'Archbishop of Caesarea in Cappadocia (c. 330-379), one of the three Cappadocian Fathers. He defended the '
          'divinity of the Holy Spirit against the Arians, wrote rules that still shape Eastern monasticism, and '
          'founded a large complex for the poor and sick. A Divine Liturgy bearing his name is served on several '
          "great days of the year, and in Greek homes the New Year 'Vasilopita' cake is cut in his honor."},
 {'day': 2,
  'key': 's_gregory_nazianzen',
  'month': 1,
  'name': 'St. Gregory Nazianzen',
  'rank': 'saint',
  'text': 'Gregory of Nazianzus (c. 329–390), a Cappadocian bishop and friend of St. Basil, briefly led the Church of '
          'Constantinople and presided for a time over the Council of 381. His five Theological Orations on the '
          "Trinity earned him the title 'the Theologian' in the East, and he is also counted among the Doctors of "
          'the Church in the West. He wrote much poetry and is honored as a master of Christian rhetoric.'},
 {'day': 17,
  'key': 's_anthony_great',
  'month': 1,
  'name': 'St. Anthony the Great',
  'rank': 'saint',
  'text': 'Anthony (c. 251–356) was an Egyptian Christian who gave away his inheritance and withdrew into the '
          'desert, living for decades as a hermit near the Red Sea. His Life, written by St. Athanasius, spread the '
          'monastic ideal across the Christian world, and he is called the Father of Monks. He is usually shown with '
          'a staff, a bell and sometimes a pig, and in many places animals are blessed on his day.'},
 {'day': 21,
  'key': 's_agnes',
  'month': 1,
  'name': 'St. Agnes',
  'rank': 'saint',
  'text': 'Agnes was a young Roman martyr, put to death probably in the persecution of Diocletian around 304, and '
          'buried on the Via Nomentana, where a basilica stands over her tomb. She is one of the virgin martyrs '
          'named in the Roman Canon of the Mass. On her day two lambs are blessed in Rome, and their wool is woven '
          'into the pallia that the Pope gives to metropolitan archbishops.'},
 {'day': 24,
  'key': 's_francis_de_sales',
  'month': 1,
  'name': 'St. Francis de Sales',
  'rank': 'saint',
  'text': 'Francis de Sales (1567–1622) was bishop of Geneva, working from Annecy in Savoy during the Catholic '
          'Reformation. His Introduction to the Devout Life taught that holiness is possible in every state of life, '
          'not only in the cloister. With St. Jane Frances de Chantal he founded the Visitation nuns; he is a Doctor '
          'of the Church and patron of writers and journalists.'},
 {'day': 25,
  'key': 's_conversion_of_paul',
  'month': 1,
  'name': 'Conversion of St. Paul',
  'rank': 'major',
  'text': 'This feast recalls the moment, told in the Acts of the Apostles, when Saul of Tarsus, a persecutor of the '
          'first Christians, was struck down by a vision of the risen Christ on the road to Damascus. Baptized, he '
          'became Paul, the Apostle to the Gentiles, whose letters form a large part of the New Testament. The feast '
          'closes the annual Week of Prayer for Christian Unity.'},
 {'day': 26,
  'key': 's_timothy_and_titus',
  'month': 1,
  'name': 'Sts Timothy and Titus',
  'rank': 'saint',
  'text': 'Timothy and Titus were companions and fellow workers of St. Paul in the first century. Tradition holds '
          'that Timothy became the first bishop of Ephesus and Titus the first bishop of Crete. Three letters of the '
          'New Testament, the Pastoral Epistles, are addressed to them, which is why they are remembered together '
          "the day after Paul's conversion."},
 {'day': 28,
  'key': 's_thomas_aquinas',
  'month': 1,
  'name': 'St. Thomas Aquinas',
  'rank': 'saint',
  'text': 'Thomas Aquinas (c. 1225–1274) was an Italian Dominican friar who taught at Paris and Naples. His Summa '
          'Theologiae joined Aristotelian philosophy with Christian theology and became the standard framework of '
          'Catholic theological teaching. He also wrote the hymns for the feast of Corpus Christi. A Doctor of the '
          'Church, he is called the Angelic Doctor and is patron of Catholic universities and schools.'},
 {'day': 31,
  'key': 's_john_bosco',
  'month': 1,
  'name': 'St. John Bosco',
  'rank': 'saint',
  'text': 'John Bosco (1815–1888) was a priest in Turin who gathered poor and abandoned boys of the industrial city, '
          "giving them schooling, trades and religious formation. His 'preventive system' of education relied on "
          'reason, religion and kindness rather than punishment. He founded the Salesians, named after St. Francis de '
          'Sales, and with St. Mary Mazzarello the Daughters of Mary Help of Christians.'},
 {'day': 3,
  'key': 's_blaise',
  'month': 2,
  'name': 'St. Blaise',
  'rank': 'saint',
  'text': 'Blaise was a bishop of Sebaste in Armenia, martyred in the early fourth century. Tradition holds that he '
          'saved a boy who was choking on a fishbone, so he became the patron of throat ailments. On his day '
          'Catholics receive the blessing of throats, given with two crossed candles held under the chin.'},
 {'day': 5,
  'key': 's_agatha',
  'month': 2,
  'name': 'St. Agatha',
  'rank': 'saint',
  'text': 'Agatha was a virgin martyr of Catania in Sicily, put to death probably in the persecution of Decius '
          'around 251. She is named in the Roman Canon of the Mass, and Catania keeps her feast with one of the '
          'largest processions in Italy. Tradition holds that her veil stopped an eruption of Mount Etna, so she is '
          'invoked against fire and volcanoes.'},
 {'day': 6,
  'key': 's_paul_miki_and_companions',
  'month': 2,
  'name': 'Sts Paul Miki and Companions',
  'rank': 'saint',
  'text': 'Paul Miki, a Japanese Jesuit, and twenty-five companions, among them Franciscan friars, catechists and '
          'young boys, were crucified on a hill at Nagasaki on 5 February 1597 by order of Toyotomi Hideyoshi. They '
          'were the first martyrs of the Church in Japan. Their deaths began some two and a half centuries of '
          'persecution, during which hidden Christian communities kept the faith in secret.'},
 {'day': 8,
  'key': 's_josephine_bakhita',
  'month': 2,
  'name': 'St. Josephine Bakhita',
  'rank': 'saint',
  'text': 'Bakhita (c. 1869–1947) was born in Darfur, kidnapped as a child by slave traders and sold several times '
          'before being brought to Italy. There she became a Christian, won her freedom in court and joined the '
          'Canossian Sisters, serving for decades in Schio. Canonised in 2000 as the first saint of Sudan, she is '
          'patron of victims of human trafficking, and her day is a world day of prayer against trafficking.'},
 {'day': 10,
  'key': 's_scholastica',
  'month': 2,
  'name': 'St. Scholastica',
  'rank': 'saint',
  'text': 'Scholastica (c. 480–543) was, by tradition, the twin sister of St. Benedict, and led a community of '
          'consecrated women near his monastery of Monte Cassino. St. Gregory the Great tells that at their last '
          'meeting her prayer brought a storm that kept Benedict talking with her through the night. She is honored '
          'as the patron of Benedictine nuns.'},
 {'day': 14,
  'key': 's_cyril_and_methodius',
  'month': 2,
  'name': 'Sts Cyril and Methodius',
  'rank': 'saint',
  'text': 'Cyril (Constantine, 827–869) and his brother Methodius (815–885), Greeks from Thessalonica, were sent in '
          '863 as missionaries to Great Moravia. They translated the Scriptures and the liturgy into Old Church '
          'Slavonic, for which the Glagolitic alphabet was devised, and so laid the foundation of Slavic Christian '
          'culture. Honored as Apostles to the Slavs and Equals to the Apostles, they are also co-patrons of '
          'Europe.'},
 {'day': 22,
  'key': 's_chair_of_peter',
  'month': 2,
  'name': 'Chair of St. Peter',
  'rank': 'major',
  'text': "This feast honors St. Peter's mission as teacher and shepherd of the Church, symbolised by the bishop's "
          'chair (cathedra), and through him the ministry of the Bishop of Rome. Its Roman origins go back to at '
          "least the fourth century. In St. Peter's Basilica a wooden chair encased in Bernini's bronze 'Cathedra "
          "Petri' is the visible symbol of the feast."},
 {'day': 23,
  'key': 's_polycarp',
  'month': 2,
  'name': 'St. Polycarp',
  'rank': 'saint',
  'text': 'Polycarp (c. 69–155) was bishop of Smyrna in Asia Minor and, by tradition, a disciple of the Apostle '
          'John, which makes him a living link between the apostles and later generations. His Letter to the '
          'Philippians survives, and the Martyrdom of Polycarp, describing his death by fire in old age, is the '
          'oldest detailed account of a Christian martyrdom. He is honored as a martyr and Apostolic Father by '
          'Churches of both East and West.'},
 {'day': 27,
  'key': 's_gregory_of_narek',
  'month': 2,
  'name': 'St. Gregory of Narek',
  'rank': 'saint',
  'text': 'Gregory of Narek (c. 951–1003) was an Armenian monk, priest and mystical poet at the monastery of Narek '
          "near Lake Van. His Book of Lamentations, ninety-five prayers 'from the depths of the heart', is a classic "
          'of Armenian literature and devotion. Pope Francis declared him a Doctor of the Church in 2015, and his '
          'optional memorial was added to the General Roman Calendar in 2021.'},
 {'day': 7,
  'key': 's_perpetua_and_felicity',
  'month': 3,
  'name': 'Sts Perpetua and Felicity',
  'rank': 'saint',
  'text': 'Perpetua, a young noblewoman and mother, and Felicity, a slave who gave birth in prison, were martyred '
          'with companions in the amphitheatre of Carthage in 203. The Passion of Perpetua and Felicity includes '
          "Perpetua's own prison diary, one of the earliest surviving writings by a Christian woman. Both are named "
          'in the Roman Canon of the Mass.'},
 {'day': 17,
  'key': 's_patrick',
  'month': 3,
  'name': 'St. Patrick',
  'rank': 'saint',
  'text': 'Patrick was a fifth-century Romano-British Christian who was carried off to Ireland as a slave in his '
          'youth, escaped, and later returned as a bishop and missionary. His Confession and Letter to Coroticus are '
          'the earliest documents of Irish history. He is honored as the Apostle and patron of Ireland; tradition '
          'holds that he explained the Trinity with a shamrock.'},
 {'day': 7,
  'key': 's_john_baptist_de_la_salle',
  'month': 4,
  'name': 'St. John Baptist de La Salle',
  'rank': 'saint',
  'text': 'John Baptist de La Salle (1651–1719), a priest of Reims, gave up wealth and position to found the '
          'Brothers of the Christian Schools, who taught poor children free of charge. He pioneered teaching in the '
          'vernacular, classroom instruction in groups and the training of teachers in colleges. He is patron of '
          'teachers.'},
 {'day': 11,
  'key': 's_stanislaus',
  'month': 4,
  'name': 'St. Stanislaus',
  'rank': 'saint',
  'text': 'Stanislaus of Szczepanów (c. 1030–1079) was bishop of Kraków. Tradition holds that he rebuked King '
          'Bolesław II for injustice and immorality and was killed by the king, or at his order, while celebrating '
          'Mass. He is a principal patron of Poland, and his relics rest in Wawel Cathedral.'},
 {'day': 23,
  'key': 's_george',
  'month': 4,
  'name': 'St. George',
  'rank': 'saint',
  'text': 'George was a soldier martyred at Lydda (Lod) in Palestine, probably under Diocletian around 303, and was '
          'venerated there from early times. He is one of the most popular saints of both East and West, called the '
          'Great-martyr and Trophy-bearer, and patron of soldiers and of many lands and cities, among them England, '
          'Georgia and Moscow. Tradition, spread in the Middle Ages, holds that he slew a dragon, the image by which '
          'he is usually shown.'},
 {'day': 25,
  'key': 's_mark',
  'month': 4,
  'name': 'St. Mark',
  'rank': 'major',
  'text': 'Mark the Evangelist is traditionally identified with John Mark of the Acts of the Apostles, a companion '
          'of Paul and Barnabas and later of Peter, whose preaching his Gospel is said to record. His Gospel is '
          'generally held to be the earliest of the four. Tradition holds that he founded the Church of Alexandria '
          'and was martyred there; his symbol is the winged lion, and Venice, which claims his relics, took him as '
          'patron.'},
 {'day': 29,
  'key': 's_catherine_of_siena',
  'month': 4,
  'name': 'St. Catherine of Siena',
  'rank': 'saint',
  'text': 'Catherine Benincasa (1347–1380), a Dominican tertiary of Siena, was a mystic who also nursed the sick and '
          'worked for peace between Italian cities. Her letters helped persuade Pope Gregory XI to return the papacy '
          'from Avignon to Rome, and her Dialogue is a classic of spiritual writing. She is a Doctor of the Church, '
          'patron of Italy and co-patron of Europe.'},
 {'day': 2,
  'key': 's_athanasius',
  'month': 5,
  'name': 'St. Athanasius',
  'rank': 'saint',
  'text': "Athanasius (c. 296–373) was patriarch of Alexandria and the leading defender of the Council of Nicaea's "
          'teaching that the Son is of one being with the Father, against Arianism. He was exiled five times for his '
          'stand. His writings include On the Incarnation and the Life of Anthony, and his Easter letter of 367 is '
          'the earliest list of exactly the 27 books of the New Testament. He is called the Apostolic and a pillar '
          'of Orthodoxy.'},
 {'day': 3,
  'key': 's_james_brother_of_the_lord',
  'month': 5,
  'name': 'St. James, brother of the Lord',
  'rank': 'major',
  'text': "Leader of the church of Jerusalem after the Ascension, called 'brother of the Lord' and 'the Just', who "
          'spoke decisively at the Apostolic Council (Acts 15). He is traditionally the author of the Epistle of '
          'James and was killed in Jerusalem around 62; the ancient Liturgy of St. James, still served on his feast, '
          'bears his name.'},
 {'day': 3,
  'key': 's_philip_apostle',
  'month': 5,
  'name': 'St. Philip the Apostle',
  'rank': 'major',
  'text': "Philip, from Bethsaida in Galilee, was one of the Twelve Apostles; in John's Gospel he brings Nathanael "
          "to Jesus and asks him, 'Lord, show us the Father'. Tradition holds that he preached in Asia Minor and "
          'died as a martyr at Hierapolis in Phrygia, where his tomb was identified by archaeologists in 2011. He is '
          'distinct from Philip the Deacon of the Acts of the Apostles.'},
 {'day': 10,
  'key': 's_john_of_avila',
  'month': 5,
  'name': 'St. John of Ávila',
  'rank': 'saint',
  'text': 'John of Ávila (1500–1569) was a Spanish priest and preacher, called the Apostle of Andalusia, who also '
          'founded colleges and advised reformers such as Teresa of Ávila, Ignatius of Loyola and John of God. His '
          'spiritual treatise Audi, filia was widely read. Pope Benedict XVI named him a Doctor of the Church in '
          '2012, and he is patron of Spanish diocesan clergy.'},
 {'day': 14,
  'key': 's_matthias',
  'month': 5,
  'name': 'St. Matthias',
  'rank': 'major',
  'text': 'Matthias was chosen by lot, as told in the Acts of the Apostles, to take the place of Judas Iscariot '
          'among the Twelve, having followed Jesus from his baptism to the Ascension. Little else is known of his '
          'life; traditions place his preaching and martyrdom variously in Judaea, Ethiopia or Colchis. Relics '
          'claimed as his are kept at Trier in Germany.'},
 {'day': 25,
  'key': 's_bede',
  'month': 5,
  'name': 'St. Bede the Venerable',
  'rank': 'saint',
  'text': 'Bede (c. 673–735) was a monk of the twin monastery of Wearmouth–Jarrow in Northumbria. His Ecclesiastical '
          'History of the English People is the main source for early English history, and his works on chronology '
          "spread the custom of dating years 'Anno Domini'. Declared a Doctor of the Church in 1899, he was the "
          'first English-born holder of that title.'},
 {'day': 26,
  'key': 's_philip_neri',
  'month': 5,
  'name': 'St. Philip Neri',
  'rank': 'saint',
  'text': 'Philip Neri (1515–1595), a Florentine who spent his life in Rome, drew clergy and lay people to prayer, '
          'Scripture, music and works of charity through informal gatherings that became the Congregation of the '
          'Oratory. Known for his humour and gentleness, he is called the Apostle of Rome. The musical oratorio '
          'takes its name from the services held in his Oratory.'},
 {'day': 1,
  'key': 's_justin_martyr',
  'month': 6,
  'name': 'St. Justin Martyr',
  'rank': 'saint',
  'text': 'Justin (c. 100–165), a philosopher born at Flavia Neapolis (Nablus) in Samaria, became a Christian after '
          'long searching and taught in Rome. His Apologies and Dialogue with Trypho defend the faith to pagans and '
          'Jews and include the earliest detailed description of the Sunday Eucharist. He was beheaded in Rome with '
          'several of his students and is patron of philosophers.'},
 {'day': 3,
  'key': 's_charles_lwanga_and_companions',
  'month': 6,
  'name': 'Sts Charles Lwanga and Companions',
  'rank': 'saint',
  'text': 'Charles Lwanga and twenty-one companions, Catholic pages and officials at the court of King Mwanga II of '
          'Buganda, were killed between 1885 and 1887, most of them burned alive at Namugongo on 3 June 1886; '
          'Anglican converts died with them. They were canonised in 1964 as the Uganda Martyrs. Their shrine at '
          'Namugongo draws huge pilgrimages every 3 June.'},
 {'day': 5,
  'key': 's_boniface',
  'month': 6,
  'name': 'St. Boniface',
  'rank': 'saint',
  'text': 'Boniface (c. 675–754), born Wynfrith in Wessex, was an English Benedictine monk sent by the Pope as '
          'missionary to the Germanic peoples. He organized the Church in Germany as archbishop of Mainz and founded '
          'the abbey of Fulda, where he is buried. He was killed by raiders in Frisia, and he is called the Apostle '
          'of Germany.'},
 {'day': 9,
  'key': 's_ephrem',
  'month': 6,
  'name': 'St. Ephrem the Syrian',
  'rank': 'saint',
  'text': 'Ephrem (c. 306–373) was a deacon, teacher and poet of Nisibis and later Edessa in Mesopotamia. His '
          'hundreds of hymns and verse homilies in Syriac, teaching doctrine through poetry and images, earned him '
          "the title 'Harp of the Holy Spirit'. He is honored by all the Syriac Churches and by the Byzantine "
          'tradition, and in 1920 he was declared a Doctor of the Church.'},
 {'day': 11,
  'key': 's_barnabas',
  'month': 6,
  'name': 'St. Barnabas',
  'rank': 'saint',
  'text': "Barnabas, a Levite from Cyprus named Joseph, was given his name, meaning 'son of encouragement', by the "
          'apostles. As told in the Acts of the Apostles, he introduced the newly converted Paul to the Church of '
          'Jerusalem and traveled with him on the first missionary journey. Though not one of the Twelve, he is '
          'called an apostle; tradition holds that he was martyred at Salamis, and he is the founder and patron of '
          'the Church of Cyprus.'},
 {'day': 13,
  'key': 's_anthony_of_padua',
  'month': 6,
  'name': 'St. Anthony of Padua',
  'rank': 'saint',
  'text': 'Anthony (1195–1231), born Fernando in Lisbon, became a Franciscan friar hoping for martyrdom in Morocco, '
          'but became instead a celebrated preacher in Italy and France. He died at Padua, where his basilica is a '
          'major shrine, and was canonised within a year. A Doctor of the Church, he is widely invoked to find lost '
          "things, and 'St. Anthony's bread' for the poor is a custom in his honor."},
 {'day': 21,
  'key': 's_aloysius_gonzaga',
  'month': 6,
  'name': 'St. Aloysius Gonzaga',
  'rank': 'saint',
  'text': 'Aloysius Gonzaga (1568–1591) was the eldest son of an Italian noble family who renounced his inheritance '
          'to join the Jesuits in Rome. While a student he nursed victims of a plague epidemic and died of the '
          'disease aged twenty-three. He is patron of young people and students.'},
 {'day': 22,
  'key': 's_john_fisher_and_thomas_more',
  'month': 6,
  'name': 'Sts John Fisher and Thomas More',
  'rank': 'saint',
  'text': 'John Fisher (1469–1535), bishop of Rochester and cardinal, and Thomas More (1478–1535), lawyer, humanist '
          'author of Utopia and former Lord Chancellor of England, refused to accept King Henry VIII as Supreme Head '
          'of the Church in England. Both were beheaded in 1535. They were canonised together in 1935; More is '
          'patron of statesmen and politicians.'},
 {'day': 27,
  'key': 's_cyril_of_alexandria',
  'month': 6,
  'name': 'St. Cyril of Alexandria',
  'rank': 'saint',
  'text': 'Patriarch of Alexandria (412-444) who led the defence of the title Theotokos (Mother of God) against '
          'Nestorius and presided at the Council of Ephesus in 431. His formula of the one incarnate nature of God '
          'the Word became a touchstone of Christology, and his writings are claimed as authoritative by '
          'Chalcedonian and non-Chalcedonian churches alike.'},
 {'day': 28,
  'key': 's_irenaeus',
  'month': 6,
  'name': 'St. Irenaeus',
  'rank': 'saint',
  'text': 'Irenaeus (c. 130–c. 202), from Smyrna in Asia Minor, heard St. Polycarp in his youth and became bishop of '
          'Lyon in Gaul. His work Against Heresies refuted the Gnostic teachers and set out the rule of faith handed '
          'down through the apostolic succession of bishops. Pope Francis declared him a Doctor of the Church in '
          "2022 with the title 'Doctor of Unity'."},
 {'day': 3,
  'key': 's_thomas_apostle',
  'month': 7,
  'name': 'St. Thomas the Apostle',
  'rank': 'major',
  'text': "Thomas, called Didymus ('the Twin'), was one of the Twelve Apostles. In John's Gospel he doubts the "
          "resurrection until he sees the risen Christ, then confesses 'My Lord and my God'. Tradition holds that he "
          'preached in Mesopotamia, Persia and India and was martyred near Mylapore (Chennai); the Saint Thomas '
          'Christians of India trace their Church to him, and Edessa long kept his relics.'},
 {'day': 11,
  'key': 's_benedict',
  'month': 7,
  'name': 'St. Benedict',
  'rank': 'saint',
  'text': 'Benedict of Nursia (c. 480–547) left his studies in Rome to live as a hermit at Subiaco and later founded '
          'the monastery of Monte Cassino. His Rule for monks, balancing prayer, work and study later summed up in '
          "the motto 'ora et labora', became the basis of Western monastic life. He is honored as the father of "
          'Western monasticism and, in the Catholic Church, as the principal patron of Europe.'},
 {'day': 15,
  'key': 's_bonaventure',
  'month': 7,
  'name': 'St. Bonaventure',
  'rank': 'saint',
  'text': 'Bonaventure (1221–1274), born Giovanni di Fidanza near Viterbo, taught theology at Paris and was elected '
          'Minister General of the Franciscans, guiding the order through a difficult period. He wrote a Life of St '
          'Francis and The Journey of the Mind into God. He was made a cardinal and died during the Second Council '
          'of Lyon; he is a Doctor of the Church called the Seraphic Doctor.'},
 {'day': 22,
  'key': 's_mary_magdalene',
  'month': 7,
  'name': 'St. Mary Magdalene',
  'rank': 'major',
  'text': 'Mary of Magdala was a Galilean disciple of Jesus who, according to the Gospels, stood by the cross and '
          'was the first to see the risen Christ and announce his resurrection to the apostles. She is therefore '
          "called 'Apostle to the Apostles' and, in the East, Equal to the Apostles and Myrrh-bearer. Tradition "
          'holds that she later lived at Ephesus, while a Western tradition links her to Provence; an Eastern '
          'tradition holds that she gave a red egg to the emperor Tiberius.'},
 {'day': 23,
  'key': 's_bridget_of_sweden',
  'month': 7,
  'name': 'St. Bridget of Sweden',
  'rank': 'saint',
  'text': "Bridget (Birgitta, 1303–1373) was a Swedish noblewoman, wife and mother of eight who, after her husband's "
          'death, devoted herself to prayer and recorded her visions in the Revelations. She founded the Order of '
          'the Most Holy Saviour (Bridgettines) and lived her last years in Rome, urging the popes to return from '
          'Avignon. She is a co-patron of Europe.'},
 {'day': 24,
  'key': 's_sharbel',
  'month': 7,
  'name': 'St. Sharbel Makhluf',
  'rank': 'saint',
  'text': 'Sharbel (Charbel) Makhluf (1828–1898) was a Maronite monk and priest of Lebanon who spent his last '
          'twenty-three years as a hermit at the hermitage of Sts Peter and Paul above the monastery of Annaya. '
          "Reports of healings at his tomb drew pilgrims of many faiths. Canonised in 1977, he is Lebanon's "
          'best-known saint and his optional memorial is in the General Roman Calendar.'},
 {'day': 25,
  'key': 's_james_son_of_zebedee',
  'month': 7,
  'name': 'St. James, son of Zebedee',
  'rank': 'major',
  'text': 'James, son of Zebedee and brother of John, was a Galilean fisherman and one of the Twelve, present with '
          'Peter and John at the Transfiguration and in Gethsemane. Beheaded by Herod Agrippa around 44, he was the '
          'first apostle to die as a martyr. A medieval tradition holds that his body lies at Santiago de Compostela '
          'in Spain, the goal of the great pilgrimage route, the Camino; he is called James the Great.'},
 {'day': 26,
  'key': 's_anne_and_joachim',
  'month': 7,
  'name': 'Sts Joachim and Anne',
  'rank': 'saint',
  'text': 'Joachim and Anne are, by tradition, the parents of the Virgin Mary and grandparents of Jesus. Their names '
          "and story, including Mary's birth after long childlessness, come from the second-century Protoevangelium "
          'of James, not from the New Testament. Churches of East and West honor them as models of faithful married '
          'life, and Anne is especially popular as a patron of mothers and grandparents.'},
 {'day': 29,
  'key': 's_martha_mary_and_lazarus',
  'month': 7,
  'name': 'Sts Martha, Mary and Lazarus',
  'rank': 'saint',
  'text': 'Martha, Mary and their brother Lazarus of Bethany were friends of Jesus who welcomed him into their home; '
          "the Gospel of John tells that he raised Lazarus from the tomb. Martha's confession of faith and Mary's "
          "listening at Jesus' feet are well-known Gospel scenes. Since 2021 the three siblings are kept together on "
          '29 July in the Roman Calendar, a day formerly given to Martha alone.'},
 {'day': 31,
  'key': 's_ignatius_of_loyola',
  'month': 7,
  'name': 'St. Ignatius of Loyola',
  'rank': 'saint',
  'text': 'Ignatius of Loyola (1491–1556) was a Basque soldier who, recovering from a war wound, turned to God and '
          'wrote the Spiritual Exercises, a method of prayer and discernment still widely used. With companions from '
          'the University of Paris he founded the Society of Jesus (Jesuits) in 1540, which became central to '
          "Catholic education and missions. His motto was 'For the greater glory of God'."},
 {'day': 1,
  'key': 's_alphonsus_liguori',
  'month': 8,
  'name': 'St. Alphonsus Liguori',
  'rank': 'saint',
  'text': "Alphonsus Maria de' Liguori (1696–1787), a Neapolitan lawyer turned priest, founded the Redemptorists to "
          "preach to the rural poor of southern Italy and later became bishop of Sant'Agata dei Goti. His Moral "
          'Theology, combining firmness with pastoral mildness, made him the patron of confessors and moral '
          'theologians. He also wrote popular devotional books and hymns, and he is a Doctor of the Church.'},
 {'day': 4,
  'key': 's_john_vianney',
  'month': 8,
  'name': 'St. John Vianney',
  'rank': 'saint',
  'text': 'Jean-Marie Vianney (1786–1859) struggled with his studies but was ordained and sent to the small village '
          'of Ars near Lyon. As its parish priest, the Curé of Ars, he became famous as a confessor, spending up to '
          'sixteen hours a day hearing confessions of pilgrims from all over France. He is patron of parish '
          'priests.'},
 {'day': 8,
  'key': 's_dominic',
  'month': 8,
  'name': 'St. Dominic',
  'rank': 'saint',
  'text': 'Dominic de Guzmán (1170–1221), a Castilian priest, preached among the Cathars of southern France and '
          'founded the Order of Preachers (Dominicans) in 1216, combining study, poverty and preaching. The order '
          'spread rapidly to the new universities of Europe. Tradition associates him with the spread of the '
          'Rosary.'},
 {'day': 9,
  'key': 's_teresa_benedicta_of_the_cross',
  'month': 8,
  'name': 'St. Teresa Benedicta of the Cross (Edith Stein)',
  'rank': 'saint',
  'text': 'Edith Stein (1891–1942), born to a Jewish family in Breslau, was a philosopher and student of Edmund '
          'Husserl who became a Catholic in 1922 and later a Discalced Carmelite nun as Teresa Benedicta of the '
          'Cross. Arrested in the Netherlands by the Nazis, she was murdered at Auschwitz with her sister Rosa. '
          'Canonised in 1998, she was named a co-patron of Europe in 1999.'},
 {'day': 10,
  'key': 's_lawrence',
  'month': 8,
  'name': 'St. Lawrence',
  'rank': 'major',
  'text': 'Lawrence was one of the seven deacons of Rome, martyred in 258 in the persecution of Valerian a few days '
          "after Pope Sixtus II. Tradition holds that, ordered to hand over the Church's treasures, he presented the "
          'poor, and that he was roasted on a gridiron, joking with his executioners. He is one of the most '
          "venerated martyrs of Rome; the Perseid meteors of mid-August are popularly called the 'Tears of St "
          "Lawrence'."},
 {'day': 11,
  'key': 's_clare',
  'month': 8,
  'name': 'St. Clare',
  'rank': 'saint',
  'text': 'Clare of Assisi (1194–1253), a noblewoman inspired by St. Francis, left her family in 1212 to follow '
          'Christ in poverty and founded the Order of Poor Ladies (Poor Clares) at San Damiano. Her Rule was the '
          'first written by a woman for women religious. Tradition holds that she repelled attacking soldiers by '
          'holding up the Eucharist; she is patron of television.'},
 {'day': 14,
  'key': 's_maximilian_kolbe',
  'month': 8,
  'name': 'St. Maximilian Kolbe',
  'rank': 'saint',
  'text': 'Maximilian Kolbe (1894–1941) was a Polish Franciscan friar who founded the Militia Immaculatae and a '
          'large friary and publishing house at Niepokalanów, and also worked as a missionary in Japan. Imprisoned '
          'at Auschwitz, he offered his life in place of a stranger, a family man condemned to death by starvation, '
          'and was killed by lethal injection. He was canonised in 1982 as a martyr of charity.'},
 {'day': 20,
  'key': 's_bernard_of_clairvaux',
  'month': 8,
  'name': 'St. Bernard of Clairvaux',
  'rank': 'saint',
  'text': 'Bernard (1090–1153), a Burgundian noble, entered the reformed monastery of Cîteaux and became founding '
          'abbot of Clairvaux, the most influential Cistercian house. His sermons on the Song of Songs and his '
          'devotion to the Virgin Mary shaped medieval spirituality, and he was an adviser to popes and kings and '
          'preacher of the Second Crusade. He is a Doctor of the Church called the Mellifluous Doctor.'},
 {'day': 21,
  'key': 's_pius_x',
  'month': 8,
  'name': 'St. Pius X',
  'rank': 'saint',
  'text': 'Giuseppe Sarto (1835–1914), son of a village postman in the Veneto, became Pope Pius X in 1903 with the '
          "motto 'to restore all things in Christ'. He encouraged frequent Communion and lowered the age of First "
          'Communion to about seven, ordered the codification of canon law and reformed church music and the '
          'breviary. He was canonised in 1954.'},
 {'day': 24,
  'key': 's_bartholomew',
  'month': 8,
  'name': 'St. Bartholomew the Apostle',
  'rank': 'major',
  'text': 'Bartholomew, one of the Twelve and often identified with Nathanael of Cana, is traditionally said to have '
          'preached in India, Armenia and other lands. Tradition holds that he was flayed and martyred. He is '
          'commemorated as an apostle and martyr.'},
 {'day': 27,
  'key': 's_monica',
  'month': 8,
  'name': 'St. Monica',
  'rank': 'saint',
  'text': 'Monica (c. 332–387), born in Roman North Africa, was the mother of St. Augustine of Hippo. As Augustine '
          'recounts in his Confessions, she prayed for years for his conversion, followed him to Milan, and died at '
          'Ostia soon after his baptism. She is patron of mothers and of those praying for wayward children.'},
 {'day': 28,
  'key': 's_augustine',
  'month': 8,
  'name': 'St. Augustine of Hippo',
  'rank': 'saint',
  'text': 'Augustine (354–430), born at Thagaste in Roman North Africa, was a teacher of rhetoric who, after years '
          'with the Manichaeans and Neoplatonists, was baptized by St. Ambrose at Milan in 387. As bishop of Hippo he '
          'wrote the Confessions, The City of God and works on the Trinity, grace and the Church that shaped Western '
          'theology more than any other writer after the apostles. He is a Doctor of the Church in the West, and the '
          "Orthodox Church also commemorates him, often as 'Blessed Augustine'."},
 {'day': 29,
  'key': 's_beheading_of_john_the_baptist',
  'month': 8,
  'name': 'Beheading of St. John the Baptist',
  'rank': 'saint',
  'text': 'This day commemorates the death of John the Baptist, the forerunner of Christ, who was imprisoned and '
          'beheaded by Herod Antipas after condemning his marriage to Herodias, as told in the Gospels of Mark and '
          'Matthew. The date is traditionally linked to the dedication of a church at Sebaste in Samaria that was '
          'said to hold his relics. In the Roman Calendar it is called the Passion of St. John the Baptist.'},
 {'day': 3,
  'key': 's_gregory_the_great',
  'month': 9,
  'name': 'St. Gregory the Great',
  'rank': 'saint',
  'text': 'Gregory (c. 540–604), a Roman prefect turned monk, became Pope in 590 and governed Rome through plague, '
          'famine and Lombard invasion. He sent Augustine of Canterbury to evangelise the English, wrote the '
          "Pastoral Rule and the Dialogues, and gave his name to Gregorian chant. Called 'the Dialogist' in the "
          'East, he is a Doctor of the Church; 3 September is the day of his consecration as Pope.'},
 {'day': 5,
  'key': 's_teresa_of_calcutta',
  'month': 9,
  'name': 'St. Teresa of Calcutta',
  'rank': 'saint',
  'text': 'Anjezë Gonxhe Bojaxhiu (1910–1997), born in Skopje, was a Loreto Sister teaching in Calcutta when she '
          "felt called to serve 'the poorest of the poor'. In 1950 she founded the Missionaries of Charity, who care "
          'for the dying, abandoned children and people with leprosy around the world, and she received the Nobel '
          'Peace Prize in 1979. Canonised in 2016, she was added to the General Roman Calendar in 2025 on the '
          'anniversary of her death.'},
 {'day': 13,
  'key': 's_john_chrysostom',
  'month': 9,
  'name': 'St. John Chrysostom',
  'rank': 'saint',
  'text': 'John (c. 347–407), a priest of Antioch, became archbishop of Constantinople in 398 and was famed for '
          "preaching that earned him the name Chrysostom, 'golden-mouthed'. His criticism of the court and the "
          'wealthy led to two exiles, and he died on the road in Pontus. His homilies on Scripture are among the '
          'most read works of the Church Fathers; the Divine Liturgy most used in the Byzantine rite bears his name, '
          'and he is a Doctor of the Church.'},
 {'day': 16,
  'key': 's_cornelius_and_cyprian',
  'month': 9,
  'name': 'Sts Cornelius and Cyprian',
  'rank': 'saint',
  'text': 'Cornelius, bishop of Rome (251–253), and Cyprian, bishop of Carthage (c. 248–258), worked together in the '
          'dispute over how to readmit Christians who had lapsed during the persecution of Decius. Cornelius died in '
          "exile and Cyprian was beheaded at Carthage in 258; Cyprian's treatise On the Unity of the Church was much "
          'read. Both are named in the Roman Canon of the Mass.'},
 {'day': 17,
  'key': 's_hildegard_of_bingen',
  'month': 9,
  'name': 'St. Hildegard of Bingen',
  'rank': 'saint',
  'text': 'Hildegard (1098–1179) was a German Benedictine abbess who founded convents at Rupertsberg near Bingen and '
          'Eibingen. She recorded her visions in Scivias, composed liturgical music and a sung morality play, wrote '
          'on medicine and natural science, and corresponded with popes and emperors. Pope Benedict XVI declared her '
          'a Doctor of the Church in 2012, and her optional memorial was added to the General Roman Calendar in '
          '2021.'},
 {'day': 20,
  'key': 's_andrew_kim_and_companions',
  'month': 9,
  'name': 'Sts Andrew Kim Tae-gon, Paul Chong Ha-sang and Companions',
  'rank': 'saint',
  'text': 'The Korean Church began in the late eighteenth century through lay people who studied Christian books '
          'from China. During the persecutions of 1839–1867 thousands died; the 103 canonised in 1984 include Andrew '
          'Kim Tae-gon, the first Korean priest, beheaded in 1846, and the lay apostle Paul Chong Ha-sang. They are '
          'honored together as the Korean Martyrs.'},
 {'day': 21,
  'key': 's_matthew',
  'month': 9,
  'name': 'St. Matthew',
  'rank': 'major',
  'text': 'Matthew, also called Levi, was a tax collector at Capernaum whom Jesus called to be one of the Twelve '
          'Apostles. The first Gospel is traditionally attributed to him and was long considered to have been '
          'written for Jewish Christians. Traditions about his later preaching and martyrdom point to Ethiopia, '
          'Persia or other lands; his symbol as Evangelist is a winged man.'},
 {'day': 23,
  'key': 's_pio_of_pietrelcina',
  'month': 9,
  'name': 'St. Pius of Pietrelcina (Padre Pio)',
  'rank': 'saint',
  'text': 'Francesco Forgione (1887–1968), known as Padre Pio, was a Capuchin friar of southern Italy who lived for '
          'fifty years at San Giovanni Rotondo. He bore the stigmata, spent long hours hearing confessions and '
          'founded a large hospital, the Home for the Relief of Suffering. Canonised in 2002, he is one of the most '
          'popular saints of modern Italy.'},
 {'day': 26,
  'key': 's_cosmas_and_damian',
  'month': 9,
  'name': 'Sts Cosmas and Damian',
  'rank': 'saint',
  'text': 'Cosmas and Damian were, by tradition, twin brothers and physicians from Arabia who practiced in Syria and '
          'Cilicia and treated the sick without payment, so the East calls them the Holy Unmercenaries. They were '
          'martyred probably under Diocletian, and their cult spread from Cyrrhus in Syria across the Christian '
          'world. They are patrons of physicians, surgeons and pharmacists and are named in the Roman Canon of the '
          'Mass.'},
 {'day': 27,
  'key': 's_vincent_de_paul',
  'month': 9,
  'name': 'St. Vincent de Paul',
  'rank': 'saint',
  'text': 'Vincent de Paul (1581–1660), a French priest of peasant origins, devoted his life to the poor, the sick, '
          'galley slaves and abandoned children. He founded the Congregation of the Mission (Vincentians) and, with '
          'St. Louise de Marillac, the Daughters of Charity, who worked outside the cloister among the poor. He is '
          'patron of charitable societies, and the Society of St. Vincent de Paul, founded in 1833, bears his name.'},
 {'day': 29,
  'key': 's_michael_archangel',
  'month': 9,
  'name': 'St. Michael the Archangel',
  'rank': 'major',
  'text': "Michael, whose Hebrew name means 'Who is like God?', appears in the Books of Daniel and Revelation and in "
          'the Letter of Jude as the leader of the angels against the forces of evil. He is honored in Judaism, '
          'Christianity and Islam, and Christians invoke him as protector of the Church and of the dying. He is '
          'usually shown in armour with a sword or spear, standing over a dragon or Satan.'},
 {'day': 30,
  'key': 's_jerome',
  'month': 9,
  'name': 'St. Jerome',
  'rank': 'saint',
  'text': 'Jerome (c. 347–420), born at Stridon in Dalmatia, was a scholar who served as secretary to Pope Damasus '
          'and spent his last decades in a monastery at Bethlehem. His Latin translation of the Bible from the '
          'Hebrew and Greek, the Vulgate, became the standard Bible of the Western Church for more than a thousand '
          'years. He is a Doctor of the Church and patron of translators, and he is honored in the East as well.'},
 {'day': 1,
  'key': 's_therese_of_lisieux',
  'month': 10,
  'name': 'St. Thérèse of the Child Jesus',
  'rank': 'saint',
  'text': 'Thérèse Martin (1873–1897) entered the Carmel of Lisieux in Normandy at fifteen and died of tuberculosis '
          "at twenty-four. Her autobiography, Story of a Soul, describing her 'little way' of trust and love in "
          'ordinary things, became one of the most widely read spiritual books of the twentieth century. She is a '
          "Doctor of the Church, patron of missions and co-patron of France; she is often called the 'Little "
          "Flower'."},
 {'day': 2,
  'key': 's_guardian_angels',
  'month': 10,
  'name': 'Holy Guardian Angels',
  'rank': 'saint',
  'text': 'This memorial honors the angels whom, according to Christian belief rooted in Scripture (e.g. Matthew '
          '18:10), God gives to guard and guide each person. Devotion to guardian angels grew in the late Middle '
          'Ages and was promoted by the Franciscans and others; Pope Clement X fixed the feast for the whole Latin '
          "Church on 2 October in 1670. Children often learn the prayer 'Angel of God, my guardian dear'."},
 {'day': 4,
  'key': 's_francis_of_assisi',
  'month': 10,
  'name': 'St. Francis of Assisi',
  'rank': 'saint',
  'text': 'Francis (c. 1181–1226), son of a cloth merchant of Assisi, renounced his inheritance to live in radical '
          'poverty and preach the Gospel, founding the Friars Minor (Franciscans) and, with St. Clare, the Poor '
          'Clares. He received the stigmata in 1224 and wrote the Canticle of the Creatures. He is patron of Italy '
          'and of ecology, and animals are blessed on or near his day.'},
 {'day': 5,
  'key': 's_faustina_kowalska',
  'month': 10,
  'name': 'St. Faustina Kowalska',
  'rank': 'saint',
  'text': 'Helena (Faustina) Kowalska (1905–1938) was a Polish nun of the Congregation of Our Lady of Mercy who '
          "recorded in her Diary visions of Jesus calling for trust in his Divine Mercy. The image 'Jesus, I trust "
          "in you' and the Chaplet of Divine Mercy spread worldwide from her revelations. She was canonised in 2000, "
          'when Divine Mercy Sunday was established, and added to the General Roman Calendar in 2020.'},
 {'day': 9,
  'key': 's_john_henry_newman',
  'month': 10,
  'name': 'St. John Henry Newman',
  'rank': 'saint',
  'text': 'John Henry Newman (1801–1890) was an Anglican priest and Oxford scholar, a leader of the Oxford Movement, '
          'who was received into the Catholic Church on 9 October 1845. He founded the Birmingham Oratory, wrote the '
          'Apologia pro Vita Sua, The Idea of a University and The Dream of Gerontius, and was made a cardinal in '
          '1879. Canonised in 2019, he was declared a Doctor of the Church in 2025 and added to the General Roman '
          'Calendar in 2026.'},
 {'day': 15,
  'key': 's_teresa_of_avila',
  'month': 10,
  'name': 'St. Teresa of Ávila',
  'rank': 'saint',
  'text': 'Teresa of Jesus (1515–1582), a Carmelite nun of Ávila in Spain, reformed her order by founding convents '
          'of Discalced Carmelites and, with St. John of the Cross, extended the reform to friars. Her writings, '
          'including her Life, The Way of Perfection and The Interior Castle, are classics of mystical prayer. In '
          '1970 she became the first woman declared a Doctor of the Church.'},
 {'day': 17,
  'key': 's_ignatius_of_antioch',
  'month': 10,
  'name': 'St. Ignatius of Antioch',
  'rank': 'saint',
  'text': 'Ignatius (died c. 107–110) was an early bishop of Antioch who was taken under guard to Rome to be thrown '
          'to the beasts. On the journey he wrote seven letters to churches, which stress unity around the bishop '
          "and the reality of Christ's flesh in the Eucharist, and contain the earliest known use of the phrase "
          "'Catholic Church'. He is honored as an Apostolic Father by Churches of East and West and is called "
          "Theophoros, 'God-bearer'."},
 {'day': 18,
  'key': 's_luke',
  'month': 10,
  'name': 'St. Luke',
  'rank': 'major',
  'text': "Luke, described by St. Paul as 'the beloved physician', was a companion of Paul on his journeys and is the "
          'traditional author of the Gospel of Luke and the Acts of the Apostles. His Gospel gives the fullest '
          'account of the infancy of Jesus and many of the best-known parables. Tradition holds that he painted the '
          'first icon of the Virgin Mary; his symbol is the ox, and he is patron of physicians and artists.'},
 {'day': 22,
  'key': 's_john_paul_ii',
  'month': 10,
  'name': 'St. John Paul II',
  'rank': 'saint',
  'text': 'Karol Wojtyła (1920–2005), archbishop of Kraków, was elected Pope in 1978, the first non-Italian pope in '
          'over four centuries. During one of the longest pontificates he made more than a hundred journeys abroad, '
          'supported the Solidarity movement in Poland and founded World Youth Days. He was canonised in 2014; his '
          'memorial falls on the anniversary of his inauguration as Pope in 1978.'},
 {'day': 28,
  'key': 's_simon_and_jude',
  'month': 10,
  'name': 'Sts Simon and Jude',
  'rank': 'major',
  'text': "Simon, called the Zealot, and Jude (Thaddaeus), called in Luke 'Judas son of James', were two of the "
          'Twelve Apostles about whom the New Testament says little. Western tradition holds that they preached '
          'together in Persia and were martyred there, which is why they share one day in the Latin calendar. Jude '
          'is traditionally linked with the Letter of Jude and is popularly invoked as patron of desperate causes.'},
 {'day': 3,
  'key': 's_martin_de_porres',
  'month': 11,
  'name': 'St. Martin de Porres',
  'rank': 'saint',
  'text': 'Martin de Porres (1579–1639), born in Lima to a Spanish nobleman and a freed woman of African descent, '
          'became a Dominican lay brother. He worked as barber, infirmarian and almoner, caring for the sick and '
          'poor of every race and founding an orphanage. Canonised in 1962, he is patron of social justice and of '
          'people of mixed race.'},
 {'day': 4,
  'key': 's_charles_borromeo',
  'month': 11,
  'name': 'St. Charles Borromeo',
  'rank': 'saint',
  'text': 'Charles Borromeo (1538–1584), nephew of Pope Pius IV, was a cardinal and archbishop of Milan who helped '
          'conclude the Council of Trent and put its reforms into practice. He founded seminaries, visited every '
          'parish of his huge diocese and personally cared for the sick during the plague of 1576. He became a model '
          'of the reforming bishop.'},
 {'day': 10,
  'key': 's_leo_the_great',
  'month': 11,
  'name': 'St. Leo the Great',
  'rank': 'saint',
  'text': 'Leo I (c. 400–461) was Pope from 440. His Tome to Flavian, explaining that Christ is one person in two '
          'natures, was acclaimed at the Council of Chalcedon in 451 and became a cornerstone of Christological '
          'teaching in the Churches that accept that council. Tradition holds that he met Attila the Hun in 452 and '
          'persuaded him to withdraw from Italy, and later limited the sack of Rome by the Vandals. He is a Doctor '
          'of the Church.'},
 {'day': 11,
  'key': 's_martin_of_tours',
  'month': 11,
  'name': 'St. Martin of Tours',
  'rank': 'saint',
  'text': 'Martin (c. 316–397), born in Pannonia, served in the Roman army; tradition holds that at Amiens he cut '
          'his cloak in half to clothe a beggar and then saw Christ in a dream wearing it. Leaving the army, he '
          'founded one of the first monasteries in Gaul at Ligugé and became bishop of Tours. One of the first '
          'non-martyrs venerated as a saint, he is patron of France and of soldiers, and his day, Martinmas, is '
          'marked with lantern processions.'},
 {'day': 12,
  'key': 's_josaphat',
  'month': 11,
  'name': 'St. Josaphat',
  'rank': 'saint',
  'text': 'Josaphat Kuntsevych (c. 1580–1623) was a Ruthenian monk of the Basilian order and archeparch of Polotsk '
          'in the Ukrainian Greek Catholic Church, which had entered into union with Rome at Brest in 1596. He '
          'worked for church unity and was killed by opponents of the union at Vitebsk. Canonised in 1867, he is '
          'often described as the first Eastern Catholic saint formally canonised by Rome.'},
 {'day': 15,
  'key': 's_albert_the_great',
  'month': 11,
  'name': 'St. Albert the Great',
  'rank': 'saint',
  'text': 'Albert (c. 1200–1280), a German Dominican friar and bishop of Regensburg, taught at Paris and Cologne, '
          'where St. Thomas Aquinas was his student. He wrote on theology, philosophy, astronomy, botany, zoology and '
          'mineralogy and helped bring Aristotle into Christian thought. A Doctor of the Church called the Universal '
          'Doctor, he is patron of natural scientists.'},
 {'day': 17,
  'key': 's_elizabeth_of_hungary',
  'month': 11,
  'name': 'St. Elizabeth of Hungary',
  'rank': 'saint',
  'text': 'Elizabeth (1207–1231), daughter of King Andrew II of Hungary, married Louis IV, Landgrave of Thuringia, '
          'and used her wealth to feed the hungry and build a hospital at the foot of the Wartburg. Widowed at '
          'twenty, she became a Franciscan tertiary and spent her remaining years serving the sick at Marburg. '
          'Tradition holds that bread she carried to the poor turned into roses.'},
 {'day': 22,
  'key': 's_cecilia',
  'month': 11,
  'name': 'St. Cecilia',
  'rank': 'saint',
  'text': 'Cecilia was a Roman virgin martyr, probably of the third century, whose church in Trastevere stands on '
          'the traditional site of her house. Her legendary Acts say that she sang to God in her heart at her '
          'wedding, which made her patron of musicians and church music. She is named in the Roman Canon of the '
          'Mass.'},
 {'day': 24,
  'key': 's_andrew_dung_lac_and_companions',
  'month': 11,
  'name': 'Sts Andrew Dung-Lac and Companions',
  'rank': 'saint',
  'text': 'Andrew Dung-Lac (1795–1839), a Vietnamese diocesan priest, is the representative of 117 martyrs, among '
          'them Vietnamese priests and lay people and Spanish and French missionaries, who were killed in Vietnam '
          'between 1745 and 1862. They were canonised together in 1988 as the Vietnamese Martyrs. Historians '
          'estimate that tens of thousands of Vietnamese Christians died for their faith in those persecutions.'},
 {'day': 25,
  'key': 's_catherine_of_alexandria',
  'month': 11,
  'name': 'St. Catherine of Alexandria',
  'rank': 'saint',
  'text': 'Catherine was, by tradition, a learned young woman of Alexandria who confounded pagan philosophers in '
          'debate and was martyred in the early fourth century after being condemned to be broken on a spiked wheel. '
          'Her relics are venerated at the Monastery of St. Catherine at Mount Sinai. She is called Great-martyr in '
          'the East and was one of the most popular saints of medieval Europe, patron of philosophers, students and '
          'wheelwrights.'},
 {'day': 30,
  'key': 's_andrew',
  'month': 11,
  'name': 'St. Andrew',
  'rank': 'major',
  'text': 'Andrew, a fisherman of Bethsaida and brother of Simon Peter, was first a disciple of John the Baptist and '
          "is called in the East the Protokletos, the 'First-called' of the apostles. Tradition holds that he "
          'preached around the Black Sea and in Greece and was crucified at Patras, on an X-shaped cross in later '
          'tradition. The Ecumenical Patriarchate of Constantinople regards him as its founder, and he is patron of '
          'Scotland, Russia, Ukraine and Romania.'},
 {'day': 3,
  'key': 's_francis_xavier',
  'month': 12,
  'name': 'St. Francis Xavier',
  'rank': 'saint',
  'text': 'Francis Xavier (1506–1552), a Navarrese nobleman, was one of the first companions of St. Ignatius of '
          'Loyola and a founding member of the Jesuits. Sent to Asia in 1541, he preached in India, the Malay '
          'Archipelago and Japan, and died on an island off China while trying to enter the country. His body lies '
          'in Old Goa; he is patron of missions.'},
 {'day': 4,
  'key': 's_john_damascene',
  'month': 12,
  'name': 'St. John Damascene',
  'rank': 'saint',
  'text': 'John of Damascus (c. 675–749), from a Christian Arab family that served the caliphs, became a monk at the '
          'Lavra of St. Sabbas near Jerusalem. He defended the veneration of icons against the iconoclasts and summed '
          'up Greek patristic teaching in The Fount of Knowledge. His hymns are sung in the Byzantine liturgy, and '
          'he is a Doctor of the Church.'},
 {'day': 6,
  'key': 's_nicholas',
  'month': 12,
  'name': 'St. Nicholas',
  'rank': 'saint',
  'text': 'Nicholas was a fourth-century bishop of Myra in Lycia (now Demre, Turkey), remembered as a defender of '
          'the faith and of the wrongly condemned. Tradition holds that he secretly gave dowries to three poor '
          'girls, which gave rise to his role as a bringer of gifts and to the figure of Santa Claus. His relics '
          'were taken to Bari in 1087; he is patron of children, sailors and Russia, and is called the '
          'Wonderworker.'},
 {'day': 7,
  'key': 's_ambrose',
  'month': 12,
  'name': 'St. Ambrose',
  'rank': 'saint',
  'text': 'Ambrose (c. 339–397), the Roman governor at Milan, was acclaimed bishop of the city by the people in 374 '
          'while still unbaptised. He defended Nicene orthodoxy, resisted imperial pressure, introduced '
          'congregational hymn singing to the West and baptized St. Augustine in 387. He is one of the four original '
          'Latin Doctors of the Church and gives his name to the Ambrosian Rite of Milan; 7 December is the day of '
          'his episcopal ordination.'},
 {'day': 9,
  'key': 's_juan_diego',
  'month': 12,
  'name': 'St. Juan Diego Cuauhtlatoatzin',
  'rank': 'saint',
  'text': 'Juan Diego Cuauhtlatoatzin (1474–1548) was an Indigenous Nahua man of central Mexico who, according to '
          'tradition, saw the Virgin Mary on the hill of Tepeyac in December 1531. His cloak, the tilma bearing the '
          'image of Our Lady of Guadalupe, is venerated in her basilica in Mexico City. Canonised in 2002, he was '
          'the first Indigenous saint of the Americas.'},
 {'day': 13,
  'key': 's_lucy',
  'month': 12,
  'name': 'St. Lucy',
  'rank': 'saint',
  'text': 'Lucy was a virgin martyr of Syracuse in Sicily, put to death in the persecution of Diocletian around 304. '
          'Her name comes from the Latin for light, and she is patron of the blind and of people with eye trouble. '
          'She is named in the Roman Canon of the Mass, and in Scandinavia her day is celebrated with processions '
          'led by a girl wearing a crown of candles.'},
 {'day': 14,
  'key': 's_john_of_the_cross',
  'month': 12,
  'name': 'St. John of the Cross',
  'rank': 'saint',
  'text': 'John of the Cross (1542–1591), a Spanish Carmelite friar and priest, worked with St. Teresa of Ávila to '
          'reform the Carmelites and was imprisoned by opponents of the reform in Toledo, where he began his poetry. '
          "His poems and commentaries, such as The Dark Night and The Spiritual Canticle, describe the soul's "
          'journey to union with God. He is a Doctor of the Church and is counted among the great poets of the '
          'Spanish language.'},
 {'day': 26,
  'key': 's_stephen',
  'month': 12,
  'name': 'St. Stephen',
  'rank': 'major',
  'text': 'Stephen was one of the seven deacons chosen by the apostles in Jerusalem to serve the community, as told '
          'in the Acts of the Apostles. Accused of blasphemy, he was stoned to death after a speech before the '
          'Sanhedrin, praying for his killers, while the young Saul (later St. Paul) looked on. He is honored as the '
          'Protomartyr, the first Christian martyr, and as an archdeacon.'},
 {'day': 27,
  'key': 's_john_apostle',
  'month': 12,
  'name': 'St. John the Apostle',
  'rank': 'major',
  'text': 'John, son of Zebedee and brother of James, was one of the Twelve and is traditionally identified with the '
          "'disciple whom Jesus loved', who stood by the cross and was entrusted with the care of Mary. The Gospel, "
          'three Letters and the Book of Revelation are attributed to him. Tradition holds that he lived at Ephesus '
          'and died there in old age; the East calls him the Theologian, and his symbol is the eagle.'},
 {'day': 28,
  'key': 's_holy_innocents',
  'month': 12,
  'name': 'Holy Innocents',
  'rank': 'major',
  'text': 'The Holy Innocents are the children of Bethlehem whom, according to the Gospel of Matthew, King Herod '
          'ordered to be killed in his attempt to destroy the newborn Jesus. Christians have honored them since '
          'early times as the first martyrs for Christ, who died in his place. Their day falls in the season of '
          'Christmas, and in some countries it is a day of prayer for children.'},
 {'day': 29,
  'key': 's_thomas_becket',
  'month': 12,
  'name': 'St. Thomas Becket',
  'rank': 'saint',
  'text': 'Thomas Becket (c. 1119–1170) was chancellor and friend of King Henry II of England before becoming '
          'archbishop of Canterbury in 1162. He then defended the rights of the Church against the king, went into '
          'exile, and on his return was murdered by four knights in Canterbury Cathedral. Canonised in 1173, he '
          'became one of the most venerated saints of medieval Europe, and his shrine was the goal of the pilgrims '
          "in Chaucer's Canterbury Tales."}]

# Added for Sky Dołt'ol.
EXTRA = [
    {"key": "our_lady_of_the_snows", "name": "Our Lady of the Snows (Dedication of St. Mary Major)", "month": 8,
     "day": 5, "rank": "patronal",
     "text": "The dedication of the Basilica of St. Mary Major in Rome, called Our Lady of the Snows from the story "
             "of a summer snowfall that marked out its site. In the Roman calendar it is an optional memorial. At "
             "Nulato it is the patronal feast: in 1950 the mission was renamed \"Mission of Our Lady of the "
             "Snows\", and the day, at the end of the fishing season, became a great gathering of Upper and Lower "
             "Koyukon.",
     "src": "Loyens 1966, pp. 173-175; Roman Missal (2002), 5 August"},
    {"key": "our_lady_of_guadalupe", "name": "Our Lady of Guadalupe", "month": 12, "day": 12, "rank": "us_feast",
     "text": "The appearances of the Virgin Mary to St. Juan Diego at Tepeyac, near Mexico City, in December 1531. "
             "Patroness of the Americas; a feast in the dioceses of the United States, an optional memorial in the "
             "general Roman calendar.",
     "src": "USCCB, Liturgical Calendar for the Dioceses of the United States of America"},
]
