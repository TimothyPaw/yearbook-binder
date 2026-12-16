# Yearbook Binder

A tracker for English Trainer (Supporter) Ultra Rare (full art) and Special Illustration Rare cards, Scarlet & Violet era onward.

- `index.html`: the site (binder view with card images, price table, progress by set with official set logos).
- `cards.json`: the card list, with prices as of the date in `pricesAsOf`.
- "Refresh prices" fetches live Cardmarket and TCGplayer prices from the TCGdex API for every card not marked owned.
- "Trainer pages" is a yearbook: an index of every trainer, then one page per trainer with all their cards side by side, owned in colour and missing greyed out. Each page has its own link (e.g. `#trainers/Iono`) and Previous/Next buttons. The index shows a progress bar for each trainer, marks complete trainers with a gold ring and a Complete badge, and can filter by Complete, In progress or Not started.
- "Page preview" lays the cards out on 9-pocket binder pages. Drag cards from the tray into pockets (press and hold on a phone), swap them, or tap a card then a pocket. "Fill with cards shown" places the cards matching the filters. The layout is saved in the browser and travels with the sync code.
- "Shopping list" shows every card you don't own, grouped by set (newest first) with a subtotal per set and a grand total at the Cardmarket 30-day average. Set a price cap, tick cards into a basket while shopping, mark the basket as owned, copy the list as text or print it. The search, set and rarity filters apply.
- Tap any card for a zoom view: the big picture, live Cardmarket and TCGplayer prices (30-day, 7-day, yesterday, trend, cheapest listing) and a price history chart. The history is saved in the browser: every price refresh, and every time you open a card, adds that day's Cardmarket 30-day average.
- Owned cards get a holo shine that follows the mouse or finger (and the phone's tilt where the browser allows it). Rarity badges use the official symbols: two silver stars for Ultra Rare, two gold stars for SIR.
- The theme button (top right) switches between Auto (follows the device), Light and Dark.
- Owned ticks are stored in the browser (localStorage). Use "Sync between devices" to copy them to another device.

Card data, images and prices come from [TCGdex](https://tcgdex.dev).

## New set alerts

- Every Monday a GitHub Action (`.github/workflows/new-cards.yml`) runs `scripts/check_new_cards.py`, which asks TCGdex for English Supporter cards with Ultra Rare or Special Illustration Rare rarity from Scarlet & Violet era sets onward (no promos, no TCG Pocket) and adds any that are missing to `cards.json`.
- If it finds some, it opens a pull request ("New Trainer cards to add to the binder") listing them. Check the Trainer names, then merge; the site updates once Pages redeploys.
- Run it any time from the Actions tab ("Check for new cards" → "Run workflow"), or locally with `python3 scripts/check_new_cards.py --dry-run`.
- New cards get an `added` date. For 30 days the site shows a "New" chip on them and a notice with a "Show new cards" button; "Dismiss" hides the notice in that browser.
- The Action needs "Allow GitHub Actions to create and approve pull requests" turned on under Settings → Actions → General.
