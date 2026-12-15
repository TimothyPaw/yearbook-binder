# Yearbook Binder

A tracker for English Trainer (Supporter) Ultra Rare (full art) and Special Illustration Rare cards, Scarlet & Violet era onward.

- `index.html`: the site (binder view with card images, price table, progress by set and trainer).
- `cards.json`: the card list, with prices as of the date in `pricesAsOf`.
- "Refresh prices" fetches live Cardmarket and TCGplayer prices from the TCGdex API for every card not marked owned.
- "Page preview" lays the cards out on 9-pocket binder pages. Drag cards from the tray into pockets (press and hold on a phone), swap them, or tap a card then a pocket. "Fill with cards shown" places the cards matching the filters. The layout is saved in the browser and travels with the sync code.
- Owned ticks are stored in the browser (localStorage). Use "Sync between devices" to copy them to another device.

Card data, images and prices come from [TCGdex](https://tcgdex.dev).

## New set alerts

- Every Monday a GitHub Action (`.github/workflows/new-cards.yml`) runs `scripts/check_new_cards.py`, which asks TCGdex for English Supporter cards with Ultra Rare or Special Illustration Rare rarity from Scarlet & Violet era sets onward (no promos, no TCG Pocket) and adds any that are missing to `cards.json`.
- If it finds some, it opens a pull request ("New Trainer cards to add to the binder") listing them. Check the Trainer names, then merge; the site updates once Pages redeploys.
- Run it any time from the Actions tab ("Check for new cards" → "Run workflow"), or locally with `python3 scripts/check_new_cards.py --dry-run`.
- New cards get an `added` date. For 30 days the site shows a "New" chip on them and a notice with a "Show new cards" button; "Dismiss" hides the notice in that browser.
- The Action needs "Allow GitHub Actions to create and approve pull requests" turned on under Settings → Actions → General.
