"""TikTok (Dec 2026): Instagram winners (>1,000 views) in the new look, 2 a day, with royalty-free music
chosen by Desiree (Pixabay) mixed into the video, because TikTok's auto music only works for photo posts
and Metricool offers no sound choice. Order = Instagram posting order (repost about 4 weeks later)."""
import json, os, re, subprocess, glob, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUSIC = sorted(glob.glob(os.path.join(ROOT, "media/tiktok/music/*.mp3")))
OUT = os.path.join(ROOT, "media/tiktok")
SLOTS = ["19:30", "21:00"]
START = datetime.date(2026, 12, 5)


def captions():
    """Captions by video path (Instagram plans plus the 8 rebuilt winners)."""
    cap = {}
    for f in ("tools/extra_plan.json", "tools/v4_plan.json"):
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            for it in json.load(open(p)):
                cap.setdefault(it["video"], it["caption_v4"])
    return cap


def tiktok_caption(c):
    """EN hook + question + CTA, then the German hook, then the hashtags. No 'article' lines."""
    blocks = [b.strip() for b in c.split("\n\n")]
    en = [b for b in blocks if b.startswith("🇬🇧")]
    de = [b for b in blocks if b.startswith("🇩🇪")]
    tags = [b for b in blocks if b.startswith("#")]
    i = blocks.index(en[0])
    question = blocks[i + 1] if i + 1 < len(blocks) else ""
    cta = next((l for b in blocks[i + 1:] for l in b.split("\n") if l.startswith("🪷") and "Link in bio" in l or (l.startswith("🪷") and "link in bio" in l)), "")
    hook = en[0].replace("🇬🇧", "").strip()
    out = [hook, question]
    if cta:
        out.append(cta)
    if de:
        out.append(de[0].replace("🇩🇪 ", "🇩🇪 "))
    out += tags
    title = re.split(r"(?<=[.!?])\s", hook)[0][:90]
    return "\n\n".join(x for x in out if x), title


def build():
    # Order (4.12., Desiree): light and dark covers mixed irregularly, never the same colour twice in a row.
    order = json.load(open(os.path.join(ROOT, "tools/tiktok_order.json")))
    plan = []
    for n, w in enumerate(order):
        day = START + datetime.timedelta(days=n // 2)
        time = SLOTS[n % 2]
        src = os.path.join(ROOT, w["video"])
        music = MUSIC[n % len(MUSIC)]
        slug = os.path.basename(w["video"]).split("reel_")[1].rsplit("_", 1)[0]
        out = os.path.join(OUT, f"{day}", f"{time.replace(':', '')}_tiktok_{slug}.mp4")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode())
        af = f"afade=t=in:d=1.5,afade=t=out:st={max(0, dur - 2.5):.2f}:d=2.5,loudnorm=I=-16:TP=-1.5:LRA=11"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ss", "3", "-i", music, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)
        text, title = tiktok_caption(w["caption"])
        plan.append(dict(date=str(day), time=time, slug=slug, colour=w["colour"], music=os.path.basename(music), video=os.path.relpath(out, ROOT), title=title, text=text))
    json.dump(plan, open(os.path.join(ROOT, "tools/tiktok_plan.json"), "w"), ensure_ascii=False, indent=1)
    return plan


if __name__ == "__main__":
    for p in build():
        print(p["date"], p["time"], p["slug"], p["music"][:30])
