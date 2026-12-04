"""Call-to-action end slide for reels (Desiree 3.12.2026): Kirtan Community (world map waitlist) most often,
otherwise one of the three free gifts. Same frame and fonts as the other slides, dark background with vignette."""
import os
from PIL import Image, ImageDraw
import render
from render import font, spaced, wrap, background, W, H, FRAME_INSET, LEFT, RIGHT, TEXT_WIDTH, GOLD, CREAM

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

CTAS = {
    "community": dict(label="Kirtan Community", head="Where are all the others?",
                      body="A free world map of kirtan circles and mantra lovers is on its way. Put your light on the map.",
                      action="Join the waitlist · link in bio", art="map"),
    "sadhana": dict(label="Free gift", head="40 Days of Sadhana",
                    body="One mantra, 40 days, a short reflection every day. Your companion app in the browser.",
                    action="Free · link in bio", art="lotus"),
    "lernapp": dict(label="Free gift", head="Sanskrit Learning App",
                    body="All 324 terms from the Sanskrit dictionary as a quiz, with pronunciation and meaning.",
                    action="Free · link in bio", art="lotus"),
    "festkalender": dict(label="Free gift", head="Festival Calendar 2027",
                         body="All festivals and Ekadashi days of 2027, with a reminder before each one.",
                         action="Free · link in bio", art="lotus"),
}

CAPTION = {
    "community": ("🪷 Find kirtan friends near you: join the waitlist for our free Kirtan World Map, link in bio.",
                  "🪷 Finde Kirtan-Freunde in deiner Nähe: trag dich für unsere kostenlose Kirtan-Weltkarte ein, Link in der Bio."),
    "sadhana": ("🪷 Free for you: 40 Days of Sadhana, one mantra and a short reflection every day. Link in bio.",
                "🪷 Kostenlos für dich: 40 Tage Sadhana, ein Mantra und jeden Tag ein Impuls. Link in der Bio."),
    "lernapp": ("🪷 Free for you: the Sanskrit Learning App with all 324 terms as a quiz. Link in bio.",
                "🪷 Kostenlos für dich: die Sanskrit-Lern-App mit allen 324 Begriffen als Quiz. Link in der Bio."),
    "festkalender": ("🪷 Free for you: the Festival Calendar 2027 with a reminder before each festival. Link in bio.",
                     "🪷 Kostenlos für dich: der Festkalender 2027 mit Erinnerung vor jedem Fest. Link in der Bio."),
}


def cta_frame(kind, page, pages, bg="darkest"):
    end = _draw(kind, page, pages, bg, 250, dry=True)
    top = 250 + max(0, (1110 - end) // 2)  # centre the block between label (~250) and footer (~1110)
    return _draw(kind, page, pages, bg, top)


def _draw(kind, page, pages, bg, y0, dry=False):
    c = CTAS[kind]
    full = background(bg, 1080, 1920)
    slide = full.crop((0, 285, 1080, 285 + H))
    d = ImageDraw.Draw(slide)
    d.rectangle([FRAME_INSET, FRAME_INSET, W - FRAME_INSET - 1, H - FRAME_INSET - 1], outline=GOLD, width=3)
    label_font = font("jost", 32, "Medium")
    lw = sum(d.textlength(ch, font=label_font) + 32 * 0.25 for ch in c["label"].upper()) - 8
    spaced(d, ((W - lw) / 2, 160), c["label"].upper(), label_font, CREAM, 0.25)
    y = y0
    if c["art"] == "map":
        art = Image.open(os.path.join(ASSETS, "weltkarte-punkte.png")).convert("RGBA")
        art = art.resize((TEXT_WIDTH + 40, int(art.height * (TEXT_WIDTH + 40) / art.width)), Image.LANCZOS)
        slide.paste(art, ((W - art.width) // 2, y), art)
        y += art.height + 40
    else:
        art = Image.open(os.path.join(ASSETS, "lotus-gold.png")).convert("RGBA")
        art = art.resize((191, 170), Image.LANCZOS)
        slide.paste(art, ((W - art.width) // 2, y), art)
        y += art.height + 50
    head_font = font("sansita", 70)
    for line in wrap(d, c["head"], head_font, TEXT_WIDTH):
        d.text((W // 2, y), line, font=head_font, fill=(241, 207, 148), anchor="ma")
        y += 80
    y += 26
    body_font = font("lora", 41, "Regular")
    for line in wrap(d, c["body"], body_font, TEXT_WIDTH - 20):
        d.text((W // 2, y), line, font=body_font, fill=(240, 222, 196), anchor="ma")
        y += 64
    y += 46
    act_font = font("jost", 38, "Medium")
    d.text((W // 2, y), c["action"], font=act_font, fill=(241, 207, 148), anchor="ma")
    y += 44
    if dry:
        return y
    foot = font("jost", 30, "Regular")
    spaced(d, (LEFT, 1176), "kirtantutorials.com", foot, (220, 200, 170), 0.06)
    spaced(d, (RIGHT, 1176), f"{page} / {pages}", foot, (220, 200, 170), 0.06, anchor_right=True)
    full.paste(slide, (0, 285))
    return full


def with_cta(slides, kind, seconds=5.0):
    """Append the call-to-action slide. The page counter on all slides then counts it too."""
    n = len(slides) + 1
    return slides + [{"bg": "darkest", "label": "", "blocks": [], "seconds": seconds, "frame": cta_frame(kind, n, n)}]


def cta_for(item):
    """Community at 16:00 and 19:30, else the free gift that fits the topic."""
    if item["time"] in ("16:00", "19:30"):
        return "community"
    return {"07:30": "lernapp", "10:00": "festkalender", "12:30": "sadhana"}.get(item["time"], "community")


# Blog article line in the caption (Desiree 3.12.): points to the matching article on kirtantutorials.com.
MAP_ARTICLE = {
    "map-ten-avatars": "The 10 Avatars of Vishnu", "map-nine-forms-of-bhakti": "The 9 Practices of Bhakti",
    "map-three-gunas": "The 3 Gunas", "map-four-goals-of-life": "Vedanta Simply Explained",
    "map-nine-durgas": "Durga", "map-five-koshas": "Vedanta Simply Explained", "map-ten-mahavidyas": "Durga",
    "map-four-mahavakyas": "Advaita Vedanta", "map-four-yogas": "The 4 Yoga Paths Compared",
    "map-four-vedas": "The 4 Vedas Simply Explained", "map-six-darshanas": "Vedanta Simply Explained",
    "map-inner-instrument": "Vedanta Simply Explained", "map-navagraha": "The Navagraha",
    "map-eight-limbs": "The 4 Yoga Paths Compared",
    "om-namo-narayanaya": "The Most Important Mantras and Their Meaning", "who-is-bhairava": "Shiva",
    "who-is-ardhanarishvara": "Shiva",
    "map-twelve-jyotirlingas": "Shiva", "map-seven-chakras": "Chakras Simply Explained",
    "map-five-elements": "Dosha & Kirtan", "map-four-ashramas": "Dharma Simply Explained",
    "map-four-yugas": "Dharma Simply Explained", "map-three-bodies": "Atman and Brahman",
    "map-four-states": "The Upanishads Simply Explained", "map-seven-chiranjivis": "The Mahabharata",
    "map-five-pranas": "Kundalini Simply Explained", "map-nine-rasas": "Rasa: The Nine Emotions of Bhakti",
    "map-six-enemies": "Bhakti in Daily Life", "map-eight-directions": "The Vedic Gods of Nature",
    "map-six-vedangas": "The 4 Vedas Simply Explained", "map-five-daily-offerings": "Dharma Simply Explained",
    "map-trimurti": "The Trimurti", "map-seven-rivers": "Ganga",
    "who-is-annapurna": "Shakti & the Great Goddesses", "who-is-nataraja": "Shiva", "shivoham": "Advaita Vedanta",
    "who-is-kubera": "The Hindu Gods: Overview", "lokah-samastah-sukhino-bhavantu": "The Most Important Mantras and Their Meaning",
    "hanuman-chalisa-first-line": "Hanuman", "who-is-meenakshi": "Shakti & the Great Goddesses", "karpura-gauram": "Shiva",
    "om-mani-padme-hum": "The Most Important Mantras and Their Meaning", "who-is-balarama": "Krishna",
    "ya-devi-sarva-bhuteshu": "Durga", "om-shri-matre-namah": "Shakti & the Great Goddesses",
    "jaya-radha-madhava": "Krishna", "govinda-jaya-jaya": "Krishna",
}


def article_lines(item):
    """(EN, DE) caption lines naming the blog article that fits the reel."""
    title = MAP_ARTICLE.get(item["slug"]) or item.get("article_en")
    if not title:
        return None
    return (f"📖 More in our article “{title}” on kirtantutorials.com, link in bio.",
            "📖 Mehr dazu in unserem Artikel auf kirtantutorials.com, Link in der Bio.")
