"""One scan for a scheduled cloud check: prints what's worth an alert, then exits. Keeps no state.

    python3 -m watcher.scan --zip 00000 [--radius 12] [--cap 150] [--photos DIR] [--model ID=aeron]

Run it once a day. A lot is raised once, on the last scan before it closes. ALERT lines have a max bid. LOOK lines need someone to open the photo and name the model.
"""
import argparse
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import feed, pricing

DAY = 26 * 3600  # a day plus slack, so a late run doesn't leave a gap


def pick(lots, s, now, models=None):
    """[(kind, lot, result)] for lots worth raising, soonest first."""
    out = []
    for lot in sorted(lots, key=lambda x: x["ends_at"]):
        ov = {"model": models[lot["id"]]} if models and lot["id"] in models else {}
        r = pricing.evaluate(lot, ov, s, now, s["spend_cap"])
        kind = {"BID": "ALERT", "BUY": "ALERT", "WAIT": "ALERT", "LOOK": "LOOK"}.get(r["signal"])
        if kind and (ov or lot["ends_at"] - now < DAY):
            out.append((kind, lot, r))
    return out


def fetch(s, now):
    found = {}
    with ThreadPoolExecutor(5) as pool:
        for rows in pool.map(lambda q: feed.search(q, now, s["api_key"], s["zip"], s["radius_miles"]),
                             pricing.PRICES["queries"]):
            for lot in rows:
                if pricing.is_candidate(lot):
                    hint = lot["brand_hint"] or found.get(lot["id"], {}).get("brand_hint", "")
                    found[lot["id"]] = {**lot, "brand_hint": hint}
    return list(found.values())


def save_photo(lot, folder, n):
    try:
        req = urllib.request.Request(lot["image"], headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            data = r.read()
        path = Path(folder) / f"{n:02d}.jpg"
        path.write_bytes(data)
        return str(path) if data else ""
    except (OSError, ValueError):
        return ""


def line(kind, lot, r):
    price = "no bids yet" if r["price"] is None else f"${r['price']:g} now"
    text = [f"{kind} {lot['title']}", f"  id {lot['id']} | {lot['source_name']} | {lot['city']}, {lot['state']}"
            f" | about {r['math']['miles'] if r['math'] else pricing.miles_between(lot['my_zip'], lot['zip'])} miles away",
            f"  {price} | closes {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(lot['ends_at']))} | {lot['url']}"]
    if r["math"]:
        top = r["at_max"]
        text.append(f"  {r['model_name']} | MAX BID ${top['bid']} | profit at max: ${top['profit']:.0f} typical, "
                    f"${top['low_profit']:.0f} if the buyer lowballs")
    text += [f"  note: {w}" for w in r["warn"]]
    return "\n".join(text)


def main():
    p = argparse.ArgumentParser(prog="watcher.scan")
    p.add_argument("--zip", required=True)
    p.add_argument("--radius", type=float, default=pricing.DEFAULTS["radius_miles"])
    p.add_argument("--cap", type=float, default=pricing.DEFAULTS["spend_cap"])
    p.add_argument("--photos", help="save photos of LOOK lots in this folder")
    p.add_argument("--model", action="append", default=[], metavar="ID=MODEL",
                   help="name the chair in a lot: " + ", ".join(pricing.MODELS))
    a = p.parse_args()
    models = dict(m.rsplit("=", 1) for m in a.model)
    bad = [m for m in models.values() if m not in pricing.MODELS]
    if bad:
        p.error(f"unknown model {bad[0]}; use one of: {', '.join(pricing.MODELS)}")
    s, now = {**pricing.DEFAULTS, "zip": a.zip, "radius_miles": a.radius, "spend_cap": a.cap}, time.time()
    try:
        lots = [{**x, "my_zip": a.zip} for x in fetch(s, now)]
    except feed.FeedError as e:
        sys.exit(f"SCAN FAILED: {e}")
    rows = pick(lots, s, now, models)
    looks = [x[1] for x in rows if x[0] == "LOOK"]
    photos = {}
    if a.photos and looks:
        Path(a.photos).mkdir(parents=True, exist_ok=True)
        with ThreadPoolExecutor(8) as pool:
            photos = dict(zip([x["id"] for x in looks], pool.map(lambda t: save_photo(t[1], a.photos, t[0]), enumerate(looks))))
    print(f"SCAN OK: {len(lots)} chair lots within {a.radius:g} miles, "
          f"{sum(x[0] == 'ALERT' for x in rows)} to alert, {len(looks)} to look at")
    for row in rows:
        print(line(*row))
        if row[0] == "LOOK":
            print(f"  photo: {photos.get(row[1]['id']) or 'not available'}")


if __name__ == "__main__":
    main()
