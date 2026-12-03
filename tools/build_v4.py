"""v4 reels from 4 December 2026 (Desiree 3.12.): new look (strong vignette on dark, flat light),
call-to-action end slide, CTA line in the caption, and 9 'At a glance' maps in weaker slots.
Usage: build_v4.py [ONLY_SLUG]   writes media/<date>/<time>_reel_<slug>_v4.mp4 and _v4-cover.png, plus v4_plan.json"""
import os, sys, json
from multiprocessing import Pool
import render
from build_v3 import v3_items
from plan_dec import ROOT
from content_maps import MAPS
from cta import with_cta, cta_for, CAPTION, article_lines

render.LOOK = "mixed"


def add_cta_caption(caption, kind, article=None):
    en, de = CAPTION[kind]
    if article:
        en, de = f"{article[0]}\n{en}", f"{article[1]}\n{de}"
    head, sep, rest = caption.partition("\n\n🇩🇪 ")
    body, _, tags = rest.rpartition("\n\n")
    return f"{head}\n\n{en}{sep}{body}\n\n{de}\n\n{tags}"


def v4_items():
    maps = {(m["date"], m["time"]): m for m in MAPS}
    out = []
    for item in v3_items("2026-12-04", "00:00"):
        m = maps.get((item["date"], item["time"]))
        base = dict(item, **{k: m[k] for k in ("slug", "series", "topic", "slides", "caption", "kind")}, replaces=item["slug"]) if m else dict(item)
        hhmm = item["time"].replace(":", "")
        kind = cta_for(item)
        base.update(cta=kind,
                    slides=with_cta(base["slides"], kind),
                    caption_v4=add_cta_caption(base["caption"], kind, article_lines(base)),
                    video=f"media/{item['date']}/{hhmm}_reel_{base['slug']}_v4.mp4",
                    cover_png=f"media/{item['date']}/{hhmm}_reel_{base['slug']}_v4-cover.png")
        out.append(base)
    return out


def build(item):
    os.makedirs(os.path.join(ROOT, os.path.dirname(item["video"])), exist_ok=True)
    render.build_reel(item["slides"], os.path.join(ROOT, item["video"]), os.path.join(ROOT, item["cover_png"]))
    return item["date"], item["time"], item["slug"]


if __name__ == "__main__":
    items = v4_items()
    json.dump([{k: i[k] for k in ("date", "time", "slug", "cta", "caption_v4", "video", "cover_png") if k in i}
               | {"replaces": i.get("replaces"), "article": article_lines(i)} for i in items],
              open(os.path.join(ROOT, "tools", "v4_plan.json"), "w"), ensure_ascii=False, indent=1)
    if len(sys.argv) > 1:
        items = [i for i in items if i["slug"] == sys.argv[1]]
    with Pool(4) as pool:
        for r in pool.imap_unordered(build, items):
            print("built", *r, flush=True)
