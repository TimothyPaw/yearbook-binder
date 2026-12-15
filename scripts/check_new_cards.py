#!/usr/bin/env python3
"""Look for new English Trainer (Supporter) Ultra Rare and SIR cards on TCGdex
and add them to cards.json.

Scope: Scarlet & Violet era onward (series released from 2023), no promos,
no TCG Pocket. Only Supporters, so only characters/people.

Usage: python3 scripts/check_new_cards.py [--dry-run]
Writes a short Markdown summary to $SUMMARY_FILE (if set) when cards are added.
"""
import json, os, re, sys, time, urllib.parse, urllib.request
from datetime import date

API = "https://api.tcgdex.net/v2/en"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "cards.json")
RARITIES = {"Ultra Rare": "Ultra Rare", "Special illustration rare": "SIR"}
FIRST_SERIES_DATE = "2023-01-01"  # Scarlet & Violet onward
SKIP_SERIES = {"tcgp"}
GENERIC = {"Boss's Orders", "Professor's Research"}  # no character named  # Pokemon TCG Pocket is a phone game


def get(path):
    url = API + path
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "yearbook-binder-check"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if attempt == 3:
                raise RuntimeError(f"{url}: {e}") from e
            time.sleep(2 ** attempt)


def is_promo(s):
    return "promo" in s["name"].lower() or re.fullmatch(r"[a-z]+p", s["id"]) is not None


def trainer_of(name, known):
    """Character from the card name, e.g. Team Rocket's Giovanni -> Giovanni,
    Professor's Research (Professor Sada) -> Sada, Zinnia's Trust -> Zinnia."""
    if name in known:
        return known[name]
    if name in GENERIC:
        return name
    m = re.search(r"\(([^)]+)\)", name)
    if m:
        return re.sub(r"^Professor ", "", m.group(1)).strip()
    m = re.match(r"Team Rocket's (.+)$", name)
    if m:
        return m.group(1)
    m = re.match(r"(?:Professor )?(.+?)'s? ", name)
    if m:
        return m.group(1)
    return name


def num(v):
    return v if isinstance(v, (int, float)) and v > 0 else None


def prices(card):
    pr = card.get("pricing") or {}
    cm = pr.get("cardmarket") or {}
    tp = pr.get("tcgplayer") or {}
    usd = next((v.get("marketPrice") for v in tp.values() if isinstance(v, dict) and v.get("marketPrice")), None)
    return num(cm.get("avg30")), num(cm.get("trend")), num(usd)


def main():
    dry = "--dry-run" in sys.argv
    with open(CARDS, encoding="utf-8") as f:
        data = json.load(f)
    cards = data["cards"]
    have = {c["id"] for c in cards}
    known = {c["card"]: c["trainer"] for c in cards}

    # Sets in scope
    sets = {}
    for s in get("/series"):
        if s["id"] in SKIP_SERIES:
            continue
        info = get("/series/" + s["id"])
        if (info.get("releaseDate") or "") < FIRST_SERIES_DATE:
            continue
        for st in info.get("sets", []):
            if not is_promo(st):
                sets[st["id"]] = st

    # Candidate cards: Supporters with the right rarity
    found = []
    for rarity in RARITIES:
        q = urllib.parse.urlencode({"rarity": "eq:" + rarity, "trainerType": "eq:Supporter"})
        for c in get("/cards?" + q):
            set_id = c["id"].rsplit("-", 1)[0]
            if set_id in sets and c["id"] not in have:
                found.append(c["id"])

    if not found:
        print("No new cards.")
        return

    today = date.today().isoformat()
    set_info, added = {}, []
    for cid in sorted(set(found)):
        c = get("/cards/" + urllib.parse.quote(cid))
        if c.get("category") != "Trainer" or c.get("trainerType") != "Supporter":
            continue
        sid = c["set"]["id"]
        if sid not in set_info:
            set_info[sid] = get("/sets/" + sid)
        st = set_info[sid]
        official = (st.get("cardCount") or {}).get("official") or (c["set"].get("cardCount") or {}).get("official")
        avg, trend, usd = prices(c)
        local = c["localId"].lstrip("0") or "0"
        card = {
            "id": c["id"],
            "trainer": trainer_of(c["name"], known),
            "card": c["name"],
            "set": st["name"],
            "num": f"{local}/{official}" if official else local,
            "rarity": RARITIES[c["rarity"]],
            "release": st.get("releaseDate") or today,
            "img": c.get("image") or f'https://assets.tcgdex.net/en/{st["serie"]["id"]}/{sid}/{c["localId"]}',
            "avg": avg, "trend": trend, "usd": usd,
            "owned": False,
            "added": today,
        }
        added.append(card)
        print(f'+ {card["trainer"]}: {card["card"]} ({card["set"]} {card["num"]}, {card["rarity"]})')

    if not added:
        print("No new cards.")
        return

    cards.extend(added)
    cards.sort(key=lambda c: (c["trainer"].lower(), c["release"], c["id"]))
    if not dry:
        with open(CARDS, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    summary = os.environ.get("SUMMARY_FILE")
    if summary and not dry:
        with open(summary, "w", encoding="utf-8") as f:
            f.write(f"Found {len(added)} new Trainer card(s) on TCGdex:\n\n")
            f.write("| Trainer | Card | Set | No. | Rarity |\n|---|---|---|---|---|\n")
            for c in added:
                f.write(f'| {c["trainer"]} | {c["card"]} | {c["set"]} | {c["num"]} | {c["rarity"]} |\n')
            f.write("\nThe Trainer name is worked out from the card name, so check it before merging.\n")
    print(f"Added {len(added)} card(s).")


if __name__ == "__main__":
    main()
