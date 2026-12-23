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

# typical = median Mercari sold price, checked Dec 23 2026 (n = sales counted): working items only, and for consoles
# only plain ones, since modded, special-edition and "New" models sell for more. Update as your own sales come in.
# slow = about 2 sold a month on Mercari; the consoles mostly sold within two weeks of being listed.
ITEMS = [
    {"name": "Nintendo 3DS XL", "match": r"\b3ds\s?xl\b", "typical": 198, "n": 6, "pay": 75, "floor": 35, "slow": False},
    {"name": "Sony PSP 3000", "match": r"\bpsp\b.*\b300\d\b|\b300\d\b.*\bpsp\b", "typical": 150, "n": 12, "pay": 60, "floor": 25, "slow": False},
    {"name": "Canon SD1000", "match": r"\bsd\s?1000\b", "typical": 140, "n": 22, "pay": 45, "floor": 10, "slow": True},
    {"name": "Canon SD1200", "match": r"\bsd\s?1200\b", "typical": 140, "n": 24, "pay": 50, "floor": 10, "slow": True},
    {"name": "Canon SD780", "match": r"\bsd\s?780\b", "typical": 123, "n": 25, "pay": 25, "floor": 8, "slow": True},
]
MAYBE = re.compile(r"canon.*(powershot|elph|digital camera)|\bpsp\b|playstation portable|\b3ds\b", re.I)
JUNK = re.compile(r"\bparts\b|broken|not working|untested|locked|damaged|replacement|no console|\bplate\b|\bfor (canon|sony|nintendo)\b", re.I)
# An accessory on its own, as opposed to a camera sold with one.
ACCESSORY = re.compile(r"\b(case|charger|battery|manual|cable|strap|shell|cover|lens|games?|mount)\b", re.I)
WHOLE = re.compile(r"\b(camera|console|system|bundle|with)\b|w/|\+", re.I)
QUERIES = ["canon powershot", "canon digital camera", "psp", "nintendo 3ds"]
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
        print(f"  {i['name']}: pay at most ${i['pay']}, typical sale ${i['typical']} ({i['n']} sales), ignore asks under ${i['floor']}"
              + (", slow seller" if i["slow"] else ""))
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
