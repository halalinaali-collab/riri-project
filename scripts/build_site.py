"""Product 4 - Online Shop (static website storefront).

Builds a self-contained, mobile-friendly storefront in products/04-online-shop/:
  * gathers thumbnails of all emotions + product photos into assets/
  * generates index.html + styles.css with a hero, full emotion gallery and the
    three product lines, each with a "Buy" button (drop in your Etsy/Gumroad URL).

Open index.html in any browser, or host it free on GitHub Pages / Netlify.
"""
import os, shutil
import fitz  # pymupdf, used to render a poster thumbnail
from PIL import Image
import riri_common as R

SITE = R.ensure(os.path.join(R.PRODUCTS_DIR, "04-online-shop"))
ASSETS = R.ensure(os.path.join(SITE, "assets"))
EMO = R.ensure(os.path.join(ASSETS, "emotions"))


def gather_assets():
    # emotion thumbnails (256px) for the gallery
    for slug, _ in R.EMOTIONS:
        R.fit_into(R.load(slug), (256, 256), pad_ratio=0.08).save(os.path.join(EMO, f"{slug}.png"))
    # hero
    R.fit_into(R.load("way-too-friendly"), (640, 640), pad_ratio=0.06).save(os.path.join(ASSETS, "hero.png"))
    # product photos
    pod = os.path.join(R.PRODUCTS_DIR, "03-print-on-demand", "mockups")
    shutil.copy(os.path.join(R.PRODUCTS_DIR, "01-sticker-pack", "preview-sheet.png"),
                os.path.join(ASSETS, "product-stickers.png"))
    shutil.copy(os.path.join(pod, "mug.png"), os.path.join(ASSETS, "product-merch.png"))
    shutil.copy(os.path.join(pod, "tshirt-purple.png"), os.path.join(ASSETS, "product-merch-2.png"))
    # printable poster thumbnail
    doc = fitz.open(os.path.join(R.PRODUCTS_DIR, "02-printable-feelings-chart", "feelings-chart_A4.pdf"))
    doc[0].get_pixmap(matrix=fitz.Matrix(1.3, 1.3)).save(os.path.join(ASSETS, "product-printable.png"))
    # planner thumbnail (cover page)
    pdoc = fitz.open(os.path.join(R.PRODUCTS_DIR, "05-kids-planner", "riri-kids-planner_A4.pdf"))
    pdoc[0].get_pixmap(matrix=fitz.Matrix(1.3, 1.3)).save(os.path.join(ASSETS, "product-planner.png"))


def hexc(name):
    return "#%02x%02x%02x" % R.BRAND[name]


def gallery_html():
    items = []
    for slug, name in R.EMOTIONS:
        items.append(
            f'      <figure class="emo"><img loading="lazy" src="assets/emotions/{slug}.png" '
            f'alt="Riri feeling {name.lower()}"><figcaption>{name}</figcaption></figure>')
    return "\n".join(items)


PRODUCTS = [
    dict(img="product-stickers.png", title="Riri Sticker Pack",
         desc="27 hand-drawn emotion stickers for WhatsApp, Telegram & iMessage. Instant digital download.",
         price="$4", cta="Buy on Gumroad", url="#"),
    dict(img="product-printable.png", title="Feelings Chart & Flashcards",
         desc="Printable “How Do You Feel Today?” poster + cut-out flashcards (A4 & US Letter PDFs).",
         price="$6", cta="Buy on Etsy", url="#"),
    dict(img="product-merch.png", title="Riri Merch",
         desc="Mugs, t-shirts, totes & sticker sheets — printed on demand and shipped to your door.",
         price="from $14", cta="Shop Merch", url="#"),
    dict(img="product-planner.png", title="Riri Kids' Planner",
         desc="An 11-page printable planner: mood tracker, weekly spreads, habits, gratitude & more (A4 & Letter PDFs).",
         price="$8", cta="Buy on Etsy", url="#"),
]


def product_cards():
    cards = []
    for p in PRODUCTS:
        cards.append(f"""      <article class="card">
        <div class="card-img"><img src="assets/{p['img']}" alt="{p['title']}"></div>
        <div class="card-body">
          <h3>{p['title']}</h3>
          <p>{p['desc']}</p>
          <div class="card-foot">
            <span class="price">{p['price']}</span>
            <a class="btn" href="{p['url']}">{p['cta']}</a>
          </div>
        </div>
      </article>""")
    return "\n".join(cards)


def write_html():
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Riri — Emotions You Can Feel</title>
<meta name="description" content="Riri is a hand-drawn character with 27 big feelings. Stickers, printables and merch.">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="nav">
  <div class="wrap nav-inner">
    <span class="logo">Riri<span class="dot">.</span></span>
    <nav>
      <a href="#shop">Shop</a>
      <a href="#meet">Meet Riri</a>
      <a href="#about">About</a>
    </nav>
  </div>
</header>

<section class="hero">
  <div class="wrap hero-inner">
    <div class="hero-text">
      <h1>Hi, I'm <span>Riri</span>.</h1>
      <p>I have <strong>27 big feelings</strong> — and you can take them everywhere.
         Stickers for your chats, printables for little ones, and merch to wear your mood.</p>
      <a class="btn big" href="#shop">Start shopping →</a>
    </div>
    <div class="hero-art"><img src="assets/hero.png" alt="Riri smiling"></div>
  </div>
</section>

<section id="shop" class="section">
  <div class="wrap">
    <h2>Shop the collection</h2>
    <p class="lede">Three ways to bring Riri home.</p>
    <div class="cards">
{product_cards()}
    </div>
  </div>
</section>

<section id="meet" class="section alt">
  <div class="wrap">
    <h2>Meet all 27 emotions</h2>
    <p class="lede">Every mood, hand-drawn with love.</p>
    <div class="gallery">
{gallery_html()}
    </div>
  </div>
</section>

<section id="about" class="section">
  <div class="wrap about">
    <h2>About Riri</h2>
    <p>Riri is an original character created by a young artist. Each face is drawn by
       hand to capture a real feeling — from <em>super friendly</em> to <em>way too friendly</em>,
       and everything in between. Every purchase supports an up-and-coming creator. 💜</p>
  </div>
</section>

<footer class="footer">
  <div class="wrap">
    <span class="logo">Riri<span class="dot">.</span></span>
    <p>© <span id="yr"></span> Riri. All artwork is original and protected.</p>
    <p class="small">Replace the “Buy” links with your Etsy / Gumroad / print-on-demand store URLs.</p>
  </div>
</footer>
<script>document.getElementById('yr').textContent = new Date().getFullYear();</script>
</body>
</html>
"""
    with open(os.path.join(SITE, "index.html"), "w") as f:
        f.write(html)


def write_css():
    css = f""":root{{
  --ink:{hexc('ink')}; --purple:{hexc('purple')}; --purple2:{hexc('purple2')};
  --cream:{hexc('cream')}; --peach:{hexc('peach')}; --pink:{hexc('pink')};
  --white:{hexc('white')};
}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Segoe UI',system-ui,-apple-system,sans-serif;color:var(--ink);
  background:var(--cream);line-height:1.6}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 22px}}
a{{color:inherit;text-decoration:none}}
h1,h2,h3{{line-height:1.15}}
.logo{{font-weight:800;font-size:1.5rem;color:var(--purple2)}}
.logo .dot{{color:var(--pink)}}

/* nav */
.nav{{position:sticky;top:0;background:rgba(255,250,242,.92);backdrop-filter:blur(8px);
  border-bottom:1px solid #efe6da;z-index:10}}
.nav-inner{{display:flex;align-items:center;justify-content:space-between;height:64px}}
.nav nav a{{margin-left:22px;font-weight:600;color:var(--ink);opacity:.8}}
.nav nav a:hover{{opacity:1;color:var(--purple2)}}

/* hero */
.hero{{background:linear-gradient(160deg,var(--purple) 0%,var(--purple2) 100%);color:#fff}}
.hero-inner{{display:flex;align-items:center;gap:30px;padding:54px 22px;flex-wrap:wrap}}
.hero-text{{flex:1 1 320px}}
.hero h1{{font-size:3rem;margin-bottom:14px}}
.hero h1 span{{color:#ffe07a}}
.hero p{{font-size:1.18rem;max-width:30ch;opacity:.95}}
.hero-art{{flex:1 1 300px;text-align:center}}
.hero-art img{{width:min(420px,80vw);filter:drop-shadow(0 16px 26px rgba(0,0,0,.25))}}

/* buttons */
.btn{{display:inline-block;background:var(--ink);color:#fff;padding:10px 18px;
  border-radius:999px;font-weight:700;transition:transform .12s ease}}
.btn:hover{{transform:translateY(-2px)}}
.btn.big{{margin-top:22px;background:#fff;color:var(--purple2);font-size:1.05rem;padding:13px 26px}}

/* sections */
.section{{padding:66px 0}}
.section.alt{{background:var(--white)}}
.section h2{{font-size:2rem;text-align:center}}
.lede{{text-align:center;opacity:.7;margin-bottom:34px}}

/* product cards */
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px}}
.card{{background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 10px 30px rgba(90,70,120,.10);
  display:flex;flex-direction:column}}
.card-img{{background:var(--cream);aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.card-img img{{width:100%;height:100%;object-fit:cover}}
.card-body{{padding:20px;display:flex;flex-direction:column;flex:1}}
.card-body h3{{font-size:1.25rem;margin-bottom:8px}}
.card-body p{{opacity:.78;font-size:.96rem;flex:1}}
.card-foot{{display:flex;align-items:center;justify-content:space-between;margin-top:16px}}
.price{{font-weight:800;color:var(--purple2);font-size:1.1rem}}

/* gallery */
.gallery{{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:14px}}
.emo{{background:var(--cream);border-radius:16px;padding:10px;text-align:center;
  transition:transform .12s ease}}
.emo:hover{{transform:translateY(-4px) rotate(-2deg)}}
.emo img{{width:100%;aspect-ratio:1/1;object-fit:contain}}
.emo figcaption{{font-size:.8rem;font-weight:600;margin-top:4px;opacity:.8}}

/* about + footer */
.about{{max-width:640px;text-align:center}}
.about p{{margin-top:14px;font-size:1.08rem}}
.footer{{background:var(--ink);color:#fff;padding:40px 0;text-align:center}}
.footer .logo{{color:#fff}}
.footer p{{opacity:.8;margin-top:8px}}
.footer .small{{opacity:.5;font-size:.82rem;margin-top:14px}}

@media(max-width:560px){{.hero h1{{font-size:2.3rem}}}}
"""
    with open(os.path.join(SITE, "styles.css"), "w") as f:
        f.write(css)


def write_readme():
    txt = """# Riri Online Shop (Website)  🌐

A ready-to-launch storefront that shows off Riri and links to all the products.

## What's inside
- `index.html` — the full website (hero, shop, all 27 emotions, about)
- `styles.css` — the styling
- `assets/` — all images the site uses

## How to use it
1. **Preview:** double-click `index.html` to open it in any browser.
2. **Add your store links:** open `index.html`, find the three `href="#"` buy
   buttons and replace them with your real **Etsy / Gumroad / Redbubble** URLs.
3. **Publish for free:**
   - **GitHub Pages** — push the repo and enable Pages, or
   - **Netlify Drop** — drag this folder onto https://app.netlify.com/drop
4. Share the link everywhere (TikTok, Instagram bio, etc.) to drive sales.
"""
    with open(os.path.join(SITE, "README.md"), "w") as f:
        f.write(txt)


if __name__ == "__main__":
    print("Building Product 4 — Online Shop website")
    gather_assets()
    write_html()
    write_css()
    write_readme()
    print("  index.html + styles.css + assets/")
    print("Done.\n")
