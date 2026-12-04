"""'At a glance' map reels (Dec 2026 analysis): one screen with a short table, like the six darshanas,
the four Vedas and the four parts of the mind, which got the most views, saves and the longest watch time.
Each map replaces a weaker slot (mostly lesser-known gods at 10:00) between 7 and 22 December 2026."""
from content_swap_nov import caption

Q_MAP = ("Save it for later. Which map should we draw next?", "Speichere sie dir. Welche Übersicht sollen wir als Nächstes machen?")


def map_slides(title, intro, rows, cover, label="At a glance"):
    """One slide per six rows. The first slide is also the cover, so the map is visible at once."""
    half = (len(rows) + 1) // 2
    chunks = [rows] if len(rows) <= 6 else [rows[:half], rows[half:]]
    backgrounds = [cover, "cream" if cover in ("bordeaux", "dark", "darkest") else "darkest"]
    slides = []
    for k, chunk in enumerate(chunks):
        head = title if k == 0 else f"{title}, continued"
        blocks = [("head", head)]
        if k == 0 and intro and len(chunk) <= 4:
            blocks.append(("body", intro))
        blocks += [("rule",), ("table", chunk)]
        slides.append({"bg": backgrounds[k], "label": label, "top": 340, "blocks": blocks})
    return slides


def M(date, time, replaces, slug, topic, title, intro, rows, cap_en, cap_de, tags, cover):
    return dict(kind="map", date=date, time=time, replaces=replaces, slug=slug, series="At a Glance", topic=topic,
                hook=title, cover=cover, slides=map_slides(title, intro, rows, cover),
                caption=caption(cap_en, cap_de, Q_MAP, tags))


MAPS = [
    M("2026-12-07", "19:30", "who-is-vishvakarma", "map-ten-avatars", "The ten avatars of Vishnu",
      "Ten avatars of Vishnu", "The Dashavatara, in the order they appear.",
      [("Matsya", "the fish of the flood"), ("Kūrma", "the turtle under the mountain"),
       ("Varāha", "the boar who lifts the Earth"), ("Narasiṁha", "the man-lion"),
       ("Vāmana", "the dwarf with three steps"), ("Paraśurāma", "Rama with the axe"),
       ("Rāma", "the prince of Ayodhya"), ("Kṛṣṇa", "the teacher of the Gita"),
       ("Buddha", "the awakened one"), ("Kalki", "the one still to come")],
      "The ten avatars of Vishnu on one page, from the fish to the one still to come. In some lists Balarama takes the place of Buddha.",
      "Die zehn Avatare Vishnus auf einen Blick, vom Fisch bis zu dem, der noch kommen soll. In manchen Listen steht Balarama an der Stelle von Buddha.",
      "#dashavatara #vishnu #avatar #hinduism #bhakti", cover="darkest"),

    M("2026-12-09", "10:00", "who-is-narada", "map-nine-forms-of-bhakti", "The nine forms of bhakti",
      "Nine ways to love God", "Prahlada lists them in the Bhagavata Purana (7.5.23).",
      [("Śravaṇam", "hearing"), ("Kīrtanam", "singing"), ("Smaraṇam", "remembering"),
       ("Pāda-sevanam", "serving his feet"), ("Arcanam", "worship"), ("Vandanam", "bowing"),
       ("Dāsyam", "serving"), ("Sakhyam", "friendship"), ("Ātma-nivedanam", "offering yourself")],
      "Kirtan is the second of the nine forms of bhakti. Here are all nine at a glance.",
      "Kirtan ist die zweite der neun Formen von Bhakti. Hier sind alle neun auf einen Blick.",
      "#bhakti #kirtan #bhagavatam #prahlada #sanskrit", cover="cream"),

    M("2026-12-13", "10:00", "who-is-ashvins", "map-three-gunas", "The three gunas",
      "The three gunas", "Gita chapter 14: everything is a mix of three qualities.",
      [("Sattva", "clarity, light, balance"), ("Rajas", "drive, passion, restlessness"), ("Tamas", "heaviness, inertia, dullness")],
      "Sattva, rajas and tamas: the three qualities the Gita sees in everything, at a glance.",
      "Sattva, Rajas und Tamas: die drei Eigenschaften, die die Gita in allem sieht, auf einen Blick.",
      "#gunas #bhagavadgita #vedanta #yoga #sanskrit", cover="bordeaux"),

    M("2026-12-15", "10:00", "who-is-kamakhya", "map-four-goals-of-life", "The four goals of life",
      "Four goals of life", "The purusharthas: what a full human life aims for.",
      [("Dharma", "living rightly"), ("Artha", "wealth and means"), ("Kāma", "love and enjoyment"), ("Mokṣa", "freedom")],
      "Dharma, artha, kama and moksha: the four goals of a full life, at a glance.",
      "Dharma, Artha, Kama und Moksha: die vier Ziele eines erfüllten Lebens, auf einen Blick.",
      "#purushartha #dharma #moksha #vedanta #hinduism", cover="sand"),

    M("2026-12-17", "19:30", "who-is-santoshi-mata", "map-nine-durgas", "The nine forms of Durga",
      "Nine forms of Durga", "One for each night of Navaratri.",
      [("Śailaputrī", "daughter of the mountain"), ("Brahmacāriṇī", "the ascetic"), ("Candraghaṇṭā", "the bell-shaped moon"),
       ("Kūṣmāṇḍā", "the warm cosmic egg"), ("Skandamātā", "mother of Skanda"), ("Kātyāyanī", "daughter of Katyayana"),
       ("Kālarātri", "the dark night"), ("Mahāgaurī", "the radiant white one"), ("Siddhidātrī", "giver of perfections")],
      "The nine forms of Durga, one for each night of Navaratri, on one page.",
      "Die neun Formen der Durga, eine für jede Nacht von Navaratri, auf einen Blick.",
      "#navadurga #durga #navaratri #shakti #hinduism", cover="dark"),

    M("2026-12-19", "10:00", "who-is-shitala", "map-five-koshas", "The five koshas",
      "Five sheaths of the self", "The Taittiriya Upanishad, from outside to inside.",
      [("Annamaya", "the body of food"), ("Prāṇamaya", "breath and energy"), ("Manomaya", "mind and feelings"),
       ("Vijñānamaya", "intellect and judgement"), ("Ānandamaya", "bliss")],
      "The five koshas: five layers around the Self, from the body to bliss, at a glance.",
      "Die fünf Koshas: fünf Hüllen um das Selbst, vom Körper bis zur Glückseligkeit, auf einen Blick.",
      "#koshas #vedanta #upanishads #yoga #sanskrit", cover="darkest"),

    M("2026-12-20", "10:00", "who-is-manasa", "map-ten-mahavidyas", "The ten Mahavidyas",
      "Ten Mahavidyas", "Ten wisdom goddesses, ten faces of the one Devi.",
      [("Kālī", "time and change"), ("Tārā", "who carries you across"), ("Tripura Sundarī", "beauty of three worlds"),
       ("Bhuvaneśvarī", "queen of space"), ("Bhairavī", "inner fire"), ("Chinnamastā", "her own head in hand"),
       ("Dhūmāvatī", "smoke and loss"), ("Bagalāmukhī", "who stops the tongue"), ("Mātaṅgī", "speech and music"),
       ("Kamalā", "the lotus goddess")],
      "The ten Mahavidyas, the ten wisdom goddesses, on one page.",
      "Die zehn Mahavidyas, die zehn Weisheitsgöttinnen, auf einen Blick.",
      "#mahavidya #shakti #tantra #devi #hinduism", cover="cream"),

    M("2026-12-21", "10:00", "who-is-ushas", "map-four-mahavakyas", "The four great sayings",
      "Four great sayings", "One from each Veda, all pointing to the same truth.",
      [("Prajñānaṁ brahma", "consciousness is Brahman"), ("Ahaṁ brahmāsmi", "I am Brahman"),
       ("Tat tvam asi", "you are that"), ("Ayam ātmā brahma", "this Self is Brahman")],
      "The four mahavakyas, the great sayings of Vedanta, one from each Veda, at a glance.",
      "Die vier Mahavakyas, die großen Aussprüche des Vedanta, einer aus jedem Veda, auf einen Blick.",
      "#mahavakya #vedanta #advaita #upanishads #sanskrit", cover="bordeaux"),

    M("2026-12-22", "10:00", "who-is-rati", "map-four-yogas", "The four yogas",
      "Four paths of yoga", "Four ways to the same goal.",
      [("Karma yoga", "selfless action"), ("Bhakti yoga", "love and devotion"), ("Jñāna yoga", "knowledge and inquiry"), ("Rāja yoga", "meditation")],
      "Karma, bhakti, jnana and raja: the four paths of yoga, at a glance.",
      "Karma, Bhakti, Jnana und Raja: die vier Wege des Yoga, auf einen Blick.",
      "#yoga #bhakti #karmayoga #vedanta #sanskrit", cover="sand"),
]


# Extra maps for the additional slots (10 reels a day from 4 December 2026). Dates are set in extra_dec.py.
def X(slug, topic, title, intro, rows, cap_en, cap_de, tags, cover="darkest"):
    return M("", "", None, slug, topic, title, intro, rows, cap_en, cap_de, tags, cover)


EXTRA_MAPS = [
    X("map-four-vedas", "The four Vedas", "Four Vedas", "The oldest texts of India.",
      [("Ṛg", "hymns of praise"), ("Yajuḥ", "sacrificial formulas"), ("Sāma", "melodies"), ("Atharva", "healing and daily life")],
      "The four Vedas, the oldest texts of India, at a glance.",
      "Die vier Veden, die ältesten Texte Indiens, auf einen Blick.",
      "#vedas #vedanta #upanishads #hinduism #sanskrit"),
    X("map-six-darshanas", "The six schools of Indian philosophy", "The six darshanas", "",
      [("Nyāya", "logic"), ("Vaiśeṣika", "categories of things"), ("Sāṁkhya", "spirit and nature"), ("Yoga", "practice"),
       ("Mīmāṁsā", "ritual and the Veda"), ("Vedānta", "the end of the Veda")],
      "The six classical schools of Indian philosophy, one line each.",
      "Die sechs klassischen Schulen der indischen Philosophie, jeweils in einer Zeile.",
      "#darshana #vedanta #yoga #philosophy #sanskrit"),
    X("map-inner-instrument", "The inner instrument", "Four parts of the mind", "Vedanta calls them the antahkarana, the inner instrument.",
      [("Manas", "the mind that weighs"), ("Buddhi", "the intellect that decides"), ("Citta", "memory"), ("Ahaṅkāra", "the sense of I")],
      "Vedanta describes the mind as four parts working together. Here they are at a glance.",
      "Vedanta beschreibt den Geist als vier Teile, die zusammenarbeiten. Hier sind sie auf einen Blick.",
      "#antahkarana #vedanta #mind #upanishads #sanskrit"),
    X("map-navagraha", "The nine planets", "Nine Navagrahas", "The nine celestial powers of Hindu astrology.",
      [("Sūrya", "the Sun"), ("Candra", "the Moon"), ("Maṅgala", "Mars"), ("Budha", "Mercury"), ("Bṛhaspati", "Jupiter"),
       ("Śukra", "Venus"), ("Śani", "Saturn"), ("Rāhu", "north node of the Moon"), ("Ketu", "south node of the Moon")],
      "The nine Navagrahas, the celestial powers of Hindu astrology, at a glance.",
      "Die neun Navagrahas, die Himmelsmächte der hinduistischen Astrologie, auf einen Blick.",
      "#navagraha #jyotish #surya #shani #hinduism"),
    X("map-eight-limbs", "The eight limbs of yoga", "Eight limbs of yoga", "Patanjali's Yoga Sutra 2.29.",
      [("Yama", "restraints"), ("Niyama", "observances"), ("Āsana", "posture"), ("Prāṇāyāma", "breath"),
       ("Pratyāhāra", "turning the senses inward"), ("Dhāraṇā", "concentration"), ("Dhyāna", "meditation"), ("Samādhi", "absorption")],
      "The eight limbs of yoga from Patanjali's Yoga Sutra, at a glance.",
      "Die acht Glieder des Yoga aus Patanjalis Yoga-Sutra, auf einen Blick.",
      "#ashtanga #patanjali #yogasutra #yoga #sanskrit"),
]


# New maps for the 09:00 slots from 9 December 2026 (Desiree 3.12.: maps work best).
NEW_MAPS = [
    X("map-twelve-jyotirlingas", "The twelve jyotirlingas", "Twelve jyotirlingas", "",
      [("Somanātha", "Gujarat"), ("Mallikārjuna", "Andhra Pradesh"), ("Mahākāleśvara", "Ujjain"), ("Oṁkāreśvara", "Madhya Pradesh"),
       ("Kedāranātha", "Himalaya"), ("Bhīmaśaṅkara", "Maharashtra"), ("Viśvanātha", "Varanasi"), ("Tryambakeśvara", "Nashik"),
       ("Vaidyanātha", "Deoghar"), ("Nāgeśvara", "Dwarka"), ("Rāmeśvaram", "Tamil Nadu"), ("Ghṛṣṇeśvara", "Ellora")],
      "The twelve jyotirlingas, the shrines where Shiva appeared as a pillar of light. For some of them more than one place claims the title.",
      "Die zwölf Jyotirlingas, die Orte, an denen Shiva als Lichtsäule erschien. Bei einigen beanspruchen mehrere Orte den Titel.",
      "#jyotirlinga #shiva #mahadev #pilgrimage #hinduism"),
    X("map-seven-chakras", "The seven chakras", "Seven chakras", "From the base of the spine to the crown.",
      [("Mūlādhāra", "root, base of the spine"), ("Svādhiṣṭhāna", "below the navel"), ("Maṇipūra", "navel"), ("Anāhata", "heart"),
       ("Viśuddha", "throat"), ("Ājñā", "between the eyebrows"), ("Sahasrāra", "crown")],
      "The seven chakras of the tantric yoga tradition, from root to crown, at a glance.",
      "Die sieben Chakras der tantrischen Yoga-Tradition, von der Wurzel bis zum Scheitel, auf einen Blick.",
      "#chakras #kundalini #yoga #tantra #sanskrit"),
    X("map-five-elements", "The five elements", "Five elements", "The pancha mahabhutas and the sense that belongs to each.",
      [("Pṛthvī", "earth, smell"), ("Jala", "water, taste"), ("Agni", "fire, sight"), ("Vāyu", "air, touch"), ("Ākāśa", "space, sound")],
      "Earth, water, fire, air and space: the five great elements and their senses, at a glance.",
      "Erde, Wasser, Feuer, Luft und Raum: die fünf großen Elemente und ihre Sinne, auf einen Blick.",
      "#panchamahabhuta #ayurveda #elements #yoga #sanskrit"),
    X("map-four-ashramas", "The four stages of life", "Four stages of life", "The ashramas: a life in four seasons.",
      [("Brahmacarya", "the student"), ("Gṛhastha", "the householder"), ("Vānaprastha", "stepping back"), ("Saṁnyāsa", "letting go")],
      "The four ashramas, the classical stages of life, at a glance.",
      "Die vier Ashramas, die klassischen Lebensphasen, auf einen Blick.",
      "#ashrama #dharma #vedicwisdom #hinduism #sanskrit"),
    X("map-four-yugas", "The four ages", "Four yugas", "The cycle of ages, told through the bull of dharma.",
      [("Satya", "dharma stands on four legs"), ("Tretā", "on three legs"), ("Dvāpara", "on two legs"), ("Kali", "on one leg, our age")],
      "The four yugas and the bull of dharma, as the Bhagavata Purana describes them, at a glance.",
      "Die vier Yugas und der Stier des Dharma, wie das Bhagavata Purana sie beschreibt, auf einen Blick.",
      "#yuga #kaliyuga #dharma #bhagavatam #hinduism"),
    X("map-three-bodies", "The three bodies", "Three bodies", "Vedanta says you wear three bodies, and you are none of them.",
      [("Sthūla", "the gross body"), ("Sūkṣma", "the subtle body: mind, senses, breath"), ("Kāraṇa", "the causal body: deep sleep, the seed")],
      "The three bodies of Vedanta, from the physical to the causal, at a glance.",
      "Die drei Körper im Vedanta, vom physischen bis zum kausalen, auf einen Blick.",
      "#vedanta #atman #advaita #upanishads #sanskrit"),
    X("map-four-states", "The four states of consciousness", "Four states", "The Mandukya Upanishad in four lines.",
      [("Jāgrat", "waking"), ("Svapna", "dreaming"), ("Suṣupti", "deep sleep"), ("Turīya", "the fourth, pure awareness")],
      "Waking, dreaming, deep sleep and the fourth: the Mandukya Upanishad at a glance.",
      "Wachen, Träumen, Tiefschlaf und das Vierte: die Mandukya-Upanishad auf einen Blick.",
      "#mandukya #turiya #om #upanishads #vedanta"),
    X("map-seven-chiranjivis", "The seven immortals", "Seven chiranjivis", "The seven who live until the end of this age.",
      [("Aśvatthāmā", "son of Drona"), ("Bali", "the generous king"), ("Vyāsa", "the compiler of the Vedas"), ("Hanumān", "Rama's devotee"),
       ("Vibhīṣaṇa", "Ravana's righteous brother"), ("Kṛpa", "teacher of the Kuru princes"), ("Paraśurāma", "Rama with the axe")],
      "The seven chiranjivis, the immortals of the epics and Puranas, at a glance.",
      "Die sieben Chiranjivis, die Unsterblichen aus Epen und Puranas, auf einen Blick.",
      "#chiranjivi #hanuman #mahabharata #ramayana #hinduism"),
    X("map-five-pranas", "The five pranas", "Five pranas", "One life force, five movements.",
      [("Prāṇa", "breathing in, the chest"), ("Apāna", "downward, letting go"), ("Samāna", "digestion, the navel"),
       ("Udāna", "upward, speech, the throat"), ("Vyāna", "circulation, the whole body")],
      "The five vayus of prana, the movements of the life force, at a glance.",
      "Die fünf Vayus des Prana, die Bewegungen der Lebenskraft, auf einen Blick.",
      "#prana #pranayama #yoga #ayurveda #sanskrit"),
    X("map-nine-rasas", "The nine rasas", "Nine rasas", "",
      [("Śṛṅgāra", "love"), ("Hāsya", "laughter"), ("Karuṇa", "compassion"), ("Raudra", "anger"), ("Vīra", "courage"),
       ("Bhayānaka", "fear"), ("Bībhatsa", "disgust"), ("Adbhuta", "wonder"), ("Śānta", "peace")],
      "The nine rasas of Indian art. The Natya Shastra names eight; Shanta, peace, was added later.",
      "Die neun Rasas der indischen Kunst. Das Natya Shastra nennt acht, Shanta, der Frieden, kam später dazu.",
      "#rasa #natyashastra #bhakti #indianart #sanskrit"),
    X("map-six-enemies", "The six inner enemies", "Six inner enemies", "The shad-ripu: what clouds the heart.",
      [("Kāma", "desire"), ("Krodha", "anger"), ("Lobha", "greed"), ("Moha", "delusion"), ("Mada", "pride"), ("Mātsarya", "envy")],
      "The six inner enemies of the yoga and bhakti traditions, at a glance.",
      "Die sechs inneren Feinde aus Yoga und Bhakti, auf einen Blick.",
      "#shadripu #bhakti #yoga #selfinquiry #sanskrit"),
    X("map-eight-directions", "The guardians of the directions", "Eight guardians", "The dikpalas who watch over the directions.",
      [("Indra", "east"), ("Agni", "south-east"), ("Yama", "south"), ("Nirṛti", "south-west"), ("Varuṇa", "west"),
       ("Vāyu", "north-west"), ("Kubera", "north"), ("Īśāna", "north-east")],
      "The eight dikpalas, the guardians of the directions, at a glance.",
      "Die acht Dikpalas, die Hüter der Himmelsrichtungen, auf einen Blick.",
      "#dikpala #indra #vedicgods #vastu #hinduism"),
    X("map-six-vedangas", "The six limbs of the Veda", "Six vedangas", "The six sciences that help to read the Veda.",
      [("Śikṣā", "phonetics"), ("Chandas", "metre"), ("Vyākaraṇa", "grammar"), ("Nirukta", "word meaning"),
       ("Jyotiṣa", "astronomy and time"), ("Kalpa", "ritual")],
      "The six vedangas, the limbs of the Veda, at a glance.",
      "Die sechs Vedangas, die Glieder des Veda, auf einen Blick.",
      "#vedanga #vedas #sanskrit #jyotish #hinduism"),
    X("map-five-daily-offerings", "The five daily offerings", "Five daily offerings", "The pancha maha yajna: five debts of gratitude.",
      [("Brahma", "study"), ("Deva", "the gods"), ("Pitṛ", "the ancestors"), ("Bhūta", "the animals"), ("Manuṣya", "the guests")],
      "The five great daily offerings of the householder, at a glance.",
      "Die fünf großen täglichen Opfer des Haushälters, auf einen Blick.",
      "#yajna #dharma #gratitude #vedicwisdom #hinduism"),
    X("map-trimurti", "The Trimurti", "The Trimurti", "Three faces of the one, each with a Shakti.",
      [("Brahmā", "creates, with Sarasvatī"), ("Viṣṇu", "preserves, with Lakṣmī"), ("Śiva", "dissolves, with Pārvatī")],
      "Brahma, Vishnu and Shiva and their consorts: the Trimurti at a glance.",
      "Brahma, Vishnu und Shiva mit ihren Gefährtinnen: die Trimurti auf einen Blick.",
      "#trimurti #brahma #vishnu #shiva #hinduism"),
    X("map-seven-rivers", "The seven sacred rivers", "Seven sacred rivers", "Named in the daily prayer before bathing.",
      [("Gaṅgā", "the river from heaven"), ("Yamunā", "Krishna's river"), ("Godāvarī", "the Ganga of the south"),
       ("Sarasvatī", "the hidden river"), ("Narmadā", "Shiva's river"), ("Sindhu", "the Indus"), ("Kāverī", "the river of the far south")],
      "The seven sacred rivers of India, invoked in the bathing prayer gange cha yamune chaiva.",
      "Die sieben heiligen Flüsse Indiens, angerufen im Badegebet Gange cha Yamune chaiva.",
      "#ganga #sacredrivers #yamuna #mantra #hinduism"),
]
