# Yearbook Binder

A tracker for English Trainer (Supporter) Ultra Rare (full art) and Special Illustration Rare cards, Scarlet & Violet era onward.

- `index.html`: the site (binder view with card images, price table, progress by set with official set logos).
- `cards.json`: the card list, with prices as of the date in `pricesAsOf`.
- Prices update by themselves every day (see "Daily prices" below).
- "Refresh prices" fetches live Cardmarket and TCGplayer prices from the TCGdex API for every card not marked owned.
- "Trainer pages" is a yearbook: an index of every trainer, then one page per trainer with all their cards side by side, owned in colour and missing greyed out. Each page has its own link (e.g. `#trainers/Iono`) and Previous/Next buttons. The index shows a progress bar for each trainer, marks complete trainers with a gold ring and a Complete badge, and can filter by Complete, In progress or Not started.
- Each trainer page and card view has a "Find a quote" button: it offers three real lines that character says in the games, "Show others" brings up more, and the one you pick stays as their yearbook quote. The lines are in `quotes.json` (trainer name, then line and game), collected from the quote pages on [Bulbapedia](https://bulbapedia.bulbagarden.net). A trainer without lines there says so; add only lines that are really in a game. Picks are saved in the browser and included in backups.
- "Print your quotes" (bottom of the page) turns the quotes you picked into handwritten footer strips with only the quote, 63 × 14 mm (as wide as a card), which sit in the pocket in front of the bottom of the card. Up to 54 fit on an A4 page, with cut lines. Download the page as a 300 dpi PNG or print it from the browser, at 100% scale.
- "Page preview" lays the cards out on 9-pocket binder pages. Drag cards from the tray into pockets (press and hold on a phone), swap them, or tap a card then a pocket. "Fill with cards shown" places the cards matching the filters. The layout is saved in the browser and travels with the sync code.
- "Shopping list" shows every card you don't own, grouped by set (newest first) with a subtotal per set and a grand total at the Cardmarket 30-day average. Set a price cap, tick cards into a basket while shopping, mark the basket as owned, copy the list as text or print it. The search, set and rarity filters apply.
- The A to Z strip on Binder and Trainer pages jumps to a letter.
- Ticking and ordering show a message with Undo for eight seconds.
- "Share your binder" makes a read-only link (`?b=` plus the owned card ids) or a picture. A share link never reads or changes the visitor's own saved binder, and never includes prices paid or orders.
- New visitors start with nothing owned and see a short welcome. The `owned` flags in `cards.json` are only used once, for a browser that used the site before this and never saved a tick.
- Tap any card for a zoom view: the big picture, live Cardmarket and TCGplayer prices (30-day, 7-day, yesterday, trend, cheapest listing) and a price history chart. The daily job adds a point every day; refreshing prices or opening a card also saves that day's Cardmarket 30-day average in the browser. The card view is also where you enter the price paid and mark a card as ordered. The phone's Back button closes it.
- Owned cards get a holo shine that follows the mouse or finger (and the phone's tilt where the browser allows it). Rarity badges use the official symbols: two silver stars for Ultra Rare, two gold stars for SIR.
- The theme button (top right) switches between Auto (follows the device), Light and Dark.
- "Ordered" cards are on their way: they still count as missing, but are left out of the shopping list and the "still to buy" total. Marking one as owned clears it. The Prices table shows what you paid next to today's average.
- On Progress, tap a set to open its missing cards right below it. Your filters on the other tabs don't change.
- Ticks, orders, prices paid and the page preview are stored in the browser (localStorage). "Backup and sync" saves them to a file or a code. Loading one asks whether to merge or replace. Undo takes back only what the load changed. The site reminds you to back up when something changed and the last backup is over two weeks old. Open tabs pick up each other's changes.
- `manifest.webmanifest` lets phones add the site to the Home Screen as an app. In Safari that also stops the ticks being cleared after a week of use without a visit.

Card data, images and prices come from [TCGdex](https://tcgdex.dev).

## Daily prices

- Every day at 05:23 UTC a GitHub Action (`.github/workflows/daily-prices.yml`) runs `scripts/update_prices.py`, which gets every card's price from TCGdex and saves `prices.json` and `history.json` on the `price-data` branch. The site reads them from there, so `main` and the Pages site aren't rebuilt every day.
- If more than half of the cards fail, it stops and keeps the previous prices.
- The site uses whichever price is newer for each card: the daily one or the one from your last refresh.

## New set alerts

- Every Monday a GitHub Action (`.github/workflows/new-cards.yml`) runs `scripts/check_new_cards.py`, which asks TCGdex for English Supporter cards with Ultra Rare or Special Illustration Rare rarity from Scarlet & Violet era sets onward (no promos, no TCG Pocket) and adds any that are missing to `cards.json`.
- If it finds some, it opens a pull request ("New Trainer cards to add to the binder") listing them. Check the Trainer names, then merge; the site updates once Pages redeploys.
- Run it any time from the Actions tab ("Check for new cards" → "Run workflow"), or locally with `python3 scripts/check_new_cards.py --dry-run`.
- New cards get an `added` date. For 30 days the site shows a "New" chip on them and a notice with a "Show new cards" button; "Dismiss" hides the notice in that browser.
- The Action needs "Allow GitHub Actions to create and approve pull requests" turned on under Settings → Actions → General.
