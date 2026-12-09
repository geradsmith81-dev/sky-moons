# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Short summaries of the seasons, feasts, fasts and commemorations of the Episcopal Church year, for the pop-ups.

The summaries are written for this app, in its own words, from general knowledge of the people and feasts named
in the Book of Common Prayer (1979) and Lesser Feasts and Fasts 2024. They are not the biographies printed in
Lesser Feasts and Fasts, and they quote nothing from it. They give one or two facts for orientation only; for the
collects, readings and the Church's own biographies, see the books. Names are matched exactly as episcopal.py and
episcopal_data.py give them.
"""
from __future__ import annotations

import re

CREDIT = ("Summary written for this app from general sources; see Lesser Feasts and Fasts 2024 and the Book of "
          "Common Prayer (1979) for the Church's own texts.")

SEASONS = {
    "Advent": "The four weeks before Christmas, from the fourth Sunday before Christmas Day. A season of preparation "
              "and hope: the Church waits for the birth of Christ and for his coming again. Customary color blue "
              "(or violet).",
    "Christmas": "The twelve days from Christmas Day (25 December) to the eve of the Epiphany (5 January), "
                 "celebrating the birth of Jesus. Color white.",
    "Epiphany": "The feast of the Epiphany (6 January): the showing of Christ to the nations, remembered in the "
                "visit of the Magi.",
    "Season after the Epiphany": "The Sundays from the Baptism of Our Lord to Ash Wednesday, a season about the "
                                 "making known of Christ in his ministry. It ends with the Transfiguration "
                                 "readings on the Last Sunday after the Epiphany. Color green.",
    "Lent": "The forty days (not counting Sundays) from Ash Wednesday to Easter, a season of fasting, prayer, "
            "self-examination and preparation for baptism and for Easter. Color violet, or unbleached linen.",
    "Holy Week": "The last week of Lent, from Palm Sunday to Holy Saturday: Christ's entry into Jerusalem, the "
                 "Last Supper, the crucifixion and his rest in the tomb.",
    "Easter": "The Great Fifty Days from Easter Day to the Day of Pentecost, the Church's oldest and chief "
              "season, celebrating the resurrection. Color white.",
    "Pentecost": "The Day of Pentecost, fifty days after Easter: the gift of the Holy Spirit to the apostles, often "
                 "called the birthday of the Church. Color red.",
    "Season after Pentecost": "The long 'ordinary time' from Trinity Sunday to Advent, whose Sundays are numbered "
                              "as Propers. Its readings follow the teaching and work of Christ and the life of the "
                              "Church. Color green.",
}

MOVABLE = {
    "Easter Day: The Sunday of the Resurrection": "The feast of the resurrection of Jesus Christ, the chief feast "
        "of the Christian year: the first Sunday after the full moon on or after 21 March.",
    "Easter Day": "The feast of the resurrection of Jesus Christ, the chief feast of the Christian year.",
    "Ascension Day": "The fortieth day of Easter (a Thursday), celebrating Christ's ascension into heaven.",
    "The Day of Pentecost": "The fiftieth day of Easter: the coming of the Holy Spirit upon the apostles in "
        "Jerusalem (Acts 2). A day for baptism.",
    "Trinity Sunday": "The Sunday after Pentecost, honoring God as Father, Son and Holy Spirit.",
    "Ash Wednesday": "The first day of Lent, a fast. Ashes may be put on the forehead as a sign of mortality and "
        "repentance.",
    "Good Friday": "The Friday before Easter, a fast day remembering the crucifixion and death of Jesus.",
    "Maundy Thursday": "The Thursday before Easter, remembering the Last Supper and Jesus washing the disciples' "
        "feet. 'Maundy' comes from the Latin word for his new commandment, to love one another.",
    "Holy Saturday": "The day of Christ's rest in the tomb. No Eucharist is celebrated; the Great Vigil of Easter "
        "may begin after sunset.",
    "The Sunday of the Passion: Palm Sunday": "The Sunday before Easter: Christ's entry into Jerusalem, with palms, "
        "and the reading of the Passion.",
    "Thanksgiving Day": "The fourth Thursday of November in the United States, kept in the Prayer Book as a day of "
        "thanksgiving for the fruits of the earth and of human labor.",
    "The Last Sunday after Pentecost: Christ the King (Proper 29)": "The last Sunday of the church year, "
        "celebrating the reign of Christ, before Advent begins.",
    "The First Sunday after the Epiphany: The Baptism of Our Lord": "The Sunday after the Epiphany, remembering "
        "Jesus' baptism by John in the Jordan. A day for baptism.",
    "The Last Sunday after the Epiphany": "The Sunday before Ash Wednesday, when the readings tell of the "
        "Transfiguration of Christ.",
}

DEVOTIONS = {
    "Ember Day": "Ember Days are the Wednesday, Friday and Saturday after the First Sunday in Lent, the Day of "
                 "Pentecost, Holy Cross Day and Saint Lucy's Day: days of prayer for those to be ordained and for "
                 "the ministry of the Church.",
    "Rogation Day": "Rogation Days are the Monday, Tuesday and Wednesday before Ascension Day: days of prayer for "
                    "the crops, for the right use of creation, and for human work.",
    "Friday: a day of special devotion": "The Prayer Book keeps the Fridays of the year (outside the Christmas and "
                                         "Easter seasons) as days of special devotion, remembering the "
                                         "crucifixion, by self-denial.",
    "Weekday of Lent": "The weekdays of Lent are days of special devotion, kept by self-denial.",
}

# Fixed feasts and commemorations, by their names in episcopal_data.CALENDAR.
FIXED = {
    # ---- January
    "The Holy Name of Our Lord Jesus Christ": "The eighth day of Christmas, when the child was circumcised and "
        "named Jesus (Luke 2:21).",
    "Elizabeth Ann Seton, Vowed Religious and Educator, 1821": "Widow and convert who founded the Sisters of "
        "Charity in Maryland and the first Catholic parish school in the United States; the first American-born "
        "Roman Catholic saint.",
    "Sarah, Theodora, and Syncletica of Egypt, Desert Mothers, fourth–fifth century": "Women ascetics of the "
        "Egyptian desert whose sayings were kept with those of the Desert Fathers.",
    "The Epiphany of Our Lord Jesus Christ": "A Principal Feast: the manifestation of Christ to the Gentiles in "
        "the coming of the Magi.",
    "Harriet Bedell, Deaconess and Missionary, 1969": "Episcopal deaconess who served the Cheyenne in Oklahoma, "
        "the Athabascan people of Stevens Village and the Yukon in Alaska, and the Miccosukee and Seminole in "
        "Florida.",
    "Julia Chester Emery, Lay Leader and Missionary, 1922": "Secretary of the Woman's Auxiliary to the Board of "
        "Missions for forty years; she helped begin the United Thank Offering.",
    "William Laud, Archbishop of Canterbury, 1645": "Archbishop under Charles I who defended the Prayer Book and "
        "the ordered beauty of worship; he was executed by Parliament.",
    "Aelred of Rievaulx, Monastic and Theologian, 1167": "Cistercian abbot of Rievaulx in Yorkshire, author of "
        "'Spiritual Friendship'.",
    "Hilary of Poitiers, Bishop, 367": "Bishop in Gaul who defended the divinity of Christ against Arianism and "
        "was exiled for it.",
    "Richard Meux Benson, Priest, and Charles Gore, Bishop, 1915 and 1932": "Benson founded the Society of Saint "
        "John the Evangelist (the Cowley Fathers); Gore, a theologian and bishop, founded the Community of the "
        "Resurrection.",
    "Antony of Egypt, Monastic, 356": "Hermit of the Egyptian desert, often called the father of Christian "
        "monasticism.",
    "The Confession of Saint Peter the Apostle": "Peter's confession that Jesus is the Messiah, the Son of the "
        "living God (Matthew 16). It begins the Week of Prayer for Christian Unity.",
    "Wulfstan of Worcester, Bishop, 1095": "The last Anglo-Saxon bishop to keep his see after the Norman "
        "Conquest; he preached against the slave trade from Bristol.",
    "Fabian, Bishop and Martyr, 250": "Bishop of Rome, martyred in the persecution under the emperor Decius.",
    "Agnes and Cecilia of Rome, Martyrs, 304 and c. 230": "Two young Roman women martyred for their faith; "
        "Cecilia is remembered as patron of music.",
    "Vincent of Saragossa, Deacon and Martyr, 304": "Deacon in Spain, martyred under Diocletian; the first "
        "martyr of Spain.",
    "Phillips Brooks, Bishop, 1893": "Rector of Trinity Church, Boston, a great preacher, Bishop of "
        "Massachusetts, and author of 'O little town of Bethlehem'.",
    "Florence Li Tim-Oi, Priest, 1992": "Ordained in Hong Kong in 1944, during the war, the first woman priest "
        "of the Anglican Communion.",
    "The Conversion of Saint Paul the Apostle": "The turning of Saul of Tarsus to Christ on the road to Damascus "
        "(Acts 9). It ends the Week of Prayer for Christian Unity.",
    "Timothy and Titus, Companions of Saint Paul": "Paul's co-workers and the leaders of the churches at Ephesus "
        "and Crete, to whom the Pastoral Letters are addressed.",
    "John Chrysostom, Bishop and Theologian, 407": "Archbishop of Constantinople, called 'golden-mouthed' for "
        "his preaching; he died in exile.",
    "Thomas Aquinas, Friar and Theologian, 1274": "Dominican friar whose 'Summa Theologiae' joined faith and "
        "reason; author of eucharistic hymns.",
    "Lili‘uokalani of Hawai‘i": "The last reigning monarch of the Kingdom of Hawai'i, deposed in 1893; an "
        "Episcopalian, composer of 'Aloha 'Oe' and of hymns. Authorized for trial use.",
    "Marcella of Rome, Monastic and Scholar, 410": "Roman widow who made her house a center of prayer and study "
        "of Scripture, and a friend and correspondent of Jerome.",
    # ---- February
    "Brigid of Kildare, Monastic, c. 523": "Abbess of a double monastery at Kildare, one of the patron saints of "
        "Ireland, remembered for her hospitality.",
    "The Presentation of Our Lord Jesus Christ in the Temple": "Forty days after Christmas: Mary and Joseph "
        "bring the child to the Temple, where Simeon and Anna greet him (Luke 2). Also called Candlemas.",
    "Anskar, Bishop and Missionary, 865": "Missionary to Denmark and Sweden and Archbishop of Hamburg, called the "
        "apostle of the North.",
    "Manche Masemola, Martyr, 1928": "A young South African woman preparing for baptism, killed by her parents "
        "for her faith.",
    "Agatha of Sicily, Martyr, c. 251": "Young Christian woman of Catania martyred in the persecution under "
        "Decius.",
    "The Martyrs of Japan, 1597": "Twenty-six Christians, Japanese and European, crucified at Nagasaki; many "
        "more died in the persecutions that followed.",
    "Bakhita (Josephine Margaret Bakhita), Monastic, 1947": "Born in Sudan and sold into slavery as a child, she "
        "won her freedom in Italy and became a Canossian sister.",
    "Scholastica, Monastic, 543": "Sister of Benedict of Nursia and head of a community of nuns near Monte "
        "Cassino.",
    "The Consecration of Barbara Clementine Harris, First Woman Bishop in the Anglican Communion, 1989": "Barbara "
        "Harris, an African American priest and activist, became suffragan bishop of Massachusetts, the first "
        "woman bishop in the Anglican Communion.",
    "Theodora, Empress, c. 867": "Byzantine empress who, as regent, ended iconoclasm and restored the icons in "
        "843.",
    "Absalom Jones, Priest, 1818": "Born enslaved, he founded the African Episcopal Church of St. Thomas in "
        "Philadelphia and was the first African American priest of the Episcopal Church.",
    "Cyril and Methodius, Missionaries, 869 and 885": "Brothers from Thessalonica who took the Gospel to the "
        "Slavs and devised an alphabet for their language.",
    "Thomas Bray, Priest and Missionary, 1730": "Founder of the Society for Promoting Christian Knowledge and the "
        "Society for the Propagation of the Gospel, and of parish libraries in the American colonies.",
    "Janani Luwum, Archbishop and Martyr, 1977": "Archbishop of Uganda, killed under Idi Amin after protesting "
        "against the regime's violence.",
    "Martin Luther, Pastor and Reformer, 1546": "German monk and professor whose call for reform began the "
        "Protestant Reformation; translator of the Bible into German and writer of hymns.",
    "Agnes Tsao Kou Ying, Agatha Lin Zhao, and Lucy Yi Zhenmei, Catechists and Martyrs, 1856, 1858, and 1862":
        "Three Chinese women who taught the faith in southwest China and were put to death for it.",
    "Frederick Douglass, Social Reformer, 1895": "Escaped from slavery to become a leading abolitionist, writer "
        "and orator, and a champion of women's rights.",
    "Margaret of Cortona, Monastic, 1297": "After the death of her companion she became a Franciscan penitent "
        "and served the poor and sick of Cortona.",
    "Polycarp of Smyrna, Bishop and Martyr, 156": "Bishop of Smyrna, a link with the apostles' generation, burned "
        "at the age of eighty-six; the account of his death is among the earliest of the martyrs.",
    "Saint Matthias the Apostle": "Chosen by lot to take the place of Judas among the Twelve (Acts 1).",
    "Emily Malbone Morgan, Lay Leader and Contemplative, 1937": "Founder of the Society of the Companions of the "
        "Holy Cross, and of vacation houses for working women.",
    "Photini, The Samaritan Woman, c. 67": "The woman of Samaria who met Jesus at the well (John 4) and told her "
        "town of him; Eastern tradition names her Photini.",
    "George Herbert, Priest and Poet, 1633": "Country parson of Bemerton whose poems 'The Temple' and handbook "
        "'The Country Parson' are classics of Anglican devotion.",
    "Anna Julia Haywood Cooper, Educator, 1964": "Born enslaved, she became a scholar, school principal and "
        "writer on the rights of Black women; she earned a doctorate from the Sorbonne at 66.",
    # ---- March
    "David of Wales, Bishop, c. 544": "Monk and bishop, patron saint of Wales.",
    "Chad of Lichfield, Bishop, 672": "Anglo-Saxon monk and bishop of the Mercians, remembered for his humility.",
    "John and Charles Wesley, Priests, 1791, 1788": "Anglican priests who led the Methodist revival; Charles "
        "wrote thousands of hymns.",
    "Perpetua and Felicity, Martyrs, 202": "A young noblewoman and her enslaved companion, martyred at Carthage; "
        "Perpetua's own prison diary survives.",
    "Gregory of Nyssa, Bishop and Theologian, c. 394": "One of the Cappadocian Fathers, brother of Basil and "
        "Macrina, a theologian of the Trinity and of the soul's endless growth in God.",
    "Harriet Ross Tubman, Social Reformer, 1913": "Escaped from slavery and led many others to freedom on the "
        "Underground Railroad; later a Union scout and spy.",
    "Gregory the Great, Bishop and Theologian, 604": "Bishop of Rome who sent Augustine to the English, a pastor "
        "and writer on the care of souls.",
    "James Theodore Holly, Bishop, 1911": "The first African American bishop of the Episcopal Church, bishop of "
        "Haiti.",
    "Vincent de Paul, Priest, and Louise de Marillac, Vowed Religious, Workers of Charity, 1660": "Together they "
        "founded the Daughters of Charity to serve the poor and the sick of France.",
    "Patrick of Ireland, Bishop and Missionary, 461": "Briton taken as a slave to Ireland, who escaped and "
        "returned as a missionary bishop; patron saint of Ireland.",
    "Cyril of Jerusalem, Bishop and Theologian, 386": "Bishop of Jerusalem known for his lectures to those "
        "preparing for baptism.",
    "Saint Joseph": "Husband of Mary and guardian of Jesus.",
    "Cuthbert, Bishop, 687": "Monk, hermit of Farne and bishop of Lindisfarne, much loved in northern England.",
    "Thomas Ken, Bishop, 1711": "Bishop of Bath and Wells, deprived for refusing the oath to William and Mary; "
        "author of the Doxology 'Praise God, from whom all blessings flow'.",
    "James De Koven, Priest, 1879": "Warden of Racine College, defender of catholic worship in the Episcopal "
        "Church.",
    "Gregory the Illuminator, Bishop and Missionary, c. 332": "Apostle of Armenia, which under him became the "
        "first Christian kingdom.",
    "Óscar Romero, Archbishop and Martyr, 1980, and the Martyrs of El Salvador": "Archbishop of San Salvador "
        "who spoke for the poor; he was shot while celebrating Mass. Remembered with the many killed in the "
        "civil war.",
    "The Annunciation of Our Lord Jesus Christ to the Blessed Virgin Mary": "The angel Gabriel announces to Mary "
        "that she will bear the Son of God (Luke 1), nine months before Christmas.",
    "Harriet Monsell, Monastic, 1883": "Founder and first superior of the Community of St. John Baptist at "
        "Clewer, which worked with women in need.",
    "Charles Henry Brent, Bishop, 1929": "Missionary bishop of the Philippines, army chaplain, and a leader of "
        "the Faith and Order movement for Christian unity.",
    "James Solomon Russell, Priest, 1935": "Born enslaved, he founded St. Paul's College in Lawrenceville, "
        "Virginia, and served the Black congregations of Southern Virginia.",
    "John Keble, Priest and Poet, 1866": "Poet of 'The Christian Year', whose Assize Sermon of 1833 began the "
        "Oxford Movement.",
    "Mary of Egypt, Monastic, c. 421": "Penitent who spent many years alone in the desert beyond the Jordan.",
    "John Donne, Priest and Poet, 1631": "Poet and Dean of St. Paul's Cathedral, London, famous for his sermons "
        "and holy sonnets.",
    # ---- April
    "Frederick Denison Maurice, Priest, 1872": "Theologian and founder of the Christian Socialist movement and of "
        "the Working Men's College.",
    "James Lloyd Breck, Priest, 1876": "Missionary priest in Wisconsin, Minnesota and California; he helped found "
        "Nashotah House and worked among the Ojibwe.",
    "Richard of Chichester, Bishop, 1253": "Bishop of Chichester, remembered for the prayer 'to see thee more "
        "clearly, love thee more dearly, follow thee more nearly'.",
    "Martin Luther King, Jr., Pastor and Martyr, 1968": "Baptist pastor and leader of the civil rights movement, "
        "killed in Memphis.",
    "Harriet Starr Cannon, Monastic, 1896": "First Mother Superior of the Community of St. Mary, an Episcopal "
        "order of nuns.",
    "Tikhon, Bishop and Ecumenist, 1925": "Russian Orthodox Bishop of the Aleutians and Alaska, then of North "
        "America, and later Patriarch of Moscow, persecuted by the Soviet state; a friend of the Episcopal "
        "Church.",
    "William Augustus Muhlenberg, Priest, 1877": "Educator and founder of St. Luke's Hospital, New York, and a "
        "pioneer of church social work.",
    "Dietrich Bonhoeffer, Pastor and Theologian, 1945": "German Lutheran pastor of the Confessing Church, hanged "
        "by the Nazis shortly before the end of the war.",
    "William Law, Priest, 1761": "Non-juring priest, author of 'A Serious Call to a Devout and Holy Life'.",
    "George Augustus Selwyn, Bishop, 1878": "First Bishop of New Zealand and missionary to Melanesia.",
    "Zenaida, Philonella, and Hermione, Unmercenary Physicians, c. 100, c. 117": "Early Christian women who "
        "healed the sick without charge.",
    "Damien, Priest, 1889, and Marianne Cope, Monastic, 1918, of Hawai‘i": "Father Damien served the leprosy "
        "settlement on Moloka'i until he died of the disease; Mother Marianne Cope continued the work.",
    "Peter Williams Cassey, Deacon, 1917, and Anna Besant Cassey, 1875": "Black Episcopal deacon and his wife "
        "who founded a school for African American children in San Jose, California.",
    "Kateri Tekakwitha, Lay Contemplative, 1680": "Mohawk-Algonquin woman who became a Christian and lived a life "
        "of prayer at Kahnawake.",
    "Juana Inés de la Cruz, Monastic and Theologian, 1695": "Mexican nun, poet and scholar, who defended the "
        "right of women to learning.",
    "Alphege, Archbishop of Canterbury and Martyr, 1012": "Killed by Danish raiders after he refused to let a "
        "ransom be paid for him.",
    "Anselm, Archbishop of Canterbury and Theologian, 1109": "Monk of Bec and archbishop, author of 'Why God "
        "Became Man' and of the definition of theology as 'faith seeking understanding'.",
    "Hadewijch of Brabant, Poet and Mystic, thirteenth century": "Beguine of the Low Countries whose poems and "
        "letters speak of love of God.",
    "Toyohiko Kagawa, Social Reformer, 1960": "Japanese Christian evangelist who lived in the Kobe slums and "
        "founded labor and cooperative movements.",
    "Saint Mark the Evangelist": "Writer of the earliest Gospel, companion of Peter and of Paul and Barnabas.",
    "Zita of Tuscany, Worker of Charity, 1271": "Household servant in Lucca who gave food and care to the poor.",
    "Catherine of Siena, Mystic and Prophetic Witness, 1380": "Dominican tertiary and mystic who urged the pope to "
        "return from Avignon to Rome.",
    # ---- May
    "The Apostles Saint Philip and Saint James": "Two of the Twelve. Philip brought Nathanael to Jesus; this "
        "James is usually taken to be James the son of Alphaeus.",
    "Athanasius of Alexandria, Bishop and Theologian, 373": "Bishop of Alexandria, exiled five times for "
        "defending the faith of Nicaea in the divinity of Christ.",
    "Elisabeth Cruciger, Poet and Hymnographer, 1535": "Former nun and the first woman hymn writer of the "
        "Lutheran Reformation.",
    "Monica, Mother of Augustine of Hippo, 387": "North African mother whose prayers followed her son Augustine "
        "until his conversion.",
    "Martyrs of the Reformation Era": "The many, of every church, who died for their faith in the conflicts of "
        "the sixteenth and seventeenth centuries.",
    "George of Lydda, Soldier and Martyr, c. 304": "Soldier martyred under Diocletian, patron of England and many "
        "other lands. Authorized for trial use.",
    "Julian of Norwich, Mystic and Theologian, c. 1417": "Anchoress whose 'Revelations of Divine Love' is the "
        "first book in English known to be by a woman: 'all shall be well'.",
    "Gregory of Nazianzus, Bishop and Theologian, 389": "Cappadocian Father called 'the Theologian', whose "
        "orations on the Trinity shaped the creed of Constantinople.",
    "Johann Arndt and Jacob Boehme, Mystics, 1621 and 1624": "Lutheran writers of the inner life: Arndt's 'True "
        "Christianity' and the shoemaker Boehme's mystical works.",
    "Frances Perkins, Social Reformer, 1965": "United States Secretary of Labor, the first woman in a cabinet, "
        "and an architect of Social Security; a devout Episcopalian.",
    "Pachomius of Tabenissi, Monastic, 348": "Egyptian founder of communal (cenobitic) monastic life.",
    "Thurgood Marshall, Public Servant, 1993": "Civil rights lawyer who won Brown v. Board of Education and "
        "became the first African American justice of the U.S. Supreme Court; an Episcopalian.",
    "Dunstan, Archbishop of Canterbury, 988": "Abbot of Glastonbury and archbishop who renewed monastic life in "
        "England.",
    "Alcuin of York, Deacon, 804": "Scholar at the court of Charlemagne who led a revival of learning and "
        "worship.",
    "Lydia of Thyatira, Coworker of the Apostle Paul": "Seller of purple cloth at Philippi, the first convert in "
        "Europe recorded in Acts (Acts 16), who opened her house to Paul.",
    "Helena of Constantinople, Protector of the Holy Places, 330": "Mother of the emperor Constantine, who built "
        "churches at the holy places in Palestine.",
    "Jackson Kemper, Bishop and Missionary, 1870": "The first missionary bishop of the Episcopal Church, in the "
        "Northwest of the 1830s.",
    "Bede, Priest and Historian, 735": "Monk of Jarrow, author of the 'Ecclesiastical History of the English "
        "People'.",
    "Augustine, First Archbishop of Canterbury, 605": "Sent by Gregory the Great, he led the mission to the "
        "English and founded the see of Canterbury.",
    "Mechthild of Magdeburg, Mystic, c. 1282": "Beguine and later nun of Helfta, author of 'The Flowing Light of "
        "the Godhead'.",
    "The Visitation of the Blessed Virgin Mary": "Mary visits her kinswoman Elizabeth, and sings the Magnificat "
        "(Luke 1).",
    # ---- June
    "Justin, Martyr, 167": "Philosopher who defended the faith in writing and was beheaded at Rome.",
    "Blandina and Her Companions, the Martyrs of Lyons, 177": "Christians of Lyons and Vienne killed in a "
        "persecution; Blandina, an enslaved woman, was the last to die.",
    "The Martyrs of Uganda, 1886": "Young Christian pages and others, Anglican and Roman Catholic, killed by "
        "King Mwanga of Buganda.",
    "John XXIII (Angelo Giuseppe Roncalli), Bishop, 1963": "Pope who called the Second Vatican Council and opened "
        "the Roman Catholic Church to dialogue with other churches.",
    "Boniface, Bishop and Missionary, 754": "English monk who carried the Gospel to the Germans; martyred in "
        "Frisia.",
    "Melania the Elder, Monastic, 410": "Roman noblewoman who founded a monastery on the Mount of Olives.",
    "Columba of Iona, Monastic, 597": "Irish monk who founded the monastery of Iona and evangelized the Picts and "
        "Scots.",
    "Ephrem of Nisibis, Deacon and Poet, 373": "Syrian deacon and poet called 'the harp of the Spirit' for his "
        "hymns.",
    "Saint Barnabas the Apostle": "The 'son of encouragement', who vouched for Paul and traveled with him (Acts "
        "4, 9, 13).",
    "Enmegahbowh, Priest and Missionary, 1902": "Odawa (Ottawa) priest, the first Native American ordained a "
        "priest in the Episcopal Church; he served among the Ojibwe of Minnesota.",
    "The First Book of Common Prayer, 1549": "The first Prayer Book in English, prepared under Thomas Cranmer and "
        "first used on the Day of Pentecost 1549.",
    "Basil of Caesarea, Bishop and Theologian, 379": "Cappadocian Father, bishop and writer of a monastic rule; "
        "he founded a great hospital for the poor.",
    "Evelyn Underhill, Mystic and Writer, 1941": "Writer on mysticism and retreat leader, author of 'Mysticism' "
        "and 'Worship'.",
    "Joseph Butler, Bishop and Theologian, 1752": "Bishop of Durham, author of 'The Analogy of Religion'.",
    "Marina the Monk, Monastic, fifth century": "Woman who lived disguised as a man in a monastery and bore "
        "false accusation in silence.",
    "Bernard Mizeki, Martyr, 1896": "African catechist from Mozambique, killed in Mashonaland (Zimbabwe); the "
        "first martyr of the Anglican Church there.",
    "Adelaide Teague Case, Educator, 1948": "Teacher of Christian education at Columbia and the Episcopal "
        "Theological School, the first woman full professor at an Episcopal seminary.",
    "Alban, Martyr, c. 304": "The first martyr of Britain, who sheltered a priest and died in his place.",
    "The Nativity of Saint John the Baptist": "The birth of the forerunner of Christ, six months before "
        "Christmas (Luke 1).",
    "Isabel Florence Hapgood, Ecumenist, 1928": "American translator of the Russian Orthodox service book into "
        "English, and a bridge between Episcopalians and the Orthodox.",
    "Irenaeus of Lyons, Bishop and Theologian, c. 202": "Bishop of Lyons who wrote 'Against Heresies' in defence "
        "of the apostolic faith.",
    "The Apostles Saint Peter and Saint Paul": "The two great apostles, by tradition both martyred at Rome under "
        "Nero.",
    # ---- July
    "Pauli Murray, Priest, 1985": "Lawyer, scholar and civil rights activist, the first African American woman "
        "ordained a priest in the Episcopal Church (1977).",
    "Moses the Black, Monastic and Martyr, c. 400": "Former robber who became a monk of the Egyptian desert, "
        "remembered for his humility and non-violence.",
    "Independence Day (United States)": "4 July, a Major Feast in the Prayer Book's calendar, with prayers for "
        "the nation.",
    "Eva Lee Matthews, Monastic, 1928": "Founder of the Community of the Transfiguration in Glendale, Ohio.",
    "Priscilla and Aquila, Coworkers of the Apostle Paul": "A tentmaker couple who worked and taught with Paul "
        "at Corinth and Ephesus (Acts 18).",
    "Benedict of Nursia, Monastic, c. 543": "Writer of the Rule of Saint Benedict, the foundation of Western "
        "monastic life.",
    "Argula von Grumbach, Scholar and Church Reformer, c. 1554": "Bavarian noblewoman whose published letters "
        "defended the Reformation.",
    "William White, Bishop, 1836": "First Bishop of Pennsylvania and the first Presiding Bishop; a chief "
        "organizer of the Episcopal Church after the Revolution.",
    "Macrina of Caesarea, Monastic and Teacher, 379": "Elder sister and teacher of Basil and Gregory of Nyssa, "
        "who founded a religious community on her family estate.",
    "Elizabeth Cady Stanton, Amelia Bloomer, and Sojourner Truth, Social Reformers, 1902, 1894, and 1883": "Three "
        "leaders in the struggles for women's rights and for the abolition of slavery.",
    "Maria Skobtsova, Monastic and Martyr, 1945": "Russian Orthodox nun in Paris who sheltered Jews in the "
        "occupation; she died at Ravensbrück.",
    "Saint Mary Magdalene": "Follower of Jesus and the first witness of his resurrection (John 20), called the "
        "apostle to the apostles.",
    "John Cassian, Monastic and Theologian, 435": "Monk who brought the teaching of the Egyptian desert to the "
        "West, at Marseilles.",
    "Thomas à Kempis, Priest and Mystic, 1471": "Augustinian canon, traditional author of 'The Imitation of "
        "Christ'.",
    "Saint James the Apostle": "James son of Zebedee, brother of John, the first of the Twelve to be martyred "
        "(Acts 12).",
    "The Parents of the Blessed Virgin Mary": "Anne and Joachim, as tradition names them.",
    "William Reed Huntington, Priest, 1909": "Rector of Grace Church, New York, who proposed the four points of "
        "the Chicago-Lambeth Quadrilateral as a basis for Christian unity.",
    "Johann Sebastian Bach, Composer, 1750": "Lutheran church musician of Leipzig, whose cantatas and passions "
        "are among the summits of sacred music.",
    "The Ordination of the Philadelphia Eleven": "The eleven women ordained priests in Philadelphia on 29 July "
        "1974, before the General Convention allowed it. Authorized for trial use.",
    "Mary and Martha of Bethany": "Sisters of Lazarus and friends of Jesus (Luke 10, John 11-12).",
    "William Wilberforce, Social Reformer, 1833": "Member of Parliament who led the campaign to end the British "
        "slave trade and slavery.",
    "Ignatius of Loyola, Priest and Spiritual Writer, 1556": "Founder of the Society of Jesus (the Jesuits) and "
        "author of the 'Spiritual Exercises'.",
    # ---- August
    "Joseph of Arimathea": "The disciple who gave his own tomb for the burial of Jesus.",
    "Joanna, Mary, and Salome, Myrrh-Bearing Women": "Women who followed Jesus and came with spices to his tomb "
        "on Easter morning.",
    "The Transfiguration of Our Lord Jesus Christ": "On the mountain, Jesus is transfigured before Peter, James "
        "and John, with Moses and Elijah (Luke 9).",
    "John Mason Neale, Priest and Hymnographer, 1866": "Translator of many ancient hymns, among them 'O come, O "
        "come, Emmanuel', and founder of the Society of St. Margaret.",
    "Dominic, Priest and Friar, 1221": "Founder of the Order of Preachers (the Dominicans).",
    "Edith Stein (Teresa Benedicta of the Cross), Philosopher, Monastic, and Martyr, 1942": "Jewish-born "
        "philosopher who became a Carmelite nun; murdered at Auschwitz.",
    "Laurence of Rome, Deacon and Martyr, 258": "Deacon of Rome who, asked for the Church's treasures, presented "
        "its poor; martyred under Valerian.",
    "Clare of Assisi, Monastic, 1253": "Follower of Francis and founder of the Poor Clares.",
    "Florence Nightingale, Nurse, 1910": "Founder of modern nursing, who reformed hospital care after the "
        "Crimean War.",
    "Jeremy Taylor, Bishop and Theologian, 1667": "Author of 'Holy Living' and 'Holy Dying', later Bishop of "
        "Down and Connor.",
    "Jonathan Myrick Daniels, Martyr, 1965": "Episcopal seminarian and civil rights worker, shot at Hayneville, "
        "Alabama, as he shielded Ruby Sales.",
    "Saint Mary the Virgin, Mother of Our Lord Jesus Christ": "The principal feast of Mary, Mother of Jesus.",
    "Bernard of Clairvaux, Monastic and Theologian, 1153": "Cistercian abbot, preacher and writer on the love of "
        "God.",
    "Saint Bartholomew the Apostle": "One of the Twelve, often identified with Nathanael.",
    "Louis, King, 1270": "Louis IX of France, a just ruler and crusader, who cared for the poor.",
    "Simeon Bachos the Ethiopian Eunuch": "The Ethiopian official baptized by Philip on the road to Gaza "
        "(Acts 8).",
    "Thomas Gallaudet and Henry Winter Syle, Priests, 1902 and 1890": "Gallaudet founded St. Ann's Church for the "
        "Deaf in New York; Syle was the first deaf person ordained priest in the Episcopal Church.",
    "Augustine of Hippo, Bishop and Theologian, 430": "North African bishop, author of the 'Confessions' and 'The "
        "City of God'.",
    "The Beheading of Saint John the Baptist": "The death of John the Baptist at the order of Herod Antipas "
        "(Mark 6).",
    "Margaret Ward, Margaret Clitherow, and Anne Line, Martyrs, 1588, 1586, and 1601": "English Roman Catholic "
        "women executed for sheltering priests.",
    "Aidan of Lindisfarne, Bishop, 651": "Monk of Iona who founded Lindisfarne and evangelized Northumbria.",
    # ---- September
    "David Pendleton Oakerhater, Deacon, 1931": "Cheyenne warrior who became an Episcopal deacon and served his "
        "people in Oklahoma for fifty years.",
    "The Martyrs of New Guinea, 1942": "Anglican missionaries and Papuan Christians killed during the Japanese "
        "invasion.",
    "Phoebe, Deacon": "Deacon of the church at Cenchreae, commended by Paul (Romans 16).",
    "Paul Jones, Bishop, 1941": "Missionary Bishop of Utah, forced to resign in 1918 for his pacifism.",
    "Katharina Zell, Church Reformer and Writer, 1562": "Reformer of Strasbourg, wife of Matthew Zell, who wrote "
        "in defence of clergy marriage and cared for refugees.",
    "Hannah More, Religious Writer and Philanthropist, 1833": "English writer and founder of Sunday schools, "
        "active in the campaign against the slave trade.",
    "Élie Naud": "French Huguenot who taught enslaved Africans in New York for Trinity Church in the early "
        "eighteenth century. Authorized for trial use.",
    "Kassiani, Poet and Hymnographer, 865": "Byzantine abbess and composer, whose hymn is sung in Holy Week.",
    "The Nativity of the Blessed Virgin Mary": "The birth of Mary, Mother of Jesus.",
    "Constance, Thecla, Ruth, Frances, Charles Parsons, and Louis Schuyler, Martyrs, 1878": "The Martyrs of "
        "Memphis: sisters of the Community of St. Mary and priests who stayed to nurse the sick in the yellow "
        "fever epidemic and died of it.",
    "Alexander Crummell, Priest, 1898": "African American priest, scholar and missionary in Liberia, founder of "
        "St. Luke's Church in Washington.",
    "John Henry Hobart, Bishop, 1830": "Bishop of New York, a founder of the General Theological Seminary.",
    "Cyprian of Carthage, Bishop and Martyr, 258": "Bishop of Carthage, writer on the unity of the Church, "
        "beheaded under Valerian.",
    "Holy Cross Day": "Honoring the cross of Christ; it recalls the dedication of the Church of the Holy "
        "Sepulchre in Jerusalem in 335.",
    "Catherine of Genoa, Mystic and Nurse, 1510": "Mystic who ran the great hospital of Genoa.",
    "Ninian, Bishop, c. 430": "Missionary bishop to the southern Picts, with his church at Whithorn.",
    "Hildegard of Bingen, Mystic and Scholar, 1179": "Benedictine abbess, visionary, composer and writer on "
        "theology and medicine.",
    "Edward Bouverie Pusey, Priest, 1882": "Oxford professor of Hebrew and a leader of the Oxford Movement.",
    "Theodore of Tarsus, Archbishop of Canterbury, 690": "Greek monk who organized the English Church into "
        "dioceses.",
    "John Coleridge Patteson, Bishop, and his Companions, Martyrs, 1871": "First Bishop of Melanesia, killed on "
        "Nukapu with companions, probably in revenge for the kidnapping of islanders by labor traders.",
    "Saint Matthew, Apostle and Evangelist": "The tax collector called by Jesus, traditional writer of the first "
        "Gospel.",
    "Philander Chase, Bishop, 1852": "Pioneer Bishop of Ohio and of Illinois, founder of Kenyon College and "
        "Jubilee College.",
    "Thecla of Iconium, Proto-Martyr Among Women, c. 70": "Disciple of Paul in the 'Acts of Paul and Thecla', "
        "honored as the first woman martyr.",
    "Anna Ellison Butler Alexander, Deaconess and Teacher, 1947": "The first African American deaconess of the "
        "Episcopal Church, who taught Black children in rural Georgia.",
    "Sergius of Radonezh, Monastic, 1392": "Founder of the Holy Trinity monastery near Moscow, a great figure of "
        "Russian Orthodox spirituality.",
    "Lancelot Andrewes, Bishop, 1626": "Bishop of Winchester, preacher, translator of the King James Bible and "
        "author of the 'Private Prayers'.",
    "Euphrosyne/Smaragdus of Alexandria, Monastic, fifth century": "A woman who lived as the monk Smaragdus in a "
        "monastery near Alexandria.",
    "Paula and Eustochium of Rome, Monastics and Scholars, 404 and c. 419": "Mother and daughter who founded "
        "monasteries at Bethlehem and helped Jerome with his translation of the Bible.",
    "Saint Michael and All Angels": "Michaelmas: honoring the archangel Michael and the ministry of angels.",
    "Jerome, Priest and Scholar, 420": "Translator of the Bible into Latin (the Vulgate), who lived at "
        "Bethlehem.",
    # ---- October
    "Thérèse of Lisieux, Monastic, 1897": "Carmelite nun whose 'little way' of everyday love is told in her "
        "autobiography.",
    "Remigius of Rheims, Bishop, c. 530": "Bishop who baptized Clovis, king of the Franks.",
    "John Raleigh Mott, Ecumenist and Missionary, 1955": "Leader of the student missionary movement and the "
        "YMCA, and of the movement that made the World Council of Churches; Nobel Peace Prize 1946.",
    "Francis of Assisi, Friar and Deacon, 1226": "Founder of the Franciscans, who embraced poverty and saw all "
        "creatures as kin.",
    "William Tyndale, Priest, 1536": "Translator of the New Testament into English from the Greek, strangled and "
        "burned near Brussels.",
    "Birgitta of Sweden, Mystic, 1373": "Mystic and founder of the Bridgettine order.",
    "Robert Grosseteste, Bishop, 1253": "Scholar and reforming Bishop of Lincoln.",
    "Vida Dutton Scudder, Educator, 1954": "Wellesley professor of literature, Christian socialist, and member of "
        "the Companions of the Holy Cross.",
    "Philip, Deacon and Evangelist": "One of the seven deacons (Acts 6), who preached in Samaria and baptized the "
        "Ethiopian official.",
    "Edith Cavell, Nurse, 1915": "English nurse in Brussels who helped Allied soldiers escape; executed by the "
        "Germans.",
    "Samuel Isaac Joseph Schereschewsky, Bishop and Missionary, 1906": "Bishop of Shanghai who translated the "
        "Bible into Chinese, typing much of it with one finger after he was paralysed.",
    "Teresa of Avila, Mystic and Monastic Reformer, 1582": "Carmelite reformer and writer of 'The Interior "
        "Castle'.",
    "Hugh Latimer and Nicholas Ridley, Bishops and Martyrs, 1555, and Thomas Cranmer, Archbishop of Canterbury, "
    "1556": "English reformers burned at Oxford under Mary I. Cranmer was the chief maker of the Book of Common "
        "Prayer.",
    "Ignatius of Antioch, Bishop and Martyr, c. 115": "Bishop of Antioch who wrote seven letters to the churches "
        "on his way to martyrdom in Rome.",
    "Saint Luke the Evangelist": "The physician who wrote the Gospel of Luke and the Acts of the Apostles.",
    "Henry Martyn, Priest and Missionary, 1812": "Chaplain in India who translated the New Testament into "
        "Urdu and Persian.",
    "Cornelius the Centurion": "Roman officer baptized by Peter, the first Gentile convert (Acts 10).",
    "Saint James of Jerusalem, Brother of Our Lord Jesus Christ and Martyr, c. 62": "Leader of the church in "
        "Jerusalem, martyred there.",
    "Tabitha (Dorcas) of Joppa": "Disciple of Joppa known for her good works, raised to life by Peter (Acts 9).",
    "Alfred, King, 899": "King of Wessex who defended England against the Danes and promoted learning and "
        "translation into English.",
    "Saint Simon and Saint Jude, Apostles": "Two of the Twelve: Simon the Zealot and Jude (Thaddeus).",
    "James Hannington, Bishop, and his Companions, Martyrs, 1885": "First Bishop of Eastern Equatorial Africa, "
        "killed with his companions on the way to Buganda.",
    "Maryam of Qidun, Monastic, fourth century": "Syrian woman ascetic, niece of the hermit Abraham of Qidun.",
    # ---- November
    "All Saints": "A Principal Feast honoring all the saints, known and unknown. A day for baptism.",
    "All Souls / All the Faithful Departed": "A day to remember and pray for all who have died.",
    "Richard Hooker, Priest and Theologian, 1600": "Author of 'Of the Laws of Ecclesiastical Polity', the "
        "classic statement of Anglican theology.",
    "Adeline Blanchard Tyler and her Companions": "Episcopal deaconess who led nursing work in Baltimore and in "
        "the Civil War, remembered with other women of the nursing and diaconal ministries. Authorized for "
        "trial use.",
    "William Temple, Archbishop of Canterbury, 1944": "Theologian, social thinker and ecumenist, archbishop in "
        "the Second World War.",
    "Willibrord, Bishop and Missionary, 739": "English monk who became the apostle of the Frisians, Archbishop "
        "of Utrecht.",
    "Ammonius, Hermit, c. 403": "Desert monk of Egypt who maimed his ear rather than be made a bishop.",
    "Richard Rolle, Walter Hilton, and Margery Kempe, Mystics, 1349, 1396, and c. 1440": "English mystics and "
        "writers of the fourteenth and fifteenth centuries.",
    "Leo of Rome, Bishop, 461": "Bishop of Rome whose 'Tome' set out the faith in Christ as true God and true "
        "man at Chalcedon.",
    "Martin of Tours, Bishop, 397": "Soldier who shared his cloak with a beggar, then monk and Bishop of Tours.",
    "Charles Simeon, Priest, 1836": "Evangelical vicar of Holy Trinity, Cambridge, and a founder of the Church "
        "Missionary Society.",
    "The Consecration of Samuel Seabury, 1784": "Seabury, consecrated in Aberdeen by Scottish bishops, became the "
        "first bishop of the Episcopal Church.",
    "Herman of Alaska, Missionary, 1837": "Russian Orthodox monk who came to Kodiak in 1794 and lived on Spruce "
        "Island, defending and teaching the Alutiiq people; the first saint of the Orthodox Church in America.",
    "Margaret of Scotland, Queen, 1093": "Queen of Scotland who cared for the poor and renewed the Church.",
    "Hugh of Lincoln, Bishop, 1200": "Carthusian monk and Bishop of Lincoln, who stood up to kings.",
    "Hilda of Whitby, Abbess, 680": "Abbess of the double monastery at Whitby, where the Synod of 664 met.",
    "Elizabeth of Hungary, Princess, 1231": "Princess who gave her wealth to the poor and founded a hospital.",
    "Edmund, King, 870": "King of East Anglia killed by the Danes.",
    "Mechthilde of Hackeborn and Gertrude the Great, Mystics and Theologians, 1298 and 1302": "Nuns of Helfta in "
        "Saxony whose writings on the love of God helped begin devotion to the Sacred Heart.",
    "Clive Staples Lewis, Apologist and Spiritual Writer, 1963": "Oxford and Cambridge scholar, author of 'Mere "
        "Christianity' and the Narnia stories.",
    "Clement of Rome, Bishop, c. 100": "Early bishop of Rome, author of a letter to the church at Corinth.",
    "Catherine of Alexandria, Barbara of Nicomedia, and Margaret of Antioch, Martyrs, c. 305": "Three young women "
        "martyrs of the early fourth century, much loved in the Middle Ages.",
    "James Otis Sargent Huntington, Monastic and Priest, 1935": "Founder of the Order of the Holy Cross, the first "
        "lasting Episcopal order for men, who worked among the poor of New York.",
    "Kamehameha and Emma of Hawai‘i, King and Queen, 1863 and 1885": "King Kamehameha IV and Queen Emma, who "
        "invited the Anglican Church to Hawai'i, translated the Prayer Book and founded the Queen's Hospital.",
    "Saint Andrew the Apostle": "Fisherman brother of Peter, the first called; patron of Scotland.",
    # ---- December
    "Charles de Foucauld, Monastic and Martyr, 1916": "French hermit who lived among the Tuareg of the Sahara and "
        "was killed there.",
    "Channing Moore Williams, Bishop and Missionary, 1910": "Missionary bishop of China and Japan, a founder of "
        "the Anglican Church in Japan.",
    "Francis Xavier, Priest and Missionary, 1552": "Jesuit missionary to India, Southeast Asia and Japan.",
    "John of Damascus, Priest and Theologian, c. 760": "Monk and theologian who defended the icons; writer of "
        "Easter hymns.",
    "Clement of Alexandria, Priest and Theologian, c. 210": "Teacher at Alexandria who showed the faith in the "
        "language of Greek philosophy.",
    "Nicholas of Myra, Bishop, c. 342": "Bishop in Asia Minor famed for secret gifts to the needy; the original "
        "of Santa Claus.",
    "Ambrose of Milan, Bishop and Theologian, 397": "Bishop of Milan, preacher and hymn writer, who baptized "
        "Augustine.",
    "Nicholas Ferrar, Deacon, 1637": "Founder of the household community of prayer at Little Gidding.",
    "Frederick Howden, Jr., Priest and Chaplain of the Armed Forces, 1941": "Episcopal priest of New Mexico and "
        "Army chaplain in the Philippines, who died a prisoner of war in the Second World War.",
    "Francis de Sales, Bishop, and Jane de Chantal, Vowed Religious, 1622 and 1641": "Bishop of Geneva and author "
        "of the 'Introduction to the Devout Life', and the widow with whom he founded the Visitation order.",
    "Lucy of Syracuse, Martyr, 304": "Young woman of Sicily martyred under Diocletian; her name means light.",
    "John of the Cross, Mystic and Monastic Reformer, 1591": "Carmelite friar and poet of 'The Dark Night of the "
        "Soul', who worked with Teresa of Avila.",
    "Nino of Georgia, Missionary, c. 332": "Woman who brought the faith to the kingdom of Georgia in the "
        "Caucasus.",
    "Dorothy L. Sayers, Apologist and Spiritual Writer, 1957": "English novelist of the Lord Peter Wimsey "
        "stories, playwright, translator of Dante and lay theologian.",
    "Katharina von Bora, Church Reformer, 1552": "Former nun who married Martin Luther and ran their household "
        "and farm.",
    "Saint Thomas the Apostle": "One of the Twelve, who doubted and then confessed 'My Lord and my God' "
        "(John 20); by tradition the apostle of India.",
    "The Nativity of Our Lord Jesus Christ": "Christmas Day, a Principal Feast: the birth of Jesus at Bethlehem.",
    "Saint Stephen, Deacon and Martyr": "One of the seven deacons, the first Christian martyr (Acts 6-7).",
    "Saint John, Apostle and Evangelist": "Son of Zebedee, the beloved disciple, traditional writer of the "
        "Fourth Gospel.",
    "Holy Innocents": "The children of Bethlehem killed by Herod (Matthew 2).",
    "Thomas Becket, Archbishop of Canterbury and Martyr, 1170": "Archbishop murdered in his cathedral after "
        "defending the Church against Henry II.",
    "Frances Joseph Gaudet, Educator and Social Reformer, 1934": "New Orleans prison reformer and founder of a "
        "school for Black children, later given to the Episcopal Church.",
}

_SUNDAY_PATTERNS = [
    (r"Sunday of Advent$", "Advent"),
    (r"Sunday after Christmas Day$", "Christmas"),
    (r"Sunday after the Epiphany$", "Season after the Epiphany"),
    (r"Sunday in Lent$", "Lent"),
    (r"Sunday of Easter$", "Easter"),
    (r"^Proper \d+", "Season after Pentecost"),
]


def note(name: str) -> str:
    """The summary for a feast, fast, commemoration, Sunday, season or devotion name ('' if none)."""
    if not name:
        return ""
    for table in (FIXED, MOVABLE, SEASONS, DEVOTIONS):
        if name in table:
            return table[name]
    if name == "Christmas Day":
        return FIXED["The Nativity of Our Lord Jesus Christ"]
    for pat, season in _SUNDAY_PATTERNS:
        if re.search(pat, name):
            return "A Sunday of the season: " + SEASONS[season]
    if name == "Holy Week":
        return SEASONS["Holy Week"]
    return ""
