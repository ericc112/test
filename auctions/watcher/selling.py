"""The selling side: a listing ready to paste, the checks before posting, and the real profit after."""
import math

STALE_DAYS = 7  # since it was posted, or since the last price change
CHECKS = [("label", "Model label under the seat matches the listing"),
          ("works", "Height, tilt, arms and all wheels tested"),
          ("photos", "At least 4 of your own photos: front, side, label, any wear"),
          ("condition", "Wear or damage written in the condition box")]


def plan(lot, ov, r, s, now):
    """Everything the Sell tab shows for one won lot."""
    sale = ov.get("sale", {})
    m = r["math"] or {}
    qty = int(m.get("qty") or ov.get("qty") or 1)
    ask = sale.get("price") or m.get("ask")
    cost = (ov.get("paid") or 0) + m.get("prep", 0) + m.get("trip", 0)
    never_below = math.ceil(cost / qty + s["min_profit"])
    accept = max(never_below, round(ask * (1 - s["haggle_pct"] / 100))) if ask else never_below
    sold = sale.get("sold", [])
    listed_at = sale.get("listed_at")
    days = int((now - listed_at) / 86400) if listed_at else None
    checks = [{"key": k, "text": t, "ok": bool(sale.get("condition", "").strip()) if k == "condition" else bool(sale.get(k))}
              for k, t in CHECKS]
    problems = [] if ask else ["Pick the model or type an asking price."]
    if ask and ask < never_below:
        problems.append(f"Asking price is under your floor of ${never_below}.")
    if not ov.get("paid"):
        problems.append("Type what you paid, fees included, or the profit will be wrong.")
    stage = "SOLD" if len(sold) >= qty else "LISTED" if listed_at else "TO LIST"
    income = sum(x["price"] - x["fee"] for x in sold)
    return {"stage": stage, "qty": qty, "sold": len(sold), "ask": ask, "accept": accept, "never_below": never_below,
            "cost": round(cost, 2), "income": round(income, 2),
            # Profit on chairs already sold, against their share of the cost.
            "profit": round(income - cost * len(sold) / qty, 2),
            "checks": checks, "problems": problems, "ready": not problems and all(c["ok"] for c in checks), "days": days,
            "stale": stage == "LISTED" and now - max(listed_at, sale.get("priced_at") or 0) >= STALE_DAYS * 86400,
            "new_ask": max(never_below, round(ask * 0.85)) if ask else None,
            "title": listing_title(r, qty), "text": listing_text(r, sale, qty)}


def listing_title(r, qty):
    name = (r["model_name"] or "Office chair").replace(" (classic)", "").replace(" (1st gen)", "")
    return f"{name} ergonomic office chair" + (f" ({qty} available)" if qty > 1 else "")


def listing_text(r, sale, qty):
    """Only says what you've confirmed: untested or unlabelled chairs don't get described as working."""
    name = (r["model_name"] or "Office chair").replace(" (classic)", "").replace(" (1st gen)", "")
    lines = [f"Used {name} ergonomic office chair."]
    if sale.get("works"):
        lines.append("Height, tilt, arms and wheels all tested and working.")
    if sale.get("condition", "").strip():
        lines.append("Condition: " + sale["condition"].strip())
    if qty > 1:
        lines.append(f"{qty} available, price is per chair. Discount if you take 2 or more.")
    lines.append("Local pickup. You're welcome to sit in it before you buy. Cash or Zelle in person.")
    return "\n".join(lines)
