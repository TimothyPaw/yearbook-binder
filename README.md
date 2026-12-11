# Yearbook Binder

A tracker for English Trainer (Supporter) Full Art and Special Illustration Rare cards, Scarlet & Violet era onward.

- `index.html`: the site (binder view with card images, price table, progress by set and trainer).
- `cards.json`: the card list, with prices as of the date in `pricesAsOf`.
- "Refresh prices" fetches live Cardmarket and TCGplayer prices from the TCGdex API for every card not marked owned.
- Owned ticks are stored in the browser (localStorage). Use "Sync between devices" to copy them to another device.

Card data, images and prices come from [TCGdex](https://tcgdex.dev).
