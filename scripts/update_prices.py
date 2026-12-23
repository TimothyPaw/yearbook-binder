#!/usr/bin/env python3
"""Fetch today's Cardmarket and TCGplayer prices for every card in cards.json.

Usage: python3 scripts/update_prices.py OUT_DIR
Writes OUT_DIR/prices.json (latest prices) and OUT_DIR/history.json (one
Cardmarket 30-day average per card per day). Existing files in OUT_DIR are
kept as the starting point, so a card that fails today keeps its last price.
"""
import json, os, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from check_new_cards import CARDS, get, num

MAX_DAYS = 730


def load(path, default):
    # A damaged file should stop the run, not be replaced with an empty history
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, data):
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(path + ".tmp", path)


def price_of(card):
    pr = card.get("pricing") or {}
    cm = pr.get("cardmarket") or {}
    tp = next((v for v in (pr.get("tcgplayer") or {}).values() if isinstance(v, dict) and v.get("marketPrice")), {})
    if not num(cm.get("avg30")):
        return None
    return {"avg": cm["avg30"], "trend": num(cm.get("trend")), "usd": num(tp.get("marketPrice")),
            "a1": num(cm.get("avg1")), "a7": num(cm.get("avg7")),
            "tLow": num(tp.get("lowPrice")), "tpId": tp.get("productId")}


def fetch(cid):
    try:
        return cid, price_of(get("/cards/" + urllib.parse.quote(cid)))
    except RuntimeError as e:
        print(f"! {e}", file=sys.stderr)
        return cid, None


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    with open(CARDS, encoding="utf-8") as f:
        ids = [c["id"] for c in json.load(f)["cards"]]
    with ThreadPoolExecutor(6) as pool:
        new = {cid: v for cid, v in pool.map(fetch, ids) if v}
    print(f"Got prices for {len(new)} of {len(ids)} cards.")
    if len(new) < len(ids) / 2:
        sys.exit("Too many cards failed, keeping yesterday's prices.")

    now = datetime.now(timezone.utc)
    prices_path, hist_path = os.path.join(out, "prices.json"), os.path.join(out, "history.json")
    prices = load(prices_path, {"prices": {}})["prices"]
    prices.update(new)

    hist = load(hist_path, {"dates": [], "avg": {}})
    dates, avg, today = hist["dates"], hist["avg"], now.date().isoformat()
    if today not in dates:
        dates.append(today)
    n = len(dates)
    for cid in set(avg) | set(new):
        row = avg.setdefault(cid, [])
        row.extend([None] * (n - len(row)))
        if cid in new:
            row[-1] = new[cid]["avg"]
    hist = {"dates": dates[-MAX_DAYS:], "avg": {k: avg[k][-MAX_DAYS:] for k in sorted(avg)}}

    save(hist_path, hist)
    save(prices_path, {"updated": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "prices": prices})


if __name__ == "__main__":
    main()
