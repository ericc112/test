"""Daily resale check: the price limits, plus PropertyRoom lots under them that close in the next day.

    python3 -m watcher.deals [--photos DIR]

Used by the scheduled check in DAILY_DEALS.md. `pay` is the most to spend in total, with tax and shipping.
It leaves about $40 on a low-end sale after a 10% selling fee, $5 of supplies and a 15% cushion for duds.
"""
import argparse
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import feed
from .scan import save_photo

# typical = median Mercari sold price, checked Dec 23 2026 (n = sales counted): plain working consoles only, since
# modded, special-edition and "New" models sell for more. Update as your own sales come in.
# Of those listed 8 to 16 days earlier, 24 of 38 PSP 3000s and 22 of 33 3DS XLs had sold.
# Left out for slow turnover: small Canon cameras, about 2 of each model sold a month.
ITEMS = [
    {"name": "Nintendo 3DS XL", "match": r"\b3ds\s?xl\b", "typical": 198, "n": 6, "pay": 75, "floor": 35},
    {"name": "Sony PSP 3000", "match": r"\bpsp\b.*\b300\d\b|\b300\d\b.*\bpsp\b", "typical": 150, "n": 12, "pay": 60, "floor": 25},
]
MAYBE = re.compile(r"\bpsp\b|playstation portable|\b3ds\b", re.I)
JUNK = re.compile(r"\bparts\b|broken|not working|untested|locked|damaged|replacement|no console|\bplate\b|\bfor (sony|nintendo)\b", re.I)
# An accessory on its own, as opposed to a console sold with one.
ACCESSORY = re.compile(r"\b(case|charger|battery|manual|cable|strap|shell|cover|lens|games?|mount)\b", re.I)
WHOLE = re.compile(r"\b(console|system|bundle|with)\b|w/|\+", re.I)
QUERIES = ["psp", "playstation portable", "nintendo 3ds", "handheld game console"]
SHIPPING, TAX = 15.0, 0.0825  # shipping is a guess: each PropertyRoom lot page shows its own


def is_junk(title):
    return bool(JUNK.search(title) or (ACCESSORY.search(title) and not WHOLE.search(title)))


def find(title):
    """The item a title names, or None. Junk (parts, accessories, untested) never matches."""
    if is_junk(title):
        return None
    return next((i for i in ITEMS if re.search(i["match"], title, re.I)), None)


def max_bid(item, shipping=SHIPPING):
    return max(0, int((item["pay"] - shipping) / (1 + TAX)))


def sell_plan(item):
    """Asking price on day 0, after 7 days and after 12, so nothing is held much past two weeks."""
    return [round(item["typical"] * x) for x in (1, 0.85, 0.75)]


def pick(lots, now, hours=26):
    """[(kind, lot, item)]: DEAL = named model still under its max bid; LOOK = right kind of thing, model not stated."""
    out = []
    for lot in sorted(lots, key=lambda x: x["ends_at"]):
        if lot["source"] != "property_room" or not 0 < lot["ends_at"] - now < hours * 3600:
            continue
        item, price = find(lot["title"]), lot["bid"] or 0
        if item and price < max_bid(item):
            out.append(("DEAL", lot, item))
        elif not item and MAYBE.search(lot["title"]) and not is_junk(lot["title"]) and price < max(map(max_bid, ITEMS)):
            out.append(("LOOK", lot, None))
    return out


def main():
    p = argparse.ArgumentParser(prog="watcher.deals")
    p.add_argument("--photos", help="save each lot's photo in this folder")
    a = p.parse_args()
    print("LIMITS (total to pay, with tax and shipping)")
    for i in ITEMS:
        print(f"  {i['name']}: pay at most ${i['pay']}, typical sale ${i['typical']} ({i['n']} sales), ignore asks under ${i['floor']}")
        print("    sell plan: list at ${}, cut to ${} after 7 days, ${} after 12".format(*sell_plan(i)))
    now, lots = time.time(), {}
    try:
        with ThreadPoolExecutor(4) as pool:
            for rows in pool.map(lambda q: feed.search(q, now), QUERIES):
                lots.update({x["id"]: x for x in rows})
    except feed.FeedError as e:
        sys.exit(f"PROPERTYROOM CHECK FAILED: {e}")
    rows = pick(lots.values(), now)
    print(f"PROPERTYROOM OK: {len(lots)} lots checked, {len(rows)} to raise")
    if a.photos:
        Path(a.photos).mkdir(parents=True, exist_ok=True)
    for n, (kind, lot, item) in enumerate(rows):
        cap = f"max bid ${max_bid(item)} for a {item['name']}" if item else "model not stated: open the photo"
        print(f"{kind} {lot['title']}\n  ${lot['bid'] or 0:g} now, {cap} | closes "
              f"{time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(lot['ends_at']))}\n  {lot['url']}")
        if a.photos:
            print(f"  photo: {save_photo(lot, a.photos, n) or 'not available'}")


if __name__ == "__main__":
    main()
