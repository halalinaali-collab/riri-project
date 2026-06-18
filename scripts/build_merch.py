"""Product 3 - Print-on-Demand Merch Pack.

Creates print-ready artwork plus clean product mockups for Redbubble / Printful /
Etsy print-on-demand:
  * print-files/   high-res transparent PNGs (single faces + a "Riri Moods" grid
                   tee graphic + a few caption designs)
  * sticker-sheet/ a kiss-cut sticker sheet (its own sellable product)
  * mockups/       studio-style mug / tote / t-shirt / sticker-sheet previews
"""
import os, math
from PIL import Image, ImageDraw, ImageFilter
import riri_common as R

OUT = R.ensure(os.path.join(R.PRODUCTS_DIR, "03-print-on-demand"))
PRINT = R.ensure(os.path.join(OUT, "print-files"))
SHEET = R.ensure(os.path.join(OUT, "sticker-sheet"))
MOCK = R.ensure(os.path.join(OUT, "mockups"))

# Caption designs: emotion slug -> punchy phrase for apparel
CAPTIONS = [
    ("way-too-friendly", "HELLO FRIEND!"),
    ("angry",            "NOT TODAY"),
    ("sleepy",           "5 MORE MINUTES"),
    ("silly",            "STAY SILLY"),
    ("exploded",         "MIND = BLOWN"),
    ("grateful",         "GOOD VIBES"),
]


# --------------------------------------------------------------------------- #
# Print-ready artwork
# --------------------------------------------------------------------------- #
def build_print_files():
    # 1) individual high-res faces (great for stickers / small prints)
    faces = R.ensure(os.path.join(PRINT, "single-faces"))
    for slug, _ in R.EMOTIONS:
        R.trimmed(R.load(slug), pad_ratio=0.04).save(os.path.join(faces, f"riri-{slug}.png"))

    # 2) "Riri Moods" grid graphic for the centre of a tee / tote
    cols = 4
    rows = (len(R.EMOTIONS) + cols - 1) // cols
    cell = 520
    grid = Image.new("RGBA", (cols * cell, rows * cell), (0, 0, 0, 0))
    for i, (slug, _) in enumerate(R.EMOTIONS):
        r, c = divmod(i, cols)
        art = R.fit_into(R.load(slug), (cell, cell), pad_ratio=0.12)
        grid.paste(art, (c * cell, r * cell), art)
    grid.save(os.path.join(PRINT, "riri-moods-grid.png"))

    # 3) caption designs (face above bold word)
    caps = R.ensure(os.path.join(PRINT, "caption-designs"))
    for slug, phrase in CAPTIONS:
        _caption_design(slug, phrase).save(os.path.join(caps, f"riri-{slug}-caption.png"))
    print(f"  print-files: {len(R.EMOTIONS)} faces + moods grid + {len(CAPTIONS)} captions")


def _caption_design(slug, phrase, W=2400, H=3000):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    art = R.fit_into(R.load(slug), (int(W * 0.86), int(H * 0.62)), pad_ratio=0.0)
    img.paste(art, ((W - art.width) // 2, int(H * 0.06)), art)
    f = R.font("bold", 360)
    tw = d.textlength(phrase, font=f)
    # auto-shrink very long phrases
    while tw > W * 0.92 and f.size > 80:
        f = R.font("bold", f.size - 20)
        tw = d.textlength(phrase, font=f)
    d.text(((W - tw) / 2, int(H * 0.74)), phrase, font=f, fill=R.BRAND["ink"] + (255,))
    return img


# --------------------------------------------------------------------------- #
# Kiss-cut sticker sheet (a sellable print product on its own)
# --------------------------------------------------------------------------- #
def _white_halo(art, radius=22):
    """Add a white die-cut style outline around opaque pixels."""
    alpha = art.split()[3]
    grown = alpha.filter(ImageFilter.MaxFilter(radius if radius % 2 else radius + 1))
    halo = Image.new("RGBA", art.size, (255, 255, 255, 0))
    white = Image.new("RGBA", art.size, (255, 255, 255, 255))
    halo.paste(white, (0, 0), grown)
    halo.alpha_composite(art)
    return halo


def build_sticker_sheet():
    cols, rows = 4, 5
    cell = 560
    margin = 70
    W = cols * cell + 2 * margin
    H = rows * cell + 2 * margin + 90
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((margin, 36), "Riri Sticker Sheet", font=R.font("bold", 64),
           fill=R.BRAND["purple"] + (255,))
    subset = [s for s, _ in R.EMOTIONS][:cols * rows]
    for i, slug in enumerate(subset):
        r, c = divmod(i, cols)
        x = margin + c * cell
        y = margin + 90 + r * cell
        art = R.fit_into(R.load(slug), (cell, cell), pad_ratio=0.14)
        art = _white_halo(art, radius=20)
        img.alpha_composite(art, (x, y))
    img.save(os.path.join(SHEET, "riri-kiss-cut-sheet.png"))
    print("  sticker-sheet: riri-kiss-cut-sheet.png")


# --------------------------------------------------------------------------- #
# Mockups
# --------------------------------------------------------------------------- #
def _bg(W, H, color):
    img = Image.new("RGBA", (W, H), color + (255,))
    return img


def _place(base, design, box, pad=0.0):
    art = R.fit_into(design, box[2:], pad_ratio=pad)
    base.alpha_composite(art, (box[0], box[1]))


def mock_tshirt(design, shirt_color, path):
    W = H = 1600
    img = _bg(W, H, R.BRAND["cream"])
    d = ImageDraw.Draw(img)
    cx = W // 2
    # simple t-shirt silhouette
    pts = [
        (cx - 360, 470), (cx - 540, 560), (cx - 440, 720), (cx - 300, 660),
        (cx - 300, 1300), (cx + 300, 1300), (cx + 300, 660), (cx + 440, 720),
        (cx + 540, 560), (cx + 360, 470), (cx + 150, 430),
        (cx, 520), (cx - 150, 430),
    ]
    d.polygon(pts, fill=shirt_color + (255,))
    # collar
    d.arc([cx - 150, 400, cx + 150, 560], 20, 160, fill=(0, 0, 0, 40), width=8)
    _place(img, design, (cx - 330, 640, 660, 620), pad=0.04)
    img.convert("RGB").save(path, quality=90)


def mock_mug(design, path):
    W = H = 1600
    img = _bg(W, H, R.BRAND["mint"])
    d = ImageDraw.Draw(img)
    bx0, by0, bx1, by1 = 470, 520, 1080, 1120
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=40, fill=(255, 255, 255, 255))
    # handle
    d.arc([bx1 - 60, 640, bx1 + 220, 960], -90, 90, fill=(220, 220, 220, 255), width=46)
    _place(img, design, (bx0 + 70, by0 + 70, (bx1 - bx0) - 140, (by1 - by0) - 140), pad=0.04)
    img.convert("RGB").save(path, quality=90)


def mock_tote(design, path):
    W = H = 1600
    img = _bg(W, H, R.BRAND["peach"])
    d = ImageDraw.Draw(img)
    bx0, by0, bx1, by1 = 470, 560, 1130, 1260
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=24, fill=(244, 240, 230, 255))
    # handles
    for off in (-180, 180):
        d.arc([800 + off - 150, 300, 800 + off + 150, 760], 180, 360,
              fill=(214, 200, 178, 255), width=34)
    _place(img, design, (bx0 + 80, by0 + 90, (bx1 - bx0) - 160, (by1 - by0) - 180), pad=0.04)
    img.convert("RGB").save(path, quality=90)


def mock_sheet(path):
    src = Image.open(os.path.join(SHEET, "riri-kiss-cut-sheet.png")).convert("RGBA")
    W = H = 1600
    img = _bg(W, H, R.BRAND["pink"])
    scale = min(1200 / src.width, 1300 / src.height)
    s = src.resize((int(src.width * scale), int(src.height * scale)), Image.LANCZOS)
    # soft shadow
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle(
        [(W - s.width) // 2 + 18, (H - s.height) // 2 + 22,
         (W - s.width) // 2 + s.width + 18, (H - s.height) // 2 + s.height + 22],
        fill=(0, 0, 0, 70))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    img.alpha_composite(s, ((W - s.width) // 2, (H - s.height) // 2))
    img.convert("RGB").save(path, quality=90)


def build_mockups():
    mock_tshirt(R.load("way-too-friendly"), R.BRAND["purple"], os.path.join(MOCK, "tshirt-purple.png"))
    mock_tshirt(R.load("silly"), R.BRAND["ink"], os.path.join(MOCK, "tshirt-dark.png"))
    mock_mug(R.load("super-friendly"), os.path.join(MOCK, "mug.png"))
    mock_tote(Image.open(os.path.join(PRINT, "riri-moods-grid.png")).convert("RGBA"),
              os.path.join(MOCK, "tote-moods-grid.png"))
    mock_sheet(os.path.join(MOCK, "sticker-sheet-mockup.png"))
    print("  mockups: tshirt x2, mug, tote, sticker-sheet")


def write_readme():
    txt = """# Riri Print-on-Demand Merch Pack  👕☕🛍️

Print-ready artwork + ready-to-post mockups for selling physical products with
**no inventory and no upfront cost** using a print-on-demand service.

## What's inside
| Folder | Contents |
|--------|----------|
| `print-files/single-faces/` | High-res transparent PNG of every emotion |
| `print-files/riri-moods-grid.png` | "All the moods" graphic for tees/totes |
| `print-files/caption-designs/` | Face + slogan designs (e.g. NOT TODAY) |
| `sticker-sheet/` | A kiss-cut sticker sheet (sellable as-is) |
| `mockups/` | Studio previews: t-shirts, mug, tote, sticker sheet |

## How to sell it (no inventory!)
1. Create a free shop on **Redbubble**, **Printful + Etsy**, or **Teespring**.
2. Upload the files from `print-files/` to the products you want (tee, mug, tote, sticker…).
3. Use the images in `mockups/` as your listing photos to launch fast.
4. The print-on-demand company prints & ships each order; you keep the profit margin.

> Tip: the **caption designs** ("NOT TODAY", "5 MORE MINUTES") tend to sell best on apparel. 😄
"""
    with open(os.path.join(OUT, "README.md"), "w") as f:
        f.write(txt)


if __name__ == "__main__":
    print("Building Product 3 — Print-on-Demand Merch Pack")
    build_print_files()
    build_sticker_sheet()
    build_mockups()
    write_readme()
    print("Done.\n")
