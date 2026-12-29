# Lesetest nach Konto-Verifizierung 29.12.2026
"""Meta-API Verbindungstest: prueft den Token und schreibt die Konto-IDs nach meta/verbindung.json.
Postet nichts."""
import json, os, sys, urllib.parse, urllib.request

API = "https://graph.facebook.com/v23.0"
TOKEN = os.environ.get("META_ACCESS_TOKEN", "")


def get(path, **params):
    params["access_token"] = TOKEN
    url = f"{API}/{path}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = json.loads(e.read() or b"{}")
        return {"error": body.get("error", {"message": str(e)})}


def main():
    if not TOKEN:
        sys.exit("META_ACCESS_TOKEN fehlt")
    out = {"ok": False}
    me = get("me", fields="id,name")
    out["systemnutzer"] = me
    perms = get("me/permissions")
    out["berechtigungen"] = sorted(p["permission"] for p in perms.get("data", []) if p.get("status") == "granted")
    pages = get("me/accounts", fields="id,name,instagram_business_account{id,username,followers_count}")
    out["seiten"] = [
        {"page_id": p["id"], "page_name": p["name"],
         "instagram": p.get("instagram_business_account")}
        for p in pages.get("data", [])
    ]
    if "error" in pages:
        out["seiten_fehler"] = pages["error"].get("message")
    for s in out["seiten"]:
        ig = s.get("instagram")
        if ig:
            lim = get(f"{ig['id']}/content_publishing_limit", fields="config,quota_usage")
            s["instagram"]["publish_limit"] = lim.get("data", lim)
    out["ok"] = "error" not in me and any(s.get("instagram") for s in out["seiten"])
    os.makedirs("meta", exist_ok=True)
    with open("meta/verbindung.json", "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
