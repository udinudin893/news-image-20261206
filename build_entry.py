#!/usr/bin/env python3
"""Build entry.png for news-image-20261206 — THE WORLD TODAY, Sunday 6 Dec 2026.

Layout (1024x1024, newspaper front page):
  masthead (0-96) | hero art + headline (96-520) | 2x3 story grid (520-916)
  | ticker strip (924-1024)
All art is drawn with Pillow at build time only; the committed entry.png is
copied verbatim by main.py (stdlib only) at judge time.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- panel art
def art_tunnel(size):
    w, h = size
    img = Image.new("RGB", size, (16, 14, 18))
    d = ImageDraw.Draw(img)
    # tunnel mouth glow
    glow = Image.new("RGB", size, (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((w // 2 - 90, -40, w // 2 + 90, h + 30), fill=(255, 122, 26))
    glow = glow.filter(ImageFilter.GaussianBlur(28))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L").point(lambda p: p * 3 // 4)), 0.9)
    d = ImageDraw.Draw(img)
    # tunnel arch
    d.pieslice((w // 2 - 120, -30, w // 2 + 120, h + 40), 180, 360, fill=(38, 30, 34))
    d.pieslice((w // 2 - 92, -6, w // 2 + 92, h + 20), 180, 360, fill=(255, 140, 30))
    # flames
    for (x0, y0, x1, y1, col) in [
        (w // 2 - 55, h - 78, w // 2 + 55, h - 8, (255, 190, 40)),
        (w // 2 - 38, h - 58, w // 2 + 38, h - 8, (255, 230, 120)),
        (w // 2 - 18, h - 38, w // 2 + 18, h - 8, (255, 250, 200)),
    ]:
        d.polygon([(x0, y1), ((x0 + x1) // 2, y0), (x1, y1)], fill=col)
    # road
    d.polygon([(0, h), (w // 2 - 46, h - 66), (w // 2 + 46, h - 66), (w, h)], fill=(28, 26, 30))
    d.line([(w // 2 - 8, h), (w // 2 - 2, h - 66)], fill=(240, 200, 60), width=3)
    d.line([(w // 2 + 8, h), (w // 2 + 2, h - 66)], fill=(240, 200, 60), width=3)
    return img


def art_mine(size):
    w, h = size
    img = Image.new("RGB", size, (24, 22, 30))
    d = ImageDraw.Draw(img)
    # mountains
    d.polygon([(0, h), (w * 0.28, h * 0.30), (w * 0.55, h)], fill=(40, 38, 52))
    d.polygon([(w * 0.35, h), (w * 0.72, h * 0.18), (w, h)], fill=(52, 48, 66))
    # red alert glow
    glow = Image.new("RGB", size, (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((w // 2 - 70, h // 2 - 70, w // 2 + 70, h // 2 + 70), fill=(220, 40, 30))
    glow = glow.filter(ImageFilter.GaussianBlur(30))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L").point(lambda p: p // 2)), 0.8)
    d = ImageDraw.Draw(img)
    # mine headframe
    cx = w // 2
    d.line([(cx - 34, h), (cx - 12, h * 0.34)], fill=(10, 10, 14), width=6)
    d.line([(cx + 34, h), (cx + 12, h * 0.34)], fill=(10, 10, 14), width=6)
    d.line([(cx - 24, h * 0.62), (cx + 24, h * 0.62)], fill=(10, 10, 14), width=5)
    d.rectangle((cx - 16, h * 0.28, cx + 16, h * 0.42), fill=(10, 10, 14))
    d.line([(cx, h * 0.42), (cx, h)], fill=(200, 200, 210), width=2)
    return img


def art_f16(size):
    w, h = size
    img = Image.new("RGB", size, (18, 52, 86))
    d = ImageDraw.Draw(img)
    # sky glow + sun
    d.ellipse((w - 78, 8, w - 18, 68), fill=(255, 214, 130))
    d.ellipse((w - 70, 16, w - 26, 60), fill=(255, 240, 190))
    # sea
    d.rectangle((0, h * 0.62, w, h), fill=(10, 34, 58))
    for i in range(5):
        y = int(h * 0.68 + i * 9)
        d.line([(8, y), (w - 8, y)], fill=(60, 120, 170), width=2)
    # jet silhouette (side view, nose right): fuselage, swept wing, tail fin
    cx, cy = w // 2 - 6, h * 0.30
    fus = [(cx - 78, cy + 2), (cx - 20, cy - 3), (cx + 30, cy - 3), (cx + 92, cy + 2),
           (cx + 96, cy + 5), (cx + 30, cy + 7), (cx - 20, cy + 8), (cx - 78, cy + 6)]
    d.polygon(fus, fill=(8, 10, 16))
    # swept wing below fuselage
    d.polygon([(cx - 8, cy + 6), (cx + 22, cy + 6), (cx - 12, cy + 34), (cx - 34, cy + 34)],
              fill=(8, 10, 16))
    # tail fin above rear
    d.polygon([(cx - 62, cy - 2), (cx - 48, cy - 2), (cx - 58, cy - 26), (cx - 72, cy - 26)],
              fill=(8, 10, 16))
    # exhaust trail
    d.line([(cx - 78, cy + 4), (cx - 118, cy + 8)], fill=(255, 180, 90), width=3)
    # rescue boat
    bx, by = w * 0.68, h * 0.80
    d.polygon([(bx - 34, by), (bx + 34, by), (bx + 24, by + 12), (bx - 24, by + 12)], fill=(220, 70, 40))
    d.rectangle((bx - 8, by - 14, bx + 8, by), fill=(240, 240, 240))
    return img


def art_riyadh(size):
    w, h = size
    img = Image.new("RGB", size, (122, 58, 24))
    d = ImageDraw.Draw(img)
    d.ellipse((w * 0.68, -30, w * 0.68 + 110, 80), fill=(255, 196, 110))
    # skyline
    for i, bh in enumerate([52, 78, 60, 92, 66, 84, 48]):
        x0 = 8 + i * 46
        d.rectangle((x0, h - 46 - bh, x0 + 34, h - 46), fill=(52, 26, 14))
    # dunes
    d.polygon([(0, h), (0, h - 40), (w * 0.5, h - 62), (w, h - 30), (w, h)], fill=(168, 96, 40))
    d.polygon([(0, h), (0, h - 18), (w * 0.6, h - 34), (w, h - 12), (w, h)], fill=(198, 128, 58))
    # missile arc + warning flare
    d.arc((w * 0.55, -60, w * 1.15, h * 0.55), 200, 330, fill=(255, 230, 160), width=3)
    d.ellipse((w * 0.80 - 6, h * 0.16 - 6, w * 0.80 + 6, h * 0.16 + 6), fill=(255, 240, 180))
    return img


def art_troops(size):
    w, h = size
    img = Image.new("RGB", size, (14, 26, 44))
    d = ImageDraw.Draw(img)
    # searchlight beams
    for x0 in (w * 0.2, w * 0.55, w * 0.85):
        d.polygon([(x0, h), (x0 - 26, 0), (x0 + 26, 0)], fill=(38, 58, 92))
    # helmet silhouettes
    for i in range(6):
        x = 22 + i * 52
        d.pieslice((x, h - 52, x + 40, h - 12), 180, 360, fill=(6, 10, 20))
        d.rectangle((x - 3, h - 22, x + 43, h - 16), fill=(6, 10, 20))
        d.rectangle((x + 8, h - 14, x + 32, h), fill=(6, 10, 20))
    # red poppies
    for (x, y) in [(40, 26), (w - 44, 34), (w // 2 + 30, 20)]:
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(200, 40, 36))
    return img


def art_space(size):
    w, h = size
    img = Image.new("RGB", size, (8, 10, 26))
    d = ImageDraw.Draw(img)
    # stars
    for (x, y, r) in [(30, 18, 2), (90, 34, 1), (150, 14, 2), (210, 30, 1),
                      (260, 16, 2), (300, 44, 1), (60, 52, 1), (180, 48, 2), (235, 58, 1)]:
        d.ellipse((x - r, y - r, x + r, y + r), fill=(220, 226, 240))
    # earth curve at bottom
    d.pieslice((-w * 0.25, h * 0.62, w * 1.25, h * 1.9), 180, 360, fill=(28, 88, 150))
    d.pieslice((-w * 0.25, h * 0.62, w * 1.25, h * 1.9), 180, 360, outline=(120, 190, 240), width=2)
    # satellite
    sx, sy = w * 0.30, h * 0.30
    d.rectangle((sx - 26, sy - 5, sx - 8, sy + 5), fill=(200, 205, 215))
    d.rectangle((sx + 8, sy - 5, sx + 26, sy + 5), fill=(160, 166, 180))
    d.rectangle((sx - 8, sy - 8, sx + 8, sy + 8), fill=(230, 234, 240))
    # intercept arc + burst
    d.arc((w * 0.42, -h * 0.30, w * 1.05, h * 0.72), 190, 320, fill=(255, 210, 90), width=3)
    bx, by = w * 0.78, h * 0.22
    for (dx, dy, ln) in [(0, -14, 3), (10, -10, 3), (-10, -10, 3), (14, 0, 3), (-14, 0, 3),
                         (10, 10, 3), (-10, 10, 3), (0, 14, 3)]:
        d.line([(bx, by), (bx + dx, by + dy)], fill=(255, 220, 120), width=ln)
    d.ellipse((bx - 5, by - 5, bx + 5, by + 5), fill=(255, 240, 180))
    return img


def art_waltz(size):
    w, h = size
    img = Image.new("RGB", size, (22, 36, 72))
    d = ImageDraw.Draw(img)
    # white house dome silhouette, centred and large
    d.rectangle((w * 0.26, h * 0.46, w * 0.74, h * 0.84), fill=(232, 234, 238))
    d.pieslice((w * 0.38, h * 0.24, w * 0.62, h * 0.52), 180, 360, fill=(232, 234, 238))
    d.rectangle((w * 0.485, h * 0.16, w * 0.515, h * 0.30), fill=(232, 234, 238))
    for i in range(5):
        x0 = w * 0.30 + i * (w * 0.08)
        d.rectangle((x0, h * 0.60, x0 + 8, h * 0.84), fill=(180, 186, 196))
    # podium + microphones
    d.rectangle((w * 0.40, h * 0.84, w * 0.60, h), fill=(12, 18, 34))
    d.line([(w * 0.43, h * 0.84), (w * 0.39, h * 0.64)], fill=(8, 10, 18), width=3)
    d.line([(w * 0.57, h * 0.84), (w * 0.61, h * 0.64)], fill=(8, 10, 18), width=3)
    d.ellipse((w * 0.375 - 5, h * 0.62 - 5, w * 0.375 + 5, h * 0.62 + 5), fill=(8, 10, 18))
    d.ellipse((w * 0.625 - 5, h * 0.62 - 5, w * 0.625 + 5, h * 0.62 + 5), fill=(8, 10, 18))
    return img


# ---------------------------------------------------------------- compose
def main():
    paper = (247, 243, 234)
    ink = (18, 24, 34)
    navy = (14, 26, 43)
    red = (192, 40, 32)
    img = Image.new("RGB", (W, H), paper)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle((0, 0, W, 96), fill=navy)
    d.rectangle((0, 96, W, 100), fill=red)
    draw_center(d, W // 2, 8, "THE WORLD TODAY", font(SERIF_B, 58), (250, 246, 236))
    draw_center(d, W // 2, 70, "SUNDAY 6 DECEMBER 2026  ·  12 STORIES · ONE PAGE",
                font(SANS_B, 19), (200, 190, 170))

    # hero
    hero_src = Image.open(os.path.join(ASSETS,
        "media-generation-fort-hood-dawn-0-97acbd33-0746-4f36-96a1-71d3e7f71c8b.webp")).convert("RGB")
    hw, hh = hero_src.size
    target = (W, 424)
    scale = max(target[0] / hw, target[1] / hh)
    hero = hero_src.resize((int(hw * scale) + 1, int(hh * scale) + 1))
    x0 = (hero.width - W) // 2
    y0 = (hero.height - 424) // 2
    hero = hero.crop((x0, y0, x0 + W, y0 + 424))
    img.paste(hero, (0, 100))
    # bottom gradient overlay for legibility
    overlay = Image.new("L", (W, 424), 0)
    od = ImageDraw.Draw(overlay)
    for y in range(424):
        a = 0 if y < 210 else int((y - 210) / 214 * 205)
        od.line([(0, y), (W, y)], fill=a)
    dark = Image.new("RGB", (W, 424), (8, 10, 16))
    img.paste(Image.composite(dark, hero, overlay), (0, 100))
    d = ImageDraw.Draw(img)
    # kicker tag
    d.rectangle((24, 118, 24 + 246, 150), fill=red)
    d.text((38, 123), "LEAD STORY · U.S.", font=font(SANS_B, 20), fill=(255, 255, 255))
    # hero headline
    d.text((24, 400), "FIRING SQUAD AT FORT HOOD", font=font(SANS_B, 56), fill=(255, 255, 255))
    d.text((24, 462), "Army executes Nidal Hasan, the 2009 Fort Hood killer —",
           font=font(SANS, 22), fill=(238, 234, 226))
    d.text((24, 490), "the first U.S. military execution in 65 years.",
           font=font(SANS, 22), fill=(238, 234, 226))

    # story grid
    stories = [
        ("TUNNEL BLAZE\nKILLS 26",
         "Truck fire in a Fujian tunnel",
         art_tunnel, "CHINA"),
        ("MINE RAID\nKILLS 8",
         "Hostages seized at a gold mine",
         art_mine, "PAKISTAN"),
        ("F-16 DOWN\nOFF HORMUZ",
         "Pilot rescued near the Strait",
         art_f16, "GULF"),
        ("HOUTHIS THREATEN\nRIYADH",
         "Saudi coalition strikes back",
         art_riyadh, "YEMEN"),
        ("600,000 RUSSIANS\nDEAD",
         "UK spy chief's Ukraine toll",
         art_troops, "UKRAINE"),
        ("CHINA TESTS\nSPACE SHIELD",
         "Satellite missile intercept trial",
         art_space, "SPACE"),
    ]
    gx, gy = 9, 532
    pw, ph, gap = 330, 196, 8
    aw, ah = pw, 104
    for i, (head, sub, artfn, tag) in enumerate(stories):
        cx = gx + (i % 3) * (pw + gap)
        cy = gy + (i // 3) * (ph + gap)
        # card
        d.rectangle((cx, cy, cx + pw, cy + ph), fill=(255, 255, 255),
                    outline=(200, 192, 176), width=1)
        art = artfn((aw, ah))
        img.paste(art, (cx, cy))
        # tag chip on art
        d.rectangle((cx + 8, cy + 8, cx + 8 + 92, cy + 30), fill=(14, 26, 43))
        draw_center(d, cx + 54, cy + 10, tag, font(SANS_B, 15), (255, 255, 255))
        # headline (two lines, 29px bold)
        y = cy + ah + 8
        for line in head.split("\n"):
            d.text((cx + 12, y), line, font=font(SANS_B, 29), fill=ink)
            y += 32
        # sub (single 18px line — the card has room for exactly one)
        d.text((cx + 12, cy + ah + 8 + 62), sub, font=font(SANS, 18), fill=(70, 74, 84))

    # ticker
    d.rectangle((0, 936, W, H), fill=navy)
    d.rectangle((0, 936, W, 940), fill=red)
    d.text((24, 950), "ALSO TODAY", font=font(SANS_B, 20), fill=(255, 190, 60))
    tick = ("Trump names Waltz press secretary  ·  "
            "House Democrats take 258 seats — biggest majority since 1992  ·  "
            "Gukesh draws Game 8  ·  Henna joins UNESCO heritage list  ·  "
            "Indonesia unveils $194bn pipeline")
    lines = wrap(d, tick, font(SANS, 18), W - 48)
    y = 976
    for line in lines[:2]:
        d.text((24, y), line, font=font(SANS, 18), fill=(232, 228, 220))
        y += 22

    out = os.path.join(BASE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
