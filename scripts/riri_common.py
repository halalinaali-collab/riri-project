"""Shared configuration for all Riri product builders.

Defines the emotion catalogue (slug -> friendly label) and small helpers
used across the sticker, printable, merch and website generators.
"""
import os
from PIL import Image

# --- paths ------------------------------------------------------------------
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_DIR = os.path.join(ROOT, "source-emotions")
PRODUCTS_DIR = os.path.join(ROOT, "products")

# Friendly, customer-facing labels for every emotion in the set.
# Order is intentional: a gentle "feelings journey" that reads nicely on a
# poster and in a gallery (warm -> playful -> big feelings -> calm).
EMOTIONS = [
    ("friendly",          "Friendly"),
    ("super-friendly",    "Super Friendly"),
    ("way-too-friendly",  "Way Too Friendly"),
    ("silly",             "Silly"),
    ("curious",           "Curious"),
    ("surprised",         "Surprised"),
    ("grateful",          "Grateful"),
    ("calm",              "Calm"),
    ("brave",             "Brave"),
    ("shy",               "Shy"),
    ("embarrassed",       "Embarrassed"),
    ("nervous",           "Nervous"),
    ("worried",           "Worried"),
    ("confused",          "Confused"),
    ("bored",             "Bored"),
    ("sleepy",            "Sleepy"),
    ("lonely",            "Lonely"),
    ("sad",               "Sad"),
    ("disappointed",      "Disappointed"),
    ("jealous",           "Jealous"),
    ("scared",            "Scared"),
    ("frustrated",        "Frustrated"),
    ("angry",             "Angry"),
    ("watch-out",         "Watch Out!"),
    ("do-not-come-close", "Do Not Come Close"),
    ("lifting-heavy",     "Lifting Heavy"),
    ("exploded",          "Exploded!"),
]

# Brand palette (lifted from the soft purple/cream look of the artwork).
BRAND = {
    "ink":     (60, 48, 72),       # deep aubergine for text/outlines
    "purple":  (166, 138, 214),    # Riri's signature collar purple
    "purple2": (138, 110, 196),
    "cream":   (255, 250, 242),    # warm paper background
    "peach":   (255, 224, 199),
    "mint":    (181, 224, 207),
    "yellow":  (255, 213, 128),
    "pink":    (247, 195, 212),
    "white":   (255, 255, 255),
}

FONT_CANDIDATES = {
    "bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    "regular": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ],
}


def font(weight, size):
    """Load a TrueType font at the requested size, falling back gracefully."""
    from PIL import ImageFont
    for path in FONT_CANDIDATES.get(weight, FONT_CANDIDATES["regular"]):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def source_path(slug):
    return os.path.join(SOURCE_DIR, f"Riri-{slug}.png")


def load(slug):
    """Open a source emotion as RGBA."""
    return Image.open(source_path(slug)).convert("RGBA")


def trimmed(img, pad_ratio=0.0):
    """Crop to the artwork's non-transparent bounding box, optional padding."""
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
    if pad_ratio:
        pad = int(max(img.size) * pad_ratio)
        canvas = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
        canvas.paste(img, (pad, pad), img)
        img = canvas
    return img


def fit_into(img, box, pad_ratio=0.08):
    """Return img scaled to fit centered inside a transparent box (w, h)."""
    bw, bh = box
    art = trimmed(img)
    avail_w = int(bw * (1 - 2 * pad_ratio))
    avail_h = int(bh * (1 - 2 * pad_ratio))
    scale = min(avail_w / art.width, avail_h / art.height)
    new = art.resize((max(1, int(art.width * scale)), max(1, int(art.height * scale))), Image.LANCZOS)
    canvas = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    canvas.paste(new, ((bw - new.width) // 2, (bh - new.height) // 2), new)
    return canvas


def ensure(path):
    os.makedirs(path, exist_ok=True)
    return path
