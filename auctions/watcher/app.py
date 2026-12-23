"""Background refresher plus the local web page. Only this computer can open it."""
import json
import os
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import feed, pricing, selling

HERE = Path(__file__).parent
CLOSED_KEEP = 3600  # keep a finished lot on screen for an hour


def data_file():
    base = os.environ.get("AUCTION_DATA") or (
        Path(os.environ["LOCALAPPDATA"]) / "AuctionWatcher" if os.environ.get("LOCALAPPDATA")
        else Path.home() / ".auction-watcher")
    Path(base).mkdir(parents=True, exist_ok=True)
    return Path(base) / "state.json"


def refresh_every(left):
    """Seconds between checks of one lot, by time left. None = the regular scan is enough."""
    if left > 6 * 3600:
        return None
    if left > 3600:
        return 3600
    if left > 600:
        return 600
    return 60


class Watcher:
    def __init__(self, path=None, source=feed, clock=time.time):
        self.path, self.feed, self.clock = Path(path or data_file()), source, clock
        self.lock = threading.RLock()
        self.wake = threading.Event()
        self.error, self.scanning = "", False
        saved = json.loads(self.path.read_text()) if self.path.exists() else {}
        self.settings = {**pricing.DEFAULTS, **saved.get("settings", {})}
        self.lots = saved.get("lots", {})
        self.mine = saved.get("mine", {})        # what the user typed, by lot id
        self.calls = saved.get("calls", {})
        self.last_scan = saved.get("last_scan", 0)
        if not saved:
            for x in json.loads((HERE / "starter_lots.json").read_text()):
                self.lots[x["id"]] = x

    def save(self):
        with self.lock:
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps({"settings": self.settings, "lots": self.lots, "mine": self.mine,
                                       "calls": self.calls, "last_scan": self.last_scan}))
            tmp.replace(self.path)

    # --- the call allowance -------------------------------------------------
    def month(self):
        return time.strftime("%Y-%m", time.gmtime(self.clock()))

    def calls_left(self):
        return max(0, int(self.settings["monthly_calls"]) - self.calls.get(self.month(), 0))

    def _take_calls(self, n):
        with self.lock:
            if self.calls_left() < n:
                self.error = "This month's lookups are used up. Type live prices in by hand, or raise the limit in Settings."
                return False
            self.calls = {self.month(): self.calls.get(self.month(), 0) + n}
            return True

    def _refund(self, n):
        """Failed lookups don't use up the allowance."""
        if n:
            self.calls[self.month()] = max(0, self.calls.get(self.month(), 0) - n)

    # --- refreshing ---------------------------------------------------------
    def scan(self):
        """All searches at once, so a full scan takes about as long as the slowest one."""
        queries = pricing.PRICES["queries"]
        with self.lock:
            if self.scanning or not self._take_calls(len(queries)):
                return
            self.scanning, s = True, dict(self.settings)
        now, found, errors = self.clock(), {}, []

        def one(q):
            return self.feed.search(q, now, s["api_key"], s["zip"], s["radius_miles"])
        try:
            with ThreadPoolExecutor(len(queries)) as pool:
                for job in [pool.submit(one, q) for q in queries]:
                    try:
                        for lot in job.result():
                            if pricing.is_candidate(lot):
                                hint = lot["brand_hint"] or found.get(lot["id"], {}).get("brand_hint", "")
                                found[lot["id"]] = {**lot, "brand_hint": hint}
                    except feed.FeedError as e:
                        errors.append(str(e))
            with self.lock:
                self._refund(len(errors))
                # after a failure, try again in 10 minutes rather than waiting for the next full scan
                self.last_scan = now - s["scan_hours"] * 3600 + 600 if errors else now
                self.error = errors[0] if errors else ""
                if not errors:  # a complete scan replaces the old one, except lots you added or acted on
                    self.lots = {k: v for k, v in self.lots.items()
                                 if v.get("manual") or self.mine.get(k, {}).get("status") in ("placed", "won")
                                 or (v["ends_at"] <= now and now - v["ends_at"] < CLOSED_KEEP)}
                self.lots.update(found)
                self.mine = {k: v for k, v in self.mine.items() if k in self.lots}
        finally:
            self.scanning = False
        self.save()

    def due(self):
        """Lots close enough to closing, and still worth it, to be re-checked now."""
        now, out = self.clock(), []
        for lot, r in self.results():
            every = refresh_every(r["left"])
            if (not lot.get("manual") and every and r["left"] > -120 and r["signal"] in ("BID", "BUY", "WAIT", "PLACED")
                    and now - lot["seen_at"] >= every):
                out.append(lot["id"])
        return out

    def refresh(self, lot_id):
        if not self._take_calls(1):
            return
        now = self.clock()
        try:
            new = self.feed.get(lot_id, now, self.settings["api_key"])
        except feed.FeedError as e:
            with self.lock:
                self.error = str(e)
                self._refund(1)
                if lot_id in self.lots:
                    self.lots[lot_id]["seen_at"] = now  # wait a full turn before trying again
            return
        with self.lock:
            old = self.lots.get(lot_id, {})
            self.lots[lot_id] = {**new, "brand_hint": old.get("brand_hint", ""), "within": old.get("within")}
            self.error = ""

    def tick(self):
        if self.clock() - self.last_scan >= self.settings["scan_hours"] * 3600 and self.calls_left():
            self.scan()
        due = self.due()
        if due and self.calls_left():
            with ThreadPoolExecutor(8) as pool:
                list(pool.map(self.refresh, due))
            self.save()

    def run(self):
        while True:
            try:
                self.tick()
            except Exception as e:  # keep watching whatever happens; show it on the page
                self.error = f"Refresh failed: {e}"
            self.wake.wait(5)
            self.wake.clear()

    # --- what the page shows ------------------------------------------------
    def results(self):
        with self.lock:
            now, s = self.clock(), self.settings
            cap_left = s["spend_cap"] - pricing.spent(self.lots, self.mine, s)
            rows = [(lot, pricing.evaluate(lot, self.mine.get(k, {}), s, now, cap_left)) for k, lot in self.lots.items()
                    if self.mine.get(k, {}).get("status") != "hidden"]
        rows = [(lot, r) for lot, r in rows if r["left"] > -CLOSED_KEEP or r["status"]]
        # Within a group, soonest first; unclear lots from a good brand come before no-name ones.
        return sorted(rows, key=lambda x: (pricing.ORDER[x[1]["signal"]], x[1]["signal"] == "LOOK" and not (
            x[0]["brand_hint"] or pricing.BRAND.search(x[0]["title"])), x[0]["ends_at"]))

    def state(self):
        rows = self.results()
        with self.lock:
            s = {k: v for k, v in self.settings.items() if k != "api_key"}
            s["has_key"] = bool(self.settings["api_key"])
            return {"now": self.clock(), "settings": s, "error": self.error, "scanning": self.scanning,
                    "last_scan": self.last_scan, "calls_left": self.calls_left(),
                    "spent": pricing.spent(self.lots, self.mine, self.settings),
                    "models": [{"key": m["key"], "name": m["name"]} for m in pricing.PRICES["models"]],
                    "lots": [{**lot, **r, "mine": self.mine.get(lot["id"], {}),
                              "sale": selling.plan(lot, self.mine[lot["id"]], r, self.settings, self.clock())
                              if r["status"] == "won" else None} for lot, r in rows]}

    # --- what the user can change -------------------------------------------
    def set_settings(self, d):
        new = {}
        for k, default in pricing.DEFAULTS.items():
            if k not in d or (k == "api_key" and not d[k]):
                continue
            if isinstance(default, str):
                new[k] = str(d[k]).strip()
            else:
                v = float(d[k])
                if not 0 <= v < 1e6:
                    raise ValueError(f"{k} is out of range")
                new[k] = v
        if new.get("zip") and not (len(new["zip"]) == 5 and new["zip"].isdigit()):
            raise ValueError("ZIP must be 5 digits")
        if max(new.get("haggle_pct", 0), new.get("lowball_pct", 0)) >= 100:
            raise ValueError("Percent under asking must be below 100")
        with self.lock:
            moved = any(k in new and new[k] != self.settings[k] for k in ("zip", "radius_miles"))
            self.settings.update(new)
            if moved:
                self.last_scan = 0
        self.save()
        self.wake.set()

    def set_lot(self, d):
        with self.lock:
            lot_id = d.get("id")
            if lot_id not in self.lots:
                raise ValueError("That lot is no longer listed")
            ov = self.mine.setdefault(lot_id, {})
            for k in ("qty", "ask", "premium_pct", "miles", "live_bid", "paid", "placed_bid"):
                if k in d:
                    v = None if d[k] in ("", None) else float(d[k])
                    if v is not None and not 0 <= v < 1e6:
                        raise ValueError(f"{k} is out of range")
                    ov[k] = v
            if "live_bid" in d:
                ov["live_at"] = self.clock()
            if "model" in d:
                if d["model"] and d["model"] not in pricing.MODELS:
                    raise ValueError("Unknown model")
                ov["model"] = d["model"]
            if "status" in d:
                if d["status"] not in ("", "placed", "won", "hidden"):
                    raise ValueError("Unknown status")
                ov["status"] = d["status"]
            check = bool(d.get("check")) and not self.lots[lot_id].get("manual")
        self.save()
        if check:  # you're about to bid: get the newest price the feed has
            threading.Thread(target=self.refresh, args=(lot_id,), daemon=True).start()

    def set_sale(self, d):
        """One step on the Sell tab: update the listing details, mark it posted, or record a paid sale."""
        with self.lock:
            ov = self.mine.get(d.get("id"), {})
            if ov.get("status") != "won":
                raise ValueError("Mark the lot as won first")
            sale = ov.setdefault("sale", {})
            for k in ("label", "works", "photos"):
                if k in d:
                    sale[k] = bool(d[k])
            if "condition" in d:
                sale["condition"] = str(d["condition"])[:500]
            if "price" in d:
                sale["price"] = self._money(d["price"], "Asking price") if d["price"] not in ("", None) else None
                sale["priced_at"] = self.clock()
            if d.get("posted"):
                row = next(x for x in self.state()["lots"] if x["id"] == d["id"])
                if not row["sale"]["ready"]:
                    raise ValueError("Finish the checks first")
                sale["listed_at"] = self.clock()
            if d.get("sold"):
                if not sale.get("listed_at"):
                    raise ValueError("Mark it as posted first")
                if not d.get("paid_in_full"):
                    raise ValueError("Only record a sale once the money is in your hand or your own account")
                sale.setdefault("sold", []).append({"price": self._money(d.get("sold_price"), "Sale price"),
                                                    "fee": self._money(d.get("fee") or 0, "Fee"), "at": self.clock()})
            if d.get("undo_sale") and sale.get("sold"):
                sale["sold"].pop()
        self.save()

    @staticmethod
    def _money(v, name):
        try:
            v = float(v)
        except (TypeError, ValueError):
            raise ValueError(f"{name} must be a number") from None
        if not 0 <= v < 1e6:
            raise ValueError(f"{name} is out of range")
        return v

    def add_lot(self, d):
        title, url = str(d.get("title", "")).strip(), str(d.get("url", "")).strip()
        if not title or not url.startswith(("https://", "http://")):
            raise ValueError("A title and the lot's web address are needed")
        now = self.clock()
        lot_id = "mine-" + uuid.uuid4().hex[:10]
        lot = {"id": lot_id, "title": title[:200], "source": "added", "source_name": "Added by you", "city": "", "state": "",
               "zip": str(d.get("zip", "")).strip(), "bid": float(d.get("bid") or 0), "bids": None, "quantity": None,
               "condition": None, "image": "", "url": url, "ends_at": float(d["ends_at"]), "active": True,
               "seen_at": now, "brand_hint": "", "manual": True,
               "premium_pct": float(d["premium_pct"]) if d.get("premium_pct") not in ("", None) else None}
        with self.lock:
            self.lots[lot_id] = lot
        self.save()


def make_server(w, port):
    page = (HERE / "page.html").read_bytes()
    hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def reply(self, code, body, kind="application/json"):
            self.send_response(code)
            self.send_header("Content-Type", kind + "; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.headers.get("Host") not in hosts:
                return self.reply(403, b"{}")
            if self.path == "/":
                return self.reply(200, page, "text/html")
            if self.path == "/api/state":
                return self.reply(200, json.dumps(w.state()).encode())
            self.reply(404, b"{}")

        def do_POST(self):
            # The custom header can't be sent by another website, so no other page can act for you.
            if self.headers.get("Host") not in hosts or self.headers.get("X-Watcher") != "1":
                return self.reply(403, b"{}")
            try:
                d = json.loads(self.rfile.read(min(int(self.headers.get("Content-Length") or 0), 100_000)) or b"{}")
                if self.path == "/api/settings":
                    w.set_settings(d)
                elif self.path == "/api/lot":
                    w.set_lot(d)
                elif self.path == "/api/sale":
                    w.set_sale(d)
                elif self.path == "/api/add":
                    w.add_lot(d)
                elif self.path == "/api/scan":
                    threading.Thread(target=w.scan, daemon=True).start()
                else:
                    return self.reply(404, b"{}")
            except (ValueError, KeyError, TypeError) as e:
                return self.reply(400, json.dumps({"error": str(e) or "Check that entry"}).encode())
            self.reply(200, b"{}")

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)
