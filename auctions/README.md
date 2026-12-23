# Auction Watcher

Finds underpriced office chairs at online auctions, shows the profit math for each one, tells you when to bid, and tracks each chair until it's sold.

**Start it:** double-click `Start-AuctionWatcher.bat` (Windows), or run `python3 -m watcher` in this folder. It opens in your browser. It needs Python 3.11 or newer and nothing else. Your ZIP, bids and sales stay on your computer, in `%LOCALAPPDATA%\AuctionWatcher` or `~/.auction-watcher`.

**First run:** open Settings, add your ZIP and spending cap, then press *Turn on alerts*.

## The signals

| Signal | Meaning |
|---|---|
| BID NOW | Closes within 10 minutes and still profitable. The button copies your max bid and opens that lot's page. Paste it as your max bid and confirm. |
| BUY NOW | The Buy It Now price is under your max bid. |
| WAIT | Profitable, but too early. Shows the time to come back. |
| LOOK FIRST | The model isn't in the title. Check the photos and pick the model to get a max bid. |
| SKIP | Too expensive, damaged, over your cap, or too little profit to bother with. |

## The math

A lot has to pass both tests. The lower limit wins.

1. **Typical buyer:** pays 30% under asking, and you still double your money.
2. **Lowball buyer:** pays 45% under asking, and you still make $40 a chair.

`max bid = (lower limit − $15 a chair for cleaning, parts and local gas − extra driving) ÷ (1 + buyer's premium) ÷ (1 + sales tax)`

All of these can be changed in Settings. Resale prices are in `watcher/prices.json`. They are **asking prices from OfferUp in Dallas, Los Angeles and Chicago (Dec 23, 2026), not confirmed sales**. Replace them with what your own chairs sell for.

## How fresh the prices are

Lots come from [BidProwl's public API](https://bidprowl.com/developers), which covers 31 auction sites. Its terms ban scraping the website but allow the API, so nothing here reads the site's pages.

- **Full scan:** every 6 hours, or when you press *Scan now* (5 lookups).
- **Near closing:** each profitable lot is checked hourly in its last 6 hours, every 10 minutes in the last hour, and every minute in the last 10 minutes.
- **Limit:** the free plan allows 1,000 lookups a month. The app counts them and stops at the limit.
- **Lag:** BidProwl's own copy of a price can be behind the auction site. On Dec 23, 2026 one was about 2 hours old. Your max bid doesn't depend on the current price, so an old price can't make you overpay. To check, type the price you see into *Live price*, and the signal updates.

HiBid is only partly covered. Use *Add a lot* for anything the app misses.

**Distance:** lots more than 12 miles away (about a 20-minute drive) are skipped. Change it in Settings.

## Daily check without the app open

`python3 -m watcher.scan --zip YOURZIP --photos DIR` runs one scan and prints only lots that close in the next day and clear the profit floor. Lots marked LOOK need someone to open the photo and name the chair with `--model ID=aeron`.

## Daily resale check

`python3 -m watcher.deals` prints price limits for small cameras and handheld consoles, and any PropertyRoom lots under them that close in the next day. A scheduled cloud task follows [DAILY_DEALS.md](DAILY_DEALS.md) to check Mercari and OfferUp too.

## What it doesn't do

It never places a bid or posts a listing. A winning bid is a binding purchase, and [HiBid max bids can't be lowered or removed](https://help.hibid.com/en/articles/11748295-max-bidding), so you make the last click.

## Tests

`cd auctions && python3 -m unittest discover -s tests -t .`
