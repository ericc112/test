"""The profit math and the signal. Pure functions: nothing here touches the network or the disk."""
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).parent
PRICES = json.loads((HERE / "prices.json").read_text())
ZIP3 = json.loads((HERE / "zip3.json").read_text())
MODELS = {m["key"]: m for m in PRICES["models"]}

DEFAULTS = {
    "zip": "", "radius_miles": 12,  # about a 20-minute drive
     "api_key": "",
    "spend_cap": 150.0,          # most you can have tied up in bids and wins
    "haggle_pct": 30.0,          # expected sale price = asking price minus this
    "lowball_pct": 45.0,         # a stubborn buyer pays asking price minus this
    "min_return_pct": 100.0,     # profit wanted on a typical sale, as % of everything spent
    "min_profit": 40.0,          # per chair, still left even on a lowball sale
    "prep_cost": 15.0,           # per chair: cleaning, parts, local gas
    "free_miles": 50.0,          # round-trip miles already covered by prep_cost
    "cost_per_mile": 0.20,       # beyond that
    "tax_pct": 8.0,
    "bid_window_min": 10.0,      # BID NOW starts this long before closing
    "scan_hours": 6.0,
    "monthly_calls": 1000,       # BidProwl free plan
}

# Buyer's premium. True = seen on that site's own listings; False = a cautious guess, check the lot page.
PREMIUM = {"govdeals": (12.5, True), "public_surplus": (10.0, True)}
PREMIUM_GUESS = 18.0

BAD_CONDITION = {"damaged", "broken", "parts", "salvage"}


def _re(key):
    return re.compile(PRICES[key], re.I)


CHAIR, BRAND, EXCLUDE = _re("chair"), _re("brand"), _re("exclude")


def is_candidate(lot):
    """Worth showing at all: some kind of desk chair, not a lounge chair, cushion or wheelchair."""
    t = lot["title"]
    return bool(CHAIR.search(t)) and not EXCLUDE.search(t)


def find_model(title):
    return next((m for m in PRICES["models"] if re.search(m["match"], title, re.I)), None)


def find_quantity(lot):
    """(count, sure). The feed's own count wins, then a number in the title."""
    if lot.get("quantity"):
        return int(lot["quantity"]), True
    t = lot["title"]
    m = (re.search(r"^\s*\((\d{1,3})\)", t) or re.search(r"\b(?:lot|set) of \(?(\d{1,3})\b", t, re.I)
         or re.search(r"\b(?:qty|quantity)\W{0,3}(\d{1,3})\b", t, re.I) or re.search(r"\((\d{1,3}) total\)", t, re.I)
         or re.match(r"\s*(\d{1,3})\s*[-x]?\s+(?=\D)", t))
    if m and 0 < int(m[1]) <= 200:
        return int(m[1]), True
    return 1, not re.search(r"\bchairs\b|\bset\b|\blot\b", t, re.I)


def miles_between(zip_a, zip_b):
    """Rough one-way driving miles between two ZIPs (3-digit area centres, +20% for roads)."""
    a, b = ZIP3.get(str(zip_a or "")[:3]), ZIP3.get(str(zip_b or "")[:3])
    if not a or not b:
        return None
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return round(3959 * 2 * math.asin(math.sqrt(h)) * 1.2)


def work_out(ask, qty, premium_pct, miles, s):
    """Every number behind the max bid."""
    sale = ask * (1 - s["haggle_pct"] / 100) * qty
    low_sale = ask * (1 - max(s["lowball_pct"], s["haggle_pct"]) / 100) * qty
    prep = s["prep_cost"] * qty
    trip = max(0.0, 2 * (miles or 0) - s["free_miles"]) * s["cost_per_mile"]
    fees = (1 + premium_pct / 100) * (1 + s["tax_pct"] / 100)
    limit_typical = sale / (1 + s["min_return_pct"] / 100)
    limit_low = max(0.0, low_sale - s["min_profit"] * qty)
    budget = min(limit_typical, limit_low)
    top = math.floor((budget - prep - trip) / fees + 1e-9)
    return {"ask": ask, "qty": qty, "sale": round(sale, 2), "low_sale": round(low_sale, 2),
            "limit_typical": round(limit_typical, 2), "limit_low": round(limit_low, 2), "prep": round(prep, 2), "trip": round(trip, 2),
            "miles": miles, "premium_pct": premium_pct, "tax_pct": s["tax_pct"], "fees": round(fees, 4),
            "budget": round(budget, 2), "max_bid": max(0, top)}


def outcome(m, bid):
    """Cost and profit if you win at this bid."""
    cost = bid * m["fees"] + m["prep"] + m["trip"]
    profit = m["sale"] - cost
    return {"bid": bid, "cost": round(cost, 2), "profit": round(profit, 2), "low_profit": round(m["low_sale"] - cost, 2),
            "return_pct": round(100 * profit / cost) if cost else 0}


def evaluate(lot, ov, s, now, cap_left):
    """Signal, reason and math for one lot. `ov` holds what the user typed for it."""
    status = ov.get("status", "")
    model = MODELS.get(ov.get("model")) if ov.get("model") else find_model(lot["title"])
    qty, qty_sure = find_quantity(lot)
    if ov.get("qty"):
        qty, qty_sure = int(ov["qty"]), True
    prem, prem_sure = PREMIUM.get(lot["source"], (PREMIUM_GUESS, False))
    if lot.get("premium_pct") is not None:
        prem, prem_sure = lot["premium_pct"], True
    if ov.get("premium_pct") is not None:
        prem, prem_sure = ov["premium_pct"], True
    miles = ov["miles"] if ov.get("miles") is not None else miles_between(s["zip"], lot.get("zip"))
    if lot.get("within") and miles is not None and ov.get("miles") is None:
        miles = min(miles, round(lot["within"] * 1.2))  # the feed measured it; our ZIP-area estimate is rougher
    price, price_at, typed = lot.get("bid"), lot.get("seen_at", now), False
    if ov.get("live_bid") is not None and ov.get("live_at", 0) >= price_at:
        price, price_at, typed = ov["live_bid"], ov["live_at"], True

    left = lot["ends_at"] - now
    warn = []
    out = {"model": model["key"] if model else "", "model_name": model["name"] if model else "", "price": price,
           "price_at": price_at, "price_typed": typed, "left": left, "status": status, "warn": warn,
           "bid_at": lot["ends_at"] - s["bid_window_min"] * 60, "math": None, "now": None, "at_max": None}

    def done(signal, reason):
        return {**out, "signal": signal, "reason": reason}

    if model:
        m = work_out(ov.get("ask") or model["ask"], qty, prem, miles, s)
        m["basis"] = "your price" if ov.get("ask") else model["basis"]
        m["profit_max"] = m["max_bid"]
        # A bid you already placed is counted in what's tied up, so the cap must not shrink it again.
        if not status:
            m["max_bid"] = min(m["max_bid"], max(0, math.floor(cap_left / m["fees"] + 1e-9)))
        out.update(math=m, now=outcome(m, price or 0), at_max=outcome(m, m["max_bid"]))
        if not qty_sure:
            warn.append("Count not stated: math assumes 1 chair. Check the photos.")
        if not prem_sure:
            warn.append(f"Buyer's premium of {prem:g}% is a guess. Check the lot page.")
        if miles is None:
            warn.append("Drive cost not included. Add your ZIP in Settings.")

    if status == "won":
        return done("WON", "Yours. List it on the Sell tab.")
    if left <= 0:
        return done("CLOSED", "Did you win it?" if status == "placed" else "Bidding is over.")
    if status == "placed":
        return done("PLACED", "Your bid is counted in your spending total.")
    if not model:
        if miles is not None and miles > s["radius_miles"] * 1.2:
            return done("SKIP", f"Too far: about {miles:g} miles each way. Your limit is in Settings.")
        if re.search(r"\bleap\b", lot["title"], re.I):
            return done("LOOK", "Leap, version not stated: a V2 asks about $239, a V1 about $80. Check, then pick it below.")
        hint = lot.get("brand_hint")
        if hint and not BRAND.search(lot["title"]):
            return done("LOOK", f"The title doesn't say it, but the description matches {hint}. Check the photos, then pick the model.")
        return done("LOOK", "Model not stated. Check the photos, then pick it below to get a max bid.")
    if miles is not None and miles > s["radius_miles"] * 1.2:
        return done("SKIP", f"Too far: about {miles:g} miles each way. Your limit is in Settings.")
    if lot.get("condition") in BAD_CONDITION and not ov.get("model"):
        return done("SKIP", f"Seller's condition: {lot['condition']}.")
    if m["profit_max"] < 1:
        return done("SKIP", f"Not worth the effort: a lowball buyer would leave you under ${s['min_profit'] * qty:g} at any price.")
    # A fixed price has no bidding war to wait out.
    if lot.get("buy_now") and lot["buy_now"] <= m["max_bid"]:
        out["buy"] = outcome(m, lot["buy_now"])
        return done("BUY", "The Buy It Now price is under your max bid, so there's no need to wait.")
    if (price or 0) >= m["profit_max"]:
        return done("SKIP", f"Price is at or past your ${m['profit_max']} max.")
    if (price or 0) >= m["max_bid"]:
        return done("SKIP", "Winning this would go over your spending cap.")
    if left > s["bid_window_min"] * 60:
        return done("WAIT", "Profitable at this price. Bidding early only pushes the price up.")
    return done("BID", f"Enter ${m['max_bid']} as your max bid now.")


ORDER = {"BID": 0, "BUY": 0, "WAIT": 1, "PLACED": 2, "LOOK": 3, "WON": 4, "CLOSED": 5, "SKIP": 6}


def spent(lots, overrides, s):
    """Money tied up: what you paid for wins, plus the most each placed bid could cost with fees."""
    total = 0.0
    for lid, ov in overrides.items():
        if ov.get("status") == "won":  # money comes back as chairs sell
            qty = int(ov.get("qty") or (find_quantity(lots[lid])[0] if lid in lots else 1))
            unsold = max(0, qty - len(ov.get("sale", {}).get("sold", [])))
            total += (ov.get("paid") or 0) * unsold / qty
        elif ov.get("status") == "placed" and lid in lots:
            prem = ov.get("premium_pct")
            if prem is None:
                prem = lots[lid].get("premium_pct")
            if prem is None:
                prem = PREMIUM.get(lots[lid]["source"], (PREMIUM_GUESS, False))[0]
            total += (ov.get("placed_bid") or 0) * (1 + prem / 100) * (1 + s["tax_pct"] / 100)
    return round(total, 2)
