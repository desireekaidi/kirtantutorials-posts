"""Holt alle Instagram-Medien mit Statistiken und schreibt meta/insights.json. Postet nichts."""
import json, os, urllib.parse, urllib.request

API = "https://graph.facebook.com/v23.0"
TOKEN = os.environ["META_ACCESS_TOKEN"]
IG = "17841429869060293"


def get(url_or_path, **params):
    if url_or_path.startswith("http"):
        url = url_or_path
    else:
        params["access_token"] = TOKEN
        url = f"{API}/{url_or_path}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {"error": json.loads(e.read() or b"{}").get("error", {})}


def main():
    fields = "id,caption,media_type,media_product_type,timestamp,permalink,like_count,comments_count,is_shared_to_feed"
    page = get(f"{IG}/media", fields=fields, limit=100)
    items = []
    while True:
        if "error" in page:
            print("Fehler Liste:", page["error"]); break
        items += page.get("data", [])
        nxt = page.get("paging", {}).get("next")
        if not nxt or len(items) > 2000:
            break
        page = get(nxt)
    metrics_reel = "views,reach,saved,shares,total_interactions,ig_reels_avg_watch_time,ig_reels_video_view_total_time"
    metrics_other = "views,reach,saved,shares,total_interactions"
    for it in items:
        m = metrics_reel if it.get("media_product_type") == "REELS" else metrics_other
        ins = get(f"{it['id']}/insights", metric=m)
        if "error" in ins:
            ins = get(f"{it['id']}/insights", metric="views,reach,saved,shares")
        it["insights"] = {d["name"]: (d.get("values") or [{}])[0].get("value") for d in ins.get("data", [])}
        if "error" in ins:
            it["insights_error"] = ins["error"].get("message")
    acct = get(IG, fields="username,followers_count,media_count")
    os.makedirs("meta", exist_ok=True)
    json.dump({"account": acct, "media": items}, open("meta/insights.json", "w"), indent=1, ensure_ascii=False)
    print(len(items), "Medien")


if __name__ == "__main__":
    main()
