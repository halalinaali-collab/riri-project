"""Product 2 - Printable Feelings Chart & Flashcards (instant-download PDFs).

Generates print-ready PDFs (vector text, 1024px art) for home or shop printing:
  * feelings-chart_A4.pdf / _Letter.pdf  -> a "How do you feel today?" wall poster
  * flashcards_A4.pdf / _Letter.pdf       -> cut-out emotion cards (6 per page)

Sold as instant downloads on Etsy to parents, teachers, SLPs and therapists.
"""
import os, tempfile
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import riri_common as R

OUT = R.ensure(os.path.join(R.PRODUCTS_DIR, "02-printable-feelings-chart"))
_TMP = tempfile.mkdtemp(prefix="riri_trim_")


def trimmed_reader(slug):
    """Trimmed PNG path cached on disk, returned as an ImageReader."""
    p = os.path.join(_TMP, f"{slug}.png")
    if not os.path.exists(p):
        R.trimmed(R.load(slug), pad_ratio=0.02).save(p)
    return p


def rgb(name):
    return tuple(c / 255 for c in R.BRAND[name])


def draw_centered(c, text, cx, y, font_name, size, color):
    c.setFont(font_name, size)
    c.setFillColorRGB(*color)
    c.drawCentredString(cx, y, text)


def build_poster(pagesize, path):
    W, H = pagesize
    c = canvas.Canvas(path, pagesize=pagesize)

    # background
    c.setFillColorRGB(*rgb("cream")); c.rect(0, 0, W, H, fill=1, stroke=0)
    # header band
    band = 26 * mm
    c.setFillColorRGB(*rgb("purple")); c.rect(0, H - band, W, band, fill=1, stroke=0)
    draw_centered(c, "How Do You Feel Today?", W / 2, H - band + 7 * mm,
                  "Helvetica-Bold", 22, rgb("white"))

    margin = 10 * mm
    cols = 4
    top = H - band - 6 * mm
    bottom = 12 * mm
    rows = (len(R.EMOTIONS) + cols - 1) // cols
    cell_w = (W - 2 * margin) / cols
    cell_h = (top - bottom) / rows
    art = min(cell_w, cell_h) * 0.66

    for i, (slug, name) in enumerate(R.EMOTIONS):
        r, col = divmod(i, cols)
        cx = margin + cell_w * col + cell_w / 2
        cell_top = top - r * cell_h
        c.drawImage(trimmed_reader(slug), cx - art / 2, cell_top - art - 1 * mm,
                    width=art, height=art, mask="auto", preserveAspectRatio=True)
        draw_centered(c, name, cx, cell_top - art - 6 * mm, "Helvetica-Bold", 9.5, rgb("ink"))

    draw_centered(c, "Riri  •  Point to the face that matches your feeling",
                  W / 2, 5 * mm, "Helvetica", 8, rgb("purple2"))
    c.showPage(); c.save()
    print(f"  {os.path.basename(path)}")


def build_flashcards(pagesize, path):
    W, H = pagesize
    c = canvas.Canvas(path, pagesize=pagesize)
    cols, rows = 2, 3
    per_page = cols * rows
    margin = 12 * mm
    gw = (W - 2 * margin) / cols
    gh = (H - 2 * margin) / rows

    for i, (slug, name) in enumerate(R.EMOTIONS):
        if i % per_page == 0:
            if i:
                c.showPage()
            c.setFillColorRGB(*rgb("cream")); c.rect(0, 0, W, H, fill=1, stroke=0)
        idx = i % per_page
        r, col = divmod(idx, cols)
        x = margin + col * gw
        y = H - margin - (r + 1) * gh
        pad = 4 * mm
        # card with dashed cut border
        c.setDash(3, 3); c.setStrokeColorRGB(*rgb("purple2")); c.setLineWidth(1)
        c.setFillColorRGB(*rgb("white"))
        c.roundRect(x + pad, y + pad, gw - 2 * pad, gh - 2 * pad, 6 * mm, fill=1, stroke=1)
        c.setDash()
        art = min(gw, gh) * 0.55
        cx = x + gw / 2
        c.drawImage(trimmed_reader(slug), cx - art / 2, y + gh / 2 - art / 2 + 6 * mm,
                    width=art, height=art, mask="auto", preserveAspectRatio=True)
        draw_centered(c, name, cx, y + pad + 9 * mm, "Helvetica-Bold", 16, rgb("ink"))
    c.showPage(); c.save()
    print(f"  {os.path.basename(path)}")


def write_readme():
    txt = """# Riri Printable Feelings Chart & Flashcards  🖨️

Instant-download PDFs that help kids name their feelings — and help you make money.

## What's inside
| File | What it is |
|------|------------|
| `feelings-chart_A4.pdf` / `_Letter.pdf` | A "How Do You Feel Today?" wall poster with all 27 emotions |
| `flashcards_A4.pdf` / `_Letter.pdf` | Cut-out emotion cards, 6 per page, with dashed cut lines |

Both A4 (most of the world) and US Letter (USA/Canada) sizes are included so any
customer can print at home or at a copy shop.

## Who buys this
Parents, preschool & primary teachers, speech therapists (SLPs), occupational
therapists and counsellors love printable emotion/feelings resources.

## How to sell it
1. List on **Etsy** as a *digital download* — buyers get the PDFs instantly.
2. Use a photo of the poster (or the sticker `preview-sheet.png`) as the cover.
3. Suggested price: **$4–8** per pack. No printing or shipping on your side.
4. Bundle the chart + flashcards together for better value.
"""
    with open(os.path.join(OUT, "README.md"), "w") as f:
        f.write(txt)


if __name__ == "__main__":
    print("Building Product 2 — Printable Feelings Chart & Flashcards")
    build_poster(A4, os.path.join(OUT, "feelings-chart_A4.pdf"))
    build_poster(letter, os.path.join(OUT, "feelings-chart_Letter.pdf"))
    build_flashcards(A4, os.path.join(OUT, "flashcards_A4.pdf"))
    build_flashcards(letter, os.path.join(OUT, "flashcards_Letter.pdf"))
    write_readme()
    print("Done.\n")
