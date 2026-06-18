# Riri — Products She Can Sell 💜

Riri is an original character with **27 hand-drawn emotions** — from *friendly* and
*silly* to *way too friendly* and *exploded!* This repo turns that artwork into
**ready-to-sell products**, plus a website to sell them from.

![Riri emotions](products/01-sticker-pack/preview-sheet.png)

---

## The 4 products

| # | Product | What it is | Where to sell | Suggested price |
|---|---------|------------|---------------|-----------------|
| 1 | **[Digital Sticker Pack](products/01-sticker-pack/)** | 27 stickers for WhatsApp, Telegram & iMessage | Gumroad / Etsy (instant download) | **$3–5** |
| 2 | **[Printable Feelings Chart & Flashcards](products/02-printable-feelings-chart/)** | A "How Do You Feel Today?" poster + cut-out cards (A4 & Letter PDFs) | Etsy (instant download) | **$4–8** |
| 3 | **[Print-on-Demand Merch](products/03-print-on-demand/)** | Mugs, t-shirts, totes & sticker sheets + mockups | Redbubble / Printful + Etsy | **$14+** |
| 4 | **[Online Shop Website](products/04-online-shop/)** | A storefront that shows everything off with Buy buttons | GitHub Pages / Netlify (free) | — |
| 5 | **[Kids' Planner](products/05-kids-planner/)** | An 11-page printable planner (mood tracker, weekly spreads, habits, gratitude…) | Etsy (instant download) | **$5–10** |

Each product folder has its own **README with step-by-step selling instructions.**

---

## Why these four?

They cover the whole spectrum of effort vs. reward, so Riri can start earning fast
and grow:

- **Stickers & printables = digital downloads.** Make it once, sell it forever, with
  *zero* cost per sale. The easiest first money.
- **Merch = print-on-demand.** No inventory, no upfront cost — the print company makes
  and ships each item when someone orders.
- **The website** ties it together and gives one link to share on TikTok / Instagram.

---

## A simple plan to make the first sale

1. **Telegram pack (free, 10 min):** open `@Stickers`, run `/newpack`, upload
   `products/01-sticker-pack/telegram/`. Instant shareable link → great for promo.
2. **List the sticker pack on Gumroad** ($4). Cover image = `preview-sheet.png`.
3. **List the printables on Etsy** ($6). These sell really well to parents & teachers.
4. **Open a Redbubble shop**, upload `products/03-print-on-demand/print-files/`.
5. **Publish the website** (drag `products/04-online-shop/` to Netlify Drop), add your
   store links, and share it everywhere.

---

## Rebuilding the assets

Everything is generated from the source art in `source-emotions/`:

```bash
pip install -r requirements.txt
python scripts/build_all.py
```

| Script | Builds |
|--------|--------|
| `scripts/build_stickers.py` | Product 1 |
| `scripts/build_printables.py` | Product 2 |
| `scripts/build_merch.py` | Product 3 |
| `scripts/build_site.py` | Product 4 |

To add or rename an emotion, edit the `EMOTIONS` list in `scripts/riri_common.py`
and re-run the build.

---

## A note on protecting the art 🛡️

The artwork is **original and copyrighted** to its creator. When listing, it's worth
adding "© Riri — personal use only, not for resale" to digital downloads, and keeping
the full-resolution source files private (here in `source-emotions/`).

*Made with love for an up-and-coming young artist.*
