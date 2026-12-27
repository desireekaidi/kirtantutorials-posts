"""Postet ein Reel (optional als Trial Reel) ueber die Instagram Graph API.
Liest den Auftrag aus der JSON-Datei im ersten Argument und schreibt das Ergebnis
nach <datei>.result.json. Bereits gepostete Auftraege werden uebersprungen."""
import json, os, sys, time, urllib.parse, urllib.request

API = "https://graph.facebook.com/v23.0"
TOKEN = os.environ["META_ACCESS_TOKEN"]


def call(method, path, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
    if method == "GET":
        req = urllib.request.Request(f"{url}?{data.decode()}")
    else:
        req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = json.loads(e.read() or b"{}")
        raise SystemExit(f"API-Fehler bei {path}: {body.get('error', body)}")


def main(job_path):
    result_path = job_path.replace(".json", ".result.json")
    if os.path.exists(result_path) and json.load(open(result_path)).get("media_id"):
        print("Schon gepostet, nichts zu tun.")
        return
    job = json.load(open(job_path))
    ig = job["ig_user_id"]
    params = {"media_type": "REELS", "video_url": job["video_url"], "caption": job["caption"]}
    if job.get("cover_url"):
        params["cover_url"] = job["cover_url"]
    if job.get("trial"):
        params["trial_params"] = json.dumps({"graduation_strategy": job.get("graduation", "MANUAL")})
    container = call("POST", f"{ig}/media", **params)["id"]
    print("Container:", container)
    for _ in range(60):
        st = call("GET", container, fields="status_code,status")
        print("Status:", st.get("status_code"))
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            raise SystemExit(f"Verarbeitung fehlgeschlagen: {st}")
        time.sleep(10)
    else:
        raise SystemExit("Zeitueberschreitung bei der Verarbeitung")
    media_id = call("POST", f"{ig}/media_publish", creation_id=container)["id"]
    info = call("GET", media_id, fields="permalink,timestamp,media_product_type")
    out = {"media_id": media_id, **info, "trial": bool(job.get("trial"))}
    json.dump(out, open(result_path, "w"), indent=2)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
