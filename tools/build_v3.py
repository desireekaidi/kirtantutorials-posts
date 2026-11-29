"""Rebuild the remaining reels as *_v3 files: corrected texts (fact check 29.11.2026) and slower slides
(reading time per slide, 0.9 s fade). Keeps the cover colours of the v2 files.
Usage: build_v3.py FIRST_DATE FIRST_TIME [ONLY_SLUG]"""
import os, sys
from multiprocessing import Pool
from render import build_reel
from plan_dec import plan, ROOT
from recolor_covers import recolored

def v3_items(first_date, first_time):
    out = []
    for item in recolored(plan(), "2026-11-25", "16:00"):
        if (item["date"], item["time"]) < (first_date, first_time):
            continue
        out.append(dict(item, video=item["video"].replace("_v2.mp4", "_v3.mp4"),
                        cover_png=item["cover_png"].replace("_v2-cover.png", "_v3-cover.png")))
    return out

def build(item):
    build_reel(item["slides"], os.path.join(ROOT, item["video"]), os.path.join(ROOT, item["cover_png"]))
    return item["date"], item["time"], item["slug"]

if __name__ == "__main__":
    items = v3_items(sys.argv[1], sys.argv[2])
    if len(sys.argv) > 3:
        items = [i for i in items if i["slug"] == sys.argv[3]]
    with Pool(4) as pool:
        for r in pool.imap_unordered(build, items):
            print("built", *r, flush=True)
