"""BidProwl's public API (31 auction sites in one feed). Documented at https://bidprowl.com/developers.

Their terms ban scraping the site but allow this API, so this is the only place lots come from.
"""
import json
import re
import urllib.error
import urllib.request
from datetime import datetime

URL = "https://bidprowl.com/api/v1/mcp"


class FeedError(Exception):
    pass


def _call(tool, args, key):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": args}}
    head = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
            "User-Agent": "auction-watcher/1.0"}
    if key:
        head["Authorization"] = f"Bearer {key}"
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, json.dumps(body).encode(), head), timeout=25) as r:
            text = r.read().decode()
    except urllib.error.HTTPError as e:
        raise FeedError("BidProwl rejected the API key." if e.code in (401, 403) else
                        "Monthly or per-minute call limit reached." if e.code == 429 else
                        f"BidProwl answered with error {e.code}.") from e
    except OSError as e:
        raise FeedError("Couldn't reach BidProwl. Check your internet connection.") from e
    try:
        m = re.search(r"^data: (.*)$", text, re.M)
        reply = json.loads(m[1] if m else text)
        data = json.loads(reply["result"]["content"][0]["text"])
    except (KeyError, IndexError, TypeError, ValueError) as e:
        raise FeedError("BidProwl sent an answer this app can't read.") from e
    if isinstance(data, dict) and data.get("error"):
        raise FeedError(str(data["error"]))
    return data


def parse_time(iso):
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp()


def to_lot(x, now, brand_hint=""):
    cents = x.get("current_bid_cents")
    if cents is None:
        cents = x.get("starting_bid_cents")
    return {"id": x["id"], "title": re.sub(r"\s+", " ", x.get("title") or "").strip(), "source": x.get("source") or "",
            "source_name": x.get("source_name") or x.get("source") or "", "city": x.get("city") or "",
            "state": x.get("state") or "", "zip": x.get("zip") or "", "bid": None if cents is None else cents / 100,
            "buy_now": x["buy_now_cents"] / 100 if x.get("buy_now_cents") else None, "bids": x.get("num_bids"), "quantity": x.get("quantity"), "condition": x.get("condition_grade"),
            "image": x.get("image_url") or "", "url": x.get("source_url") or x.get("bidprowl_url") or "",
            "ends_at": parse_time(x["end_date"]), "active": x.get("status") == "active", "seen_at": now,
            "brand_hint": brand_hint}


def search(query, now, key="", zip_code="", radius=100):
    args = {"query": query, "limit": 50, "sort": "ending_soon"}
    if zip_code:
        args.update(zip=zip_code, radius_miles=int(min(300, max(1, radius))))
    hint = query.title() if query in ("herman miller", "steelcase") else ""
    rows = _call("search_listings", args, key).get("listings", [])
    lots = [to_lot(x, now, hint) for x in rows if x.get("end_date")]
    return [{**lot, "within": args.get("radius_miles")} for lot in lots if lot["active"]]


def get(lot_id, now, key=""):
    x = _call("get_listing", {"id": lot_id}, key)
    return to_lot(x.get("listing", x), now)
