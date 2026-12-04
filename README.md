# High Grade - redesign pitch with a Blaze-style menu

A static, platform-free redesign concept for **High Grade**, a cannabis delivery service in the South Bay of Los Angeles.
This is the [High Grade redesign pitch](https://github.com/mikko-creator/highgrade-redesign) with one change: its menu now
follows the layout of the Blaze online store, as a demo.

- **Preview (noindex):** https://sgen-sites.github.io/highgrade-redesign-blaze/
- **The menu:** https://sgen-sites.github.io/highgrade-redesign-blaze/shop/
- **Design:** "NOIR PLATINUM" - glassmorphism x tenebrism on High Grade's brand (the raised platinum HIGH GRADE logo,
  black, white, platinum `#d3d6db`, pinks, NATS / Poppins / Montserrat). Near-black grounds carved by one platinum key
  light, smoked glass panes whose edges catch that light, product cut-outs and still lifes crossing section edges for
  depth, scroll-through reveals, parallax and hover light sweeps. See [docs/DESIGN.md](docs/DESIGN.md).
- **Architecture:** the information architecture of a large multi-state dispensary operator's site (utility bar, nav
  order, mega menus, footer columns, page types, URL patterns), carrying the content of the brand mockup this pitch
  started from.
- **Imagery:** the High Grade logo, the product photos and brand art from the mockup, plus AI-generated illustrative
  stills and one motion loop ([docs/MEDIA.md](docs/MEDIA.md)).

## The menu

The order of things is Blaze's; the look, the words and the pictures are High Grade's.

- **Menu page:** pick-up or delivery bar, announcement, offers banner, category tiles, Sort and Filter, "Recommended", one
  row per category, brands.
- **Category pages:** category pills, format pills, Sort and Filter, the product grid, then the short guide.
- **Product pages** (36): picture with zoom, THC / CBD / type, price with its deal, quantity, "Add to cart", more products.
- **Everywhere:** a cart panel from the right and a search panel from the top.

**It is a demo. Nothing is connected to Blaze or to a point of sale, and nothing can be ordered.** No Blaze code, logo, data
or picture is used. Filters, sorting, search, the cart and the delivery area work in the browser; "Checkout" only says that
the cart is not connected.

| Products | What is real | What is a placeholder |
|---|---|---|
| Watermelon Sherbert, Crescendo | name, pack photo, price and deal (from the brand mockup); Crescendo's THC and CBD (from its printed label) | nothing |
| High Fives Strawberry Pre-Rolls | pack photo (from the brand mockup) and the deal | the price |
| the 33 products of brands called "Sample ..." | the deals that apply to them | name, pack, price, THC and CBD |

All of it is in `src/content/menu.json`, which a live menu feed would replace. `docs/DESIGN.md` has the menu's rules and
`tools/sample-packs/` the drawn packs.

## What is in the pitch

Home; Shop (the menu), five category pages and 36 product pages; Deals; Rewards (refer a friend, first-customer offer, deals sign-up);
Delivery areas hub, California hub and twelve delivery-area pages (Gardena, Hawthorne, El Segundo, Inglewood,
Manhattan Beach, Redondo Beach, LAX/Westchester, Hermosa Beach, Lawndale, Torrance, Carson, Ladera Heights); delivery
guide; blog hub; medical card and California law pages (official sources linked); About, Contact, FAQ, Events,
Careers; legal placeholders; site map; 404.

Every form on the preview is a demo and sends nothing. Hours, delivery areas, address, licence number, offers and policy texts are to be confirmed with High Grade
before launch.

## Build

Node 18+ and `cwebp` on PATH; no npm dependencies.

```bash
node src/build.mjs            # -> dist/
node tools/serve.mjs --root dist --port 8080 --not-found 404.html
node tools/link-check.mjs --dir dist                        # every internal link and #anchor
node tools/menu-check.mjs --base http://127.0.0.1:8080      # drives the menu in headless Chrome (Node 22+)
```

`src/content/site.json` holds every brand fact with the place in the mockup it came from; `src/content/menu.json` the
demo menu; `src/content/ia.json` the navigation, mega menus and footer; templates are in `src/theme/` (the menu:
`menu.mjs` and `shop.mjs`), styles in `src/styles/` (`menu.css`), scripts in `src/scripts/` (`menu.js`).
