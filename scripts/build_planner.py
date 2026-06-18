"""Product 5 - Riri Kids' Planner (print-ready, editable in Adobe).

Generates a complete printable planner PDF in A4 and US Letter:
  cover, all-about-me, weekly mood tracker, weekly spread, daily page,
  habit tracker, homework tracker, gratitude, reward chart, notes, back cover.

Vector text + placed PNG art, so it prints crisply and can be opened/refined in
Adobe (Illustrator/InDesign place the same source PNGs; see the README).
"""
import os, tempfile
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
import riri_common as R

OUT = R.ensure(os.path.join(R.PRODUCTS_DIR, "05-kids-planner"))
_TMP = tempfile.mkdtemp(prefix="riri_planner_")


def reader(slug):
    p = os.path.join(_TMP, f"{slug}.png")
    if not os.path.exists(p):
        R.trimmed(R.load(slug), pad_ratio=0.02).save(p)
    return p


def rgb(name):
    return tuple(c / 255 for c in R.BRAND[name])


class Planner:
    def __init__(self, pagesize, path):
        self.W, self.H = pagesize
        self.c = canvas.Canvas(path, pagesize=pagesize)
        self.m = 14 * mm

    # ---- primitives ----
    def bg(self, color="cream"):
        self.c.setFillColorRGB(*rgb(color)); self.c.rect(0, 0, self.W, self.H, fill=1, stroke=0)

    def center(self, text, y, size, color="ink", fontname="Helvetica-Bold"):
        self.c.setFont(fontname, size); self.c.setFillColorRGB(*rgb(color))
        self.c.drawCentredString(self.W / 2, y, text)

    def text(self, x, y, s, size, color="ink", fontname="Helvetica-Bold"):
        self.c.setFont(fontname, size); self.c.setFillColorRGB(*rgb(color))
        self.c.drawString(x, y, s)

    def header(self, title, face="friendly"):
        """Rounded purple title band with a little Riri face."""
        c = self.c
        bh = 20 * mm
        top = self.H - self.m
        c.setFillColorRGB(*rgb("purple"))
        c.roundRect(self.m, top - bh, self.W - 2 * self.m, bh, 8 * mm, fill=1, stroke=0)
        c.setFont("Helvetica-Bold", 20); c.setFillColorRGB(*rgb("white"))
        c.drawString(self.m + 9 * mm, top - bh + 6.5 * mm, title)
        c.drawImage(reader(face), self.W - self.m - 22 * mm, top - bh + 1.5 * mm,
                    width=17 * mm, height=17 * mm, mask="auto", preserveAspectRatio=True)
        return top - bh - 8 * mm  # y just below the header

    def box(self, x, y, w, h, fill="white", radius=5 * mm, stroke="peach"):
        self.c.setFillColorRGB(*rgb(fill))
        self.c.setStrokeColorRGB(*rgb(stroke)); self.c.setLineWidth(1)
        self.c.roundRect(x, y, w, h, radius, fill=1, stroke=1)

    def lines(self, x, y_top, w, n, gap=9 * mm, color="peach"):
        self.c.setStrokeColorRGB(*rgb(color)); self.c.setLineWidth(0.8)
        for i in range(n):
            yy = y_top - i * gap
            self.c.line(x, yy, x + w, yy)

    def circle(self, cx, cy, r, stroke="purple2"):
        self.c.setStrokeColorRGB(*rgb(stroke)); self.c.setLineWidth(1)
        self.c.circle(cx, cy, r, fill=0, stroke=1)

    def label(self, x, y, s, color="purple2"):
        self.text(x, y, s, 11, color=color)

    def page(self):
        self.c.showPage()

    def save(self):
        self.c.save()

    # ---- pages ----
    def cover(self):
        self.bg("purple")
        self.c.setFillColorRGB(*rgb("purple2"))
        self.c.roundRect(self.m, self.m, self.W - 2 * self.m, self.H - 2 * self.m, 12 * mm, fill=1, stroke=0)
        self.center("My Planner", self.H * 0.74, 46, color="white")
        size = self.W * 0.5
        self.c.drawImage(reader("way-too-friendly"), (self.W - size) / 2, self.H * 0.40,
                         width=size, height=size, mask="auto", preserveAspectRatio=True)
        self.center("a Riri planner", self.H * 0.36, 18, color="cream", fontname="Helvetica")
        # name line
        self.c.setFillColorRGB(*rgb("white"))
        self.c.roundRect(self.W * 0.2, self.H * 0.2, self.W * 0.6, 16 * mm, 4 * mm, fill=1, stroke=0)
        self.text(self.W * 0.2 + 6 * mm, self.H * 0.2 + 6 * mm, "This planner belongs to:", 11, color="purple2")
        self.page()

    def all_about_me(self):
        self.bg()
        y = self.header("All About Me", face="friendly")
        boxes = ["My name is", "My age is", "My favourite colour", "My best friend",
                 "I am really good at", "When I grow up I want to be"]
        bw = (self.W - 2 * self.m - 8 * mm) / 2
        bh = 26 * mm
        for i, t in enumerate(boxes):
            r, col = divmod(i, 2)
            x = self.m + col * (bw + 8 * mm)
            yy = y - 6 * mm - r * (bh + 7 * mm)
            self.box(x, yy - bh, bw, bh)
            self.label(x + 5 * mm, yy - 8 * mm, t)
            self.lines(x + 5 * mm, yy - 17 * mm, bw - 10 * mm, 1)
        # mood of the day faces strip
        self.text(self.m, y - 6 * mm - 3 * (bh + 7 * mm) - 2 * mm, "Today I feel...", 13)
        strip = ["friendly", "silly", "calm", "sleepy", "sad", "angry"]
        fs = 16 * mm
        for i, s in enumerate(strip):
            self.c.drawImage(reader(s), self.m + i * (fs + 6 * mm),
                             y - 6 * mm - 3 * (bh + 7 * mm) - 2 * mm - fs - 4 * mm,
                             width=fs, height=fs, mask="auto", preserveAspectRatio=True)
        self.page()

    def mood_tracker(self):
        self.bg()
        y = self.header("My Mood Tracker", face="super-friendly")
        self.text(self.m, y - 4 * mm, "Circle how you feel each day this week:", 12, color="purple2")
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        faces = ["friendly", "silly", "calm", "sad", "angry", "scared"]
        col0 = self.m + 34 * mm
        usable = self.W - self.m - col0
        step = usable / len(faces)
        top = y - 14 * mm
        # face header row
        for j, s in enumerate(faces):
            self.c.drawImage(reader(s), col0 + j * step + (step - 11 * mm) / 2, top,
                             width=11 * mm, height=11 * mm, mask="auto", preserveAspectRatio=True)
        rowtop = top - 5 * mm
        rh = (rowtop - self.m - 4 * mm) / len(days)
        for i, d in enumerate(days):
            cy = rowtop - i * rh - rh / 2
            self.text(self.m, cy - 3, d, 11)
            for j in range(len(faces)):
                self.circle(col0 + j * step + step / 2, cy, 4.5 * mm)
        self.page()

    def weekly_spread(self):
        self.bg()
        y = self.header("My Week", face="curious")
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        # 7 day boxes (2 columns) + a notes box
        bw = (self.W - 2 * self.m - 8 * mm) / 2
        bh = (y - self.m - 6 * mm - 3 * 7 * mm) / 4
        items = days + ["This week's goal"]
        for i, d in enumerate(items):
            r, col = divmod(i, 2)
            x = self.m + col * (bw + 8 * mm)
            yy = y - 4 * mm - r * (bh + 7 * mm)
            self.box(x, yy - bh, bw, bh, fill="white",
                     stroke="purple" if d == "This week's goal" else "peach")
            self.label(x + 5 * mm, yy - 7.5 * mm, d)
            self.lines(x + 5 * mm, yy - 14 * mm, bw - 10 * mm, max(1, int((bh - 14 * mm) / (7 * mm))), gap=7 * mm)
        self.page()

    def daily_page(self):
        self.bg()
        y = self.header("My Day", face="grateful")
        half = (self.W - 2 * self.m - 8 * mm) / 2
        # left: to-do with checkboxes
        self.label(self.m, y - 4 * mm, "Things to do")
        for i in range(8):
            yy = y - 12 * mm - i * 9 * mm
            self.c.setStrokeColorRGB(*rgb("purple2")); self.c.setLineWidth(1)
            self.c.roundRect(self.m, yy - 3 * mm, 5 * mm, 5 * mm, 1.2 * mm, fill=0, stroke=1)
            self.c.setStrokeColorRGB(*rgb("peach"))
            self.c.line(self.m + 8 * mm, yy - 3.5 * mm, self.m + half - 4 * mm, yy - 3.5 * mm)
        # right: schedule
        rx = self.m + half + 8 * mm
        self.label(rx, y - 4 * mm, "My schedule")
        for i in range(8):
            yy = y - 12 * mm - i * 9 * mm
            self.text(rx, yy - 3 * mm, f"{8+i}:00", 9, color="purple2", fontname="Helvetica")
            self.c.setStrokeColorRGB(*rgb("peach"))
            self.c.line(rx + 12 * mm, yy - 3.5 * mm, self.W - self.m, yy - 3.5 * mm)
        # bottom: how was today
        by = self.m + 6 * mm
        self.box(self.m, by, self.W - 2 * self.m, 24 * mm, fill="white", stroke="purple")
        self.label(self.m + 5 * mm, by + 18 * mm, "How was today?")
        self.lines(self.m + 5 * mm, by + 11 * mm, self.W - 2 * self.m - 10 * mm, 1)
        self.page()

    def habit_tracker(self):
        self.bg()
        y = self.header("Habit Tracker", face="brave")
        habits = ["Brush my teeth", "Make my bed", "Read a book", "Help at home",
                  "Drink water", "Be kind", "Tidy my room"]
        days = ["M", "T", "W", "T", "F", "S", "S"]
        col0 = self.m + 50 * mm
        step = (self.W - self.m - col0) / 7
        top = y - 8 * mm
        for j, d in enumerate(days):
            self.text(col0 + j * step + step / 2 - 2, top, d, 11, color="purple2")
        rh = (top - self.m - 6 * mm) / len(habits)
        for i, hb in enumerate(habits):
            cy = top - 6 * mm - i * rh - rh / 2
            self.text(self.m, cy - 3, hb, 11)
            for j in range(7):
                self.circle(col0 + j * step + step / 2, cy, 4 * mm)
        self.page()

    def homework(self):
        self.bg()
        y = self.header("Homework", face="confused")
        headers = ["Subject", "What to do", "Due", "Done"]
        widths = [0.22, 0.48, 0.18, 0.12]
        x = self.m
        colx = [self.m]
        for w in widths:
            x += w * (self.W - 2 * self.m); colx.append(x)
        top = y - 4 * mm
        for k, hname in enumerate(headers):
            self.text(colx[k] + 3 * mm, top - 6 * mm, hname, 11, color="purple2")
        rows = 9
        rh = (top - 8 * mm - self.m) / rows
        self.c.setStrokeColorRGB(*rgb("peach")); self.c.setLineWidth(0.8)
        for i in range(rows + 1):
            yy = top - 9 * mm - i * rh
            self.c.line(self.m, yy, self.W - self.m, yy)
        for cx in colx:
            self.c.line(cx, top - 9 * mm, cx, top - 9 * mm - rows * rh)
        self.page()

    def gratitude(self):
        self.bg()
        y = self.header("I Am Grateful For", face="grateful")
        size = 30 * mm
        self.c.drawImage(reader("grateful"), self.W / 2 - size / 2, y - size - 2 * mm,
                         width=size, height=size, mask="auto", preserveAspectRatio=True)
        yy = y - size - 12 * mm
        self.text(self.m, yy, "Three good things about today:", 13)
        for i in range(3):
            cy = yy - 12 * mm - i * 18 * mm
            self.center(str(i + 1), cy, 16, color="purple2")
            self.lines(self.m + 12 * mm, cy - 1 * mm, self.W - 2 * self.m - 12 * mm, 1)
            self.lines(self.m + 12 * mm, cy - 8 * mm, self.W - 2 * self.m - 12 * mm, 1)
        self.page()

    def reward_chart(self):
        self.bg()
        y = self.header("My Reward Chart", face="way-too-friendly")
        self.text(self.m, y - 4 * mm, "Colour a star every time you do something great!", 12, color="purple2")
        cols, rows = 5, 5
        gw = (self.W - 2 * self.m) / cols
        top = y - 12 * mm
        gh = (top - self.m - 10 * mm) / rows
        for i in range(rows):
            for j in range(cols):
                cx = self.m + j * gw + gw / 2
                cy = top - i * gh - gh / 2
                self._star(cx, cy, min(gw, gh) * 0.32)
        self.box(self.m, self.m, self.W - 2 * self.m, 9 * mm, fill="white", stroke="purple")
        self.text(self.m + 4 * mm, self.m + 3 * mm, "My reward when the chart is full:", 11, color="purple2")
        self.page()

    def _star(self, cx, cy, r):
        import math
        pts = []
        for k in range(10):
            ang = math.pi / 2 + k * math.pi / 5
            rr = r if k % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        p = self.c.beginPath(); p.moveTo(*pts[0])
        for pt in pts[1:]:
            p.lineTo(*pt)
        p.close()
        self.c.setStrokeColorRGB(*rgb("yellow")); self.c.setLineWidth(1.4)
        self.c.drawPath(p, fill=0, stroke=1)

    def notes(self):
        self.bg()
        y = self.header("Notes & Doodles", face="silly")
        # dotted grid
        self.c.setFillColorRGB(*rgb("peach"))
        gx = 8 * mm
        xx = self.m + 4 * mm
        while xx < self.W - self.m:
            yy = y - 4 * mm
            while yy > self.m + 4 * mm:
                self.c.circle(xx, yy, 0.5, fill=1, stroke=0)
                yy -= gx
            xx += gx
        self.page()

    def back_cover(self):
        self.bg("purple")
        self.c.setFillColorRGB(*rgb("purple2"))
        self.c.roundRect(self.m, self.m, self.W - 2 * self.m, self.H - 2 * self.m, 12 * mm, fill=1, stroke=0)
        size = self.W * 0.42
        self.c.drawImage(reader("grateful"), (self.W - size) / 2, self.H * 0.46,
                         width=size, height=size, mask="auto", preserveAspectRatio=True)
        self.center("You did amazing today!", self.H * 0.4, 22, color="white")
        self.center("see you tomorrow  —  Riri", self.H * 0.34, 14, color="cream", fontname="Helvetica")
        self.page()


def build(pagesize, path):
    p = Planner(pagesize, path)
    p.cover()
    p.all_about_me()
    p.mood_tracker()
    p.weekly_spread()
    p.daily_page()
    p.habit_tracker()
    p.homework()
    p.gratitude()
    p.reward_chart()
    p.notes()
    p.back_cover()
    p.save()
    print(f"  {os.path.basename(path)} (11 pages)")


def write_readme():
    txt = """# Riri Kids' Planner  📓

A complete, print-ready printable planner for kids, starring Riri.

## What's inside
| File | Size |
|------|------|
| `riri-kids-planner_A4.pdf` | A4 (rest of world) |
| `riri-kids-planner_Letter.pdf` | US Letter (USA/Canada) |

**11 pages:** Cover · All About Me · Mood Tracker · Weekly Spread · Daily Page ·
Habit Tracker · Homework · Gratitude · Reward Chart · Notes & Doodles · Back Cover.

## Editing it in Adobe
The PDFs are print-ready as-is, but if you want to customise:
- **Illustrator / Acrobat:** open the PDF directly to tweak text, colours and art.
- **InDesign (recommended for big changes):** rebuild the layout and `File > Place`
  the artwork from `../../source-emotions/` (1024px transparent PNGs). For a razor-sharp
  cover, run a face through **Image Trace** in Illustrator first to vectorise it.
- Keep **300 DPI / CMYK** and add **3mm bleed** if a print shop will trim it.

## How to sell it
- List on **Etsy** as an instant digital download (planners are a top category).
- Bundle with the **Feelings Chart** (Product 2) for a "feelings + planner" pack.
- Suggested price: **$5–10**. Offer a free 1-page sampler to attract buyers.
"""
    with open(os.path.join(OUT, "README.md"), "w") as f:
        f.write(txt)


if __name__ == "__main__":
    print("Building Product 5 — Kids' Planner")
    build(A4, os.path.join(OUT, "riri-kids-planner_A4.pdf"))
    build(letter, os.path.join(OUT, "riri-kids-planner_Letter.pdf"))
    write_readme()
    print("Done.\n")
