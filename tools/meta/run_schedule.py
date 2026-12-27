"""Zeitplan fuer Instagram-Reels ueber die Graph API (laeuft stuendlich per GitHub Actions).

Liest alle Auftraege aus meta/plan/*.json. Ein Auftrag wird gepostet, wenn seine Zeit
(publish_at) erreicht ist, er noch kein Ergebnis hat und er nicht aelter als MAX_LATE ist.

Sicherungen gegen Sperren:
- hoechstens EIN Post pro Lauf,
- Test-Reels erst ab limits.trials_from und hoechstens limits.trial_per_day pro Tag (Berlin),
- hoechstens limits.max_posts_per_day Posts pro Tag insgesamt,
- lehnt Instagram ein Test-Reel ab (Grenze erreicht), gibt es an diesem Tag keine weiteren Test-Reels,
- jeder Fehler wird gespeichert und NICHT automatisch wiederholt.
"""
import datetime, glob, json, os, sys
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_reel

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BERLIN = ZoneInfo("Europe/Berlin")
MAX_LATE = datetime.timedelta(hours=3)
TRIAL_LIMIT_SUBCODE = 2207078


def result_path(job_path):
    return job_path[:-5] + ".result.json"


def load_results(paths):
    out = {}
    for p in paths:
        r = result_path(p)
        if os.path.exists(r):
            out[p] = json.load(open(r))
    return out


def main():
    now = datetime.datetime.now(datetime.timezone.utc)
    today = now.astimezone(BERLIN).date()
    limits = json.load(open(os.path.join(ROOT, "meta/limits.json")))
    jobs = sorted(p for p in glob.glob(os.path.join(ROOT, "meta/plan/*.json")) if not p.endswith(".result.json"))
    results = load_results(jobs)

    def day_of(p):
        return datetime.datetime.fromisoformat(json.load(open(p))["publish_at"]).astimezone(BERLIN).date()

    done_today = [p for p, r in results.items() if r.get("media_id") and day_of(p) == today]
    trials_today = [p for p in done_today if results[p].get("trial")]
    trial_blocked = any(r.get("status") == "trial_limit" and day_of(p) == today for p, r in results.items())

    for p in jobs:
        if p in results:
            continue
        job = json.load(open(p))
        due = datetime.datetime.fromisoformat(job["publish_at"])
        if due > now:
            continue
        name = os.path.basename(p)
        if now - due > MAX_LATE:
            json.dump({"status": "skipped_late", "checked": now.isoformat()}, open(result_path(p), "w"), indent=2)
            print(f"{name}: zu spaet, uebersprungen")
            continue
        if len(done_today) >= limits.get("max_posts_per_day", 5):
            print(f"{name}: Tagesgrenze erreicht, wartet nicht weiter")
            json.dump({"status": "skipped_day_limit", "checked": now.isoformat()}, open(result_path(p), "w"), indent=2)
            continue
        if job.get("trial"):
            if today.isoformat() < limits.get("trials_from", "9999"):
                print(f"{name}: Test-Reels erst ab {limits.get('trials_from')}")
                json.dump({"status": "skipped_trials_paused", "checked": now.isoformat()}, open(result_path(p), "w"), indent=2)
                continue
            if trial_blocked or len(trials_today) >= limits.get("trial_per_day", 1):
                print(f"{name}: heute keine weiteren Test-Reels")
                json.dump({"status": "skipped_trial_quota", "checked": now.isoformat()}, open(result_path(p), "w"), indent=2)
                continue
        print(f"{name}: wird gepostet")
        try:
            out = post_reel.post(job)
            out["status"] = "posted"
        except post_reel.ApiError as e:
            err = e.error if isinstance(e.error, dict) else {"message": str(e.error)}
            limit = err.get("error_subcode") == TRIAL_LIMIT_SUBCODE
            out = {"status": "trial_limit" if limit else "error", "error": err, "checked": now.isoformat()}
        json.dump(out, open(result_path(p), "w"), ensure_ascii=False, indent=2)
        print(json.dumps(out, ensure_ascii=False, indent=2))
        break  # hoechstens ein Post pro Lauf


if __name__ == "__main__":
    main()
