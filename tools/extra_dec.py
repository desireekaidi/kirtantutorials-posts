"""Additional trial reels from 4 December 2026 (10 a day): extra slots 06:00, 09:00, 14:00, 18:00, 21:00.
Days 4-8 Dec: repeats of the best reels since 14 Nov (>1,000 views, new look) plus overview maps.
Cover colours are balanced per day together with the five regular slots."""
import os, json, collections
import render
from plan_dec import plan, ROOT, AUDIO
from content_swap_nov import REELS
from content_maps import EXTRA_MAPS, NEW_MAPS
from cta import with_cta, CAPTION, article_lines
from build_v4 import v4_items, add_cta_caption

render.LOOK = "mixed"
EXTRA_SLOTS = ["06:00", "09:00", "14:00", "18:00", "21:00"]
CTA_BY_TIME = {"06:00": "lernapp", "09:00": "community", "14:00": "festkalender", "18:00": "community", "21:00": "sadhana",
               "07:30": "lernapp", "10:00": "festkalender", "12:30": "sadhana", "16:00": "community", "19:30": "community"}
BASE_SLOTS = ["07:30", "10:00", "12:30", "16:00", "19:30"]  # 23-31 Dec: no regular plan, all ten slots come from ROWS
COLOURS = ["bordeaux", "dark", "darkest", "cream", "sand"]

ROWS = {  # date: [06:00 mantra, 09:00 map, 14:00 god, 18:00 mantra/verse, 21:00 god/vedanta/mantra]
    "2026-12-04": ["om-namo-narayanaya", "map-four-vedas", "who-is-bhairava", "om-devakinandanaya-vidmahe", "who-am-i"],
    "2026-12-05": ["ugram-viram-maha-vishnum", "map-six-darshanas", "who-is-ardhanarishvara", "gita-9-26", "who-is-brahmacharini"],
    "2026-12-06": ["ya-kundendu", "map-inner-instrument", "who-is-matsya", "om-tatpurushaya-vidmahe", "pot-space"],
    "2026-12-07": ["karagre-vasate-lakshmi", "map-navagraha", "who-is-tara", "gita-11-32", "jaya-jaya-shiva-shambho"],
    "2026-12-08": ["guru-brahma-guru-vishnu", "map-eight-limbs", "who-is-varaha", "shantakaram-bhujagashayanam", "who-is-kushmanda"],
}
# 9-31 Dec (planned 4.12.): new maps at 09:00, best reels again after at least 14 days.
ROWS.update(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rows_late.json"))))


def sources():
    src = {i["slug"]: dict(i) for i in plan()}
    for r in REELS:
        src[r["slug"]] = dict(r, audio_id=AUDIO["om"])
    for m in EXTRA_MAPS + NEW_MAPS:
        src[m["slug"]] = dict(m, audio_id=AUDIO["om"])
    return src


def extra_items():
    src, base = sources(), v4_items()
    used = collections.defaultdict(list)
    for b in base:
        used[b["date"]].append(b["slides"][0]["bg"])
    out = []
    for date, slugs in ROWS.items():
        need = []
        for rnd in range(2):  # two of each colour per day, interleaved
            need += [c for c in COLOURS if used[date].count(c) + rnd < 2]
        n_bal = len(need)
        need += COLOURS * 2
        last = None
        for time, slug in zip(EXTRA_SLOTS + BASE_SLOTS, slugs):
            it = dict(src[slug])
            cand = need[:n_bal] or need  # finish the balance first, even if a colour repeats
            pick = next((c for c in cand if c != last), cand[0])
            need.remove(pick); last = pick
            n_bal = max(0, n_bal - 1)
            slides = [dict(s) for s in it["slides"]]
            slides[0]["bg"] = pick
            if len(slides) > 1 and slides[1]["bg"] == pick:
                slides[1]["bg"] = "bordeaux" if pick in ("cream", "sand") else "cream"
            kind = CTA_BY_TIME[time]
            hhmm = time.replace(":", "")
            out.append(dict(date=date, time=time, slug=slug, cta=kind, audio_id=it.get("audio_id", AUDIO["om"]),
                            slides=with_cta(slides, kind), caption_v4=add_cta_caption(it["caption"], kind, article_lines(it)),
                            video=f"media/{date}/{hhmm}_reel_{slug}_x1.mp4", cover_png=f"media/{date}/{hhmm}_reel_{slug}_x1-cover.png"))
    return out


if __name__ == "__main__":
    import sys
    from multiprocessing import Pool
    from build_v4 import build
    items = extra_items()
    json.dump([{k: i[k] for k in ("date", "time", "slug", "cta", "audio_id", "caption_v4", "video", "cover_png")} for i in items],
              open(os.path.join(ROOT, "tools", "extra_plan.json"), "w"), ensure_ascii=False, indent=1)
    for i in items:
        print(i["date"], i["time"], i["slug"], i["slides"][0]["bg"], i["cta"])
    only = [a for a in sys.argv[1:] if a.startswith("2026-")]
    if only:
        items = [i for i in items if i["date"] in only]
    if "--build" in sys.argv:
        with Pool(2) as pool:
            for r in pool.imap_unordered(build, items):
                print("built", *r, flush=True)
