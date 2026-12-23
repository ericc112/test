import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

from watcher import deals, feed, pricing, scan
from watcher.app import Watcher, make_server, refresh_every

NOW = 1_800_000_000.0


def lot(title="Steelcase Leap V2 Office Chair", **kw):
    return {"id": "a", "title": title, "source": "govdeals", "source_name": "GovDeals", "city": "Gary", "state": "IN",
            "zip": "46402", "bid": 12.0, "bids": 1, "quantity": None, "condition": None, "image": "", "url": "https://x.test/a",
            "ends_at": NOW + 86400, "active": True, "seen_at": NOW, "brand_hint": "", **kw}


def judge(l, ov=None, cap=1000.0, **s):
    return pricing.evaluate(l, ov or {}, {**pricing.DEFAULTS, **s}, NOW, cap)


class Math(unittest.TestCase):
    def test_lowball_buyer_still_leaves_a_decent_profit(self):
        r = judge(lot())  # 239 less 45% = 131.45; less 56 x 1.215 + 15 = 83.04
        self.assertEqual(r["at_max"]["low_profit"], 48.41)
        # A cheap chair that only makes $5-10 off a lowballer is refused even when it's nearly free.
        r = judge(lot("Steelcase Think Task Chair", bid=5))
        self.assertEqual(r["signal"], "SKIP")
        self.assertEqual(judge(lot("Steelcase Leap V1 chair", bid=1))["reason"][:20], "Not worth the effort")

    def test_buy_it_now(self):
        r = judge(lot(buy_now=50.0))
        self.assertEqual((r["signal"], r["buy"]["bid"]), ("BUY", 50.0))
        self.assertEqual(judge(lot(buy_now=57.0))["signal"], "WAIT")

    def test_leap_v2_by_hand(self):
        # 239 x 0.7 = 167.30 sale; half is 83.65; less 15 prep = 68.65; / (1.125 x 1.08) = 56.5
        r = judge(lot())
        self.assertEqual(r["math"]["max_bid"], 56)
        self.assertEqual(r["at_max"]["cost"], round(56 * 1.215 + 15, 2))
        self.assertGreaterEqual(r["at_max"]["return_pct"], 100)

    def test_profit_target_holds_for_every_model(self):
        for m in pricing.PRICES["models"]:
            for qty in (1, 4):
                w = pricing.work_out(m["ask"], qty, 12.5, 60, pricing.DEFAULTS)
                if w["max_bid"]:
                    o = pricing.outcome(w, w["max_bid"])
                    self.assertGreaterEqual(o["profit"], o["cost"] - 0.01, m["key"])
                    self.assertGreaterEqual(o["low_profit"], 40 * qty - 0.01, m["key"])
                    over = pricing.outcome(w, w["max_bid"] + 1)
                    self.assertTrue(over["profit"] < over["cost"] or over["low_profit"] < 40 * qty)

    def test_driving_lowers_the_max(self):
        near, far = judge(lot(), {"miles": 20}), judge(lot(), {"miles": 200})
        self.assertEqual(near["math"]["trip"], 0)
        self.assertEqual(far["math"]["trip"], 70)
        self.assertLess(far["math"]["max_bid"], near["math"]["max_bid"])

    def test_distance(self):
        self.assertAlmostEqual(pricing.miles_between("60601", "46204"), 200, delta=30)  # Chicago to Indianapolis
        self.assertIsNone(pricing.miles_between("", "46204"))


class Signals(unittest.TestCase):
    def test_wait_then_bid_then_closed(self):
        self.assertEqual(judge(lot())["signal"], "WAIT")
        self.assertEqual(judge(lot(ends_at=NOW + 599))["signal"], "BID")
        self.assertEqual(judge(lot(ends_at=NOW - 1))["signal"], "CLOSED")

    def test_never_bid_at_or_past_the_max(self):
        self.assertEqual(judge(lot(bid=55, ends_at=NOW + 60))["signal"], "BID")
        for bid in (56, 90):
            self.assertEqual(judge(lot(bid=bid, ends_at=NOW + 60))["signal"], "SKIP")

    def test_typed_live_price_wins_until_a_newer_check(self):
        soon = lot(ends_at=NOW + 60)
        self.assertEqual(judge(soon, {"live_bid": 80, "live_at": NOW + 1})["signal"], "SKIP")
        self.assertEqual(judge(soon, {"live_bid": 80, "live_at": NOW - 1})["signal"], "BID")

    def test_spending_cap(self):
        r = judge(lot(ends_at=NOW + 60), cap=40.0)
        self.assertEqual((r["signal"], r["math"]["max_bid"]), ("BID", 32))
        r = judge(lot(ends_at=NOW + 60), cap=5.0)
        self.assertEqual(r["signal"], "SKIP")
        self.assertIn("cap", r["reason"])

    def test_unclear_lots_are_never_bid_signals(self):
        for t in ("Herman Miller Office Chair", "Steelcase Leap Task Chair", "10 Office Chairs"):
            self.assertEqual(judge(lot(t, ends_at=NOW + 60))["signal"], "LOOK", t)
        self.assertIn("Herman Miller", judge(lot("3 Mesh Arm Chairs", brand_hint="Herman Miller"))["reason"])

    def test_damaged_and_hopeless(self):
        self.assertEqual(judge(lot(condition="damaged"))["signal"], "SKIP")
        self.assertEqual(judge(lot("Steelcase Think Task Chair", bid=25))["signal"], "SKIP")

    def test_model_names(self):
        for t, k in {"Steelcase LEAPV2 Office Chair": "leap_v2", "Herman Miller Mirra 2 Chair": "mirra_2", "Herman Miller Mira 2 Office chair": "mirra_2",
                     "Set of Herman Miller Mirra Chai...": "mirra", "Upholstered Steelcase \"Amia\" Office Chair": "amia"}.items():
            self.assertEqual(pricing.find_model(t)["key"], k, t)

    def test_quantity(self):
        for t, q in {"(2) Steelcase Leap V2": (2, True), "10 Steelcase Leap Chairs - Lot #1": (10, True), "Lot of 13 Ambi Chairs": (13, True),
                     "Set of Herman Miller Mirra Chai...": (1, False), "Steelcase Think Task Chair": (1, True)}.items():
            self.assertEqual(pricing.find_quantity(lot(t)), q, t)

    def test_junk_is_filtered(self):
        for t in ("Seat Cushion for Office Chair", "COSD - Wheelchairs", "Herman Miller Chair Patent Art", "Eames Lounge Chair", "Desk"):
            self.assertFalse(pricing.is_candidate(lot(t)), t)
        self.assertTrue(pricing.is_candidate(lot()))


class FakeFeed:
    FeedError = feed.FeedError

    def __init__(self, lots):
        self.lots, self.fail, self.gets = lots, False, 0

    def search(self, q, now, key, z, r):
        if self.fail:
            raise feed.FeedError("offline")
        return [dict(x, seen_at=now) for x in self.lots] if q == "steelcase" else []

    def get(self, i, now, key):
        self.gets += 1
        return dict(next(x for x in self.lots if x["id"] == i), seen_at=now)


class App(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.now = NOW
        self.feed = FakeFeed([lot()])
        self.w = self.make()
        self.w.lots = {}

    def make(self):
        return Watcher(Path(self.tmp.name) / "s.json", self.feed, lambda: self.now)

    def row(self):
        return next(x for x in self.w.state()["lots"] if x["id"] == "a")

    def test_scan_counts_lookups_and_failures_are_free(self):
        self.w.scan()
        self.assertEqual(self.row()["signal"], "WAIT")
        self.assertEqual(self.w.calls_left(), 995)
        self.feed.fail = True
        self.w.scan()
        self.assertEqual(self.w.calls_left(), 995)
        self.assertEqual((self.w.error, len(self.w.lots)), ("offline", 1))

    def test_no_lookups_past_the_allowance(self):
        self.w.settings["monthly_calls"] = 5
        self.w.scan()
        self.now = NOW + 86400 - 300
        self.w.last_scan = self.now
        self.w.tick()
        self.assertEqual(self.feed.gets, 0)

    def test_checks_speed_up_near_closing(self):
        self.assertEqual([refresh_every(x) for x in (86400, 7200, 1800, 300)], [None, 3600, 600, 60])
        self.w.scan()
        self.now = NOW + 86400 - 300
        self.w.last_scan = self.now
        self.w.tick()
        self.w.tick()
        self.assertEqual(self.feed.gets, 1)
        self.now += 60
        self.w.tick()
        self.assertEqual(self.feed.gets, 2)

    def test_hidden_stays_hidden_after_a_scan_and_restart(self):
        self.w.scan()
        self.w.set_lot({"id": "a", "status": "hidden"})
        self.w.scan()
        self.w = self.make()
        self.assertFalse([x for x in self.w.state()["lots"] if x["id"] == "a"])

    def test_buy_to_sold(self):
        w = self.w
        w.scan()
        w.set_lot({"id": "a", "status": "placed", "placed_bid": 56})
        self.assertEqual(w.state()["spent"], round(56 * 1.215, 2))
        self.assertEqual(self.row()["math"]["max_bid"], 56)
        with self.assertRaises(ValueError):
            w.set_sale({"id": "a", "label": True})
        w.set_lot({"id": "a", "status": "won", "paid": 60})
        self.assertEqual(w.state()["spent"], 60)
        sale = self.row()["sale"]
        self.assertEqual((sale["stage"], sale["ready"], sale["never_below"], sale["accept"]), ("TO LIST", False, 115, 167))
        self.assertNotIn("working", sale["text"])
        with self.assertRaises(ValueError):
            w.set_sale({"id": "a", "posted": True})
        w.set_sale({"id": "a", "label": True, "works": True, "photos": True, "condition": "Light scuffs"})
        w.set_sale({"id": "a", "posted": True})
        self.assertIn("Light scuffs", self.row()["sale"]["text"])
        self.now += 7 * 86400
        self.assertTrue(self.row()["sale"]["stale"])
        w.set_sale({"id": "a", "price": self.row()["sale"]["new_ask"]})
        self.assertFalse(self.row()["sale"]["stale"])
        self.now += 7 * 86400
        self.assertTrue(self.row()["sale"]["stale"])
        with self.assertRaises(ValueError):
            w.set_sale({"id": "a", "sold": True, "sold_price": 170})
        w.set_sale({"id": "a", "sold": True, "sold_price": 170, "fee": 0, "paid_in_full": True})
        self.w = self.make()
        sale = self.row()["sale"]
        self.assertEqual((sale["stage"], sale["profit"]), ("SOLD", 95))
        self.assertEqual(self.w.state()["spent"], 0)

    def test_bad_settings_are_refused(self):
        for bad in ({"zip": "12"}, {"spend_cap": -1}, {"haggle_pct": 100}, {"tax_pct": "nan"}):
            with self.assertRaises(ValueError):
                self.w.set_settings(bad)

    def test_only_this_page_can_act(self):
        srv = make_server(self.w, 0)
        srv.server_close()
        import socket
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        srv = make_server(self.w, port)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)
        url = f"http://127.0.0.1:{port}/api/settings"

        def send(head):
            return urllib.request.urlopen(urllib.request.Request(url, b'{"spend_cap": 200, "api_key": "k"}', head)).status
        self.assertEqual(send({"X-Watcher": "1"}), 200)
        for head in ({}, {"X-Watcher": "1", "Host": "evil.test"}):
            with self.assertRaises(urllib.error.HTTPError) as e:
                send(head)
            e.exception.close()
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/state") as r:
            s = json.load(r)["settings"]
        self.assertTrue(s["has_key"])
        self.assertNotIn("api_key", s)


class TestScan(unittest.TestCase):
    """The scheduled cloud check: a lot is raised once, on its last day, and only if it pays."""

    def lot(self, **kw):
        return {"id": "x", "title": "Herman Miller Aeron Chair", "source": "govdeals", "source_name": "GovDeals", "city": "Houston",
                "state": "TX", "zip": "77002", "bid": 5.0, "url": "https://example.com/x", "ends_at": 10 * 86400,
                "seen_at": 0, "brand_hint": "", "my_zip": "77002", **kw}

    def pick(self, now, models=None, **kw):
        s = {**pricing.DEFAULTS, "zip": "77002"}
        return [k for k, *_ in scan.pick([self.lot(**kw)], s, now, models)]

    def test_raised_only_on_the_last_day(self):
        self.assertEqual(self.pick(5 * 86400), [])
        self.assertEqual(self.pick(9 * 86400 + 3600), ["ALERT"])
        self.assertEqual(self.pick(11 * 86400), [])

    def test_too_expensive_or_too_far_stays_quiet(self):
        self.assertEqual(self.pick(9 * 86400 + 3600, bid=300.0), [])
        self.assertEqual(self.pick(9 * 86400 + 3600, zip="75201"), [])
        self.assertEqual(self.pick(9 * 86400 + 3600, zip="75201", title="Office Chair"), [])

    def test_feed_distance_beats_the_rough_estimate(self):
        self.assertEqual(self.pick(9 * 86400 + 3600, zip="78701", within=12), ["ALERT"])

    def test_vague_title_needs_a_look_until_named(self):
        self.assertEqual(self.pick(9 * 86400 + 3600, title="Office Chair"), ["LOOK"])
        self.assertEqual(self.pick(5 * 86400, {"x": "aeron"}, title="Office Chair"), ["ALERT"])

    def test_line_shows_max_bid_and_profit(self):
        s = {**pricing.DEFAULTS, "zip": "77002"}
        text = scan.line(*scan.pick([self.lot()], s, 9 * 86400 + 3600)[0])
        self.assertIn("MAX BID $88", text)
        self.assertIn("if the buyer lowballs", text)


class TestDeals(unittest.TestCase):
    def lot(self, title, bid=5.0, **kw):
        return {"id": title, "title": title, "source": "property_room", "bid": bid, "ends_at": 3600, "url": "", "image": "", **kw}

    def kinds(self, *lots):
        return [(k, i and i["name"]) for k, _, i in deals.pick(lots, 0)]

    def test_named_models(self):
        for title, name in [("PSP-3001 Handheld With Charger", "Sony PSP 3000"), ("New Nintendo 3DS XL Galaxy", "Nintendo 3DS XL"),
                            ("Sony PlayStation Portable PSP 3000 Console", "Sony PSP 3000"), ("Nintendo 3DS XL Console", "Nintendo 3DS XL")]:
            self.assertEqual(deals.find(title)["name"], name)

    def test_accessories_and_junk_are_ignored(self):
        for title in ("Battery and charger PSP 3000", "Sony PSP 3000 Console untested", "Canon PowerShot SD1000", "LCD replacement for Sony PSP 3000",
                      "Nintendo 3DS XL Red (No Console)", "Nintendo 3DS XL back plate", "Sony PSP 1000 Console"):
            self.assertIsNone(deals.find(title), title)

    def test_only_cheap_shipped_lots_closing_soon(self):
        good = "Sony PSP 3000 Console"
        self.assertEqual(self.kinds(self.lot(good)), [("DEAL", "Sony PSP 3000")])
        self.assertEqual(self.kinds(self.lot(good, bid=46.0)), [])
        self.assertEqual(self.kinds(self.lot(good, ends_at=30 * 3600)), [])
        self.assertEqual(self.kinds(self.lot(good, source="govdeals")), [])
        self.assertEqual(self.kinds(self.lot("Nintendo 3DS Console")), [("LOOK", None)])

    def test_limits_keep_the_profit_floor(self):
        for i in deals.ITEMS:
            first, _, last = deals.sell_plan(i)
            self.assertGreater(first * 0.9 - 6 - i["pay"], 40, i["name"])
            self.assertGreater(last * 0.9 - 6 - i["pay"], 30, i["name"])  # even at the last cut

if __name__ == "__main__":
    unittest.main()
