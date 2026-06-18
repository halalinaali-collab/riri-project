"""Product 1 - Digital Sticker Pack.

Generates platform-ready sticker files plus a marketing preview sheet:
  * whatsapp/  512x512 WebP stickers + 96x96 tray icon (WhatsApp spec)
  * telegram/  512x512 PNG stickers (Telegram spec)
  * png-hd/    512x512 transparent PNGs (generic / iMessage / digital download)
  * preview-sheet.png  shareable grid for the Etsy/Gumroad listing
"""
import os
from PIL import Image, ImageDraw
import riri_common as R

OUT = R.ensure(os.path.join(R.PRODUCTS_DIR, "01-sticker-pack"))


def make_square(slug, size, pad_ratio):
    art = R.fit_into(R.load(slug), (size, size), pad_ratio=pad_ratio)
    return art


def build_platform_files():
    wa = R.ensure(os.path.join(OUT, "whatsapp"))
    tg = R.ensure(os.path.join(OUT, "telegram"))
    hd = R.ensure(os.path.join(OUT, "png-hd"))

    for slug, _ in R.EMOTIONS:
        sq = make_square(slug, 512, pad_ratio=0.06)
        sq.save(os.path.join(hd, f"riri-{slug}.png"))
        # Telegram: 512 PNG
        sq.save(os.path.join(tg, f"riri-{slug}.png"))
        # WhatsApp: 512 WebP, must stay under 100KB
        q = 90
        wpath = os.path.join(wa, f"riri-{slug}.webp")
        while True:
            sq.save(wpath, "WEBP", quality=q, method=6)
            if os.path.getsize(wpath) <= 100_000 or q <= 40:
                break
            q -= 8

    # WhatsApp tray icon (96x96 PNG) - use the friendly face
    tray = make_square("friendly", 96, pad_ratio=0.04)
    tray.save(os.path.join(wa, "tray.png"))
    print(f"  platform files: whatsapp(webp)+telegram(png)+png-hd for {len(R.EMOTIONS)} stickers")


def build_preview_sheet():
    """A polished contact sheet to use as the shop listing image."""
    cols, cell, gap, top = 5, 360, 18, 230
    rows = (len(R.EMOTIONS) + cols - 1) // cols
    W = cols * cell + (cols + 1) * gap
    H = top + rows * (cell + 40) + gap
    img = Image.new("RGBA", (W, H), R.BRAND["cream"] + (255,))
    d = ImageDraw.Draw(img)

    # header band
    d.rectangle([0, 0, W, 170], fill=R.BRAND["purple"] + (255,))
    title = R.font("bold", 86)
    sub = R.font("regular", 34)
    d.text((gap + 20, 32), "Riri Sticker Pack", font=title, fill=R.BRAND["white"] + (255,))
    d.text((gap + 24, 128), f"{len(R.EMOTIONS)} hand-drawn emotions  •  WhatsApp · Telegram · iMessage",
           font=sub, fill=R.BRAND["cream"] + (255,))

    lbl = R.font("bold", 26)
    for i, (slug, name) in enumerate(R.EMOTIONS):
        r, c = divmod(i, cols)
        x = gap + c * (cell + gap)
        y = top + r * (cell + 40)
        # soft rounded card
        d.rounded_rectangle([x, y, x + cell, y + cell], radius=36, fill=R.BRAND["white"] + (255,))
        art = R.fit_into(R.load(slug), (cell, cell), pad_ratio=0.1)
        img.paste(art, (x, y), art)
        tw = d.textlength(name, font=lbl)
        d.text((x + (cell - tw) / 2, y + cell + 4), name, font=lbl, fill=R.BRAND["ink"] + (255,))

    img.convert("RGB").save(os.path.join(OUT, "preview-sheet.png"), quality=92)
    print("  preview-sheet.png")


def write_readme():
    txt = f"""# Riri Sticker Pack  📲

A set of **{len(R.EMOTIONS)} hand-drawn Riri emotion stickers**, ready to use and ready to sell.

## What's inside
| Folder | Format | Use it for |
|--------|--------|-----------|
| `whatsapp/` | 512×512 WebP + `tray.png` | WhatsApp sticker apps |
| `telegram/` | 512×512 PNG | Telegram `@Stickers` bot |
| `png-hd/` | 512×512 transparent PNG | iMessage packs, Discord, digital download |
| `preview-sheet.png` | — | Your shop listing photo |

## How to sell it
1. **Telegram (free & instant):** open `@Stickers` in Telegram → `/newpack` → upload the PNGs in `telegram/`.
2. **WhatsApp:** use a "sticker maker" app (e.g. Sticker.ly / Wemoji) and import the WebP files + `tray.png`.
3. **Sell the pack as a digital download** on **Etsy** or **Gumroad**: zip the `png-hd/` folder, use `preview-sheet.png` as the cover, price it around **$3–5**.

> Tip: digital downloads have *no printing or shipping cost* — every sale is pure profit. 💜
"""
    with open(os.path.join(OUT, "README.md"), "w") as f:
        f.write(txt)


if __name__ == "__main__":
    print("Building Product 1 — Sticker Pack")
    build_platform_files()
    build_preview_sheet()
    write_readme()
    print("Done.\n")
