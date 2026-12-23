#!/usr/bin/env python3
"""Build a 16:9 slide: the term 'artificial intelligence' long before genAI."""
from PIL import Image, ImageDraw, ImageFont

W, H = 3840, 2160                 # 4K, 16:9
BG = (255, 255, 255)
INK = (17, 17, 19)
DIM = (82, 80, 78)
ACCENT = (140, 100, 24)

F = "/System/Library/Fonts/Supplemental/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

f_title = font("Georgia Bold.ttf", 128)
f_sub   = font("Georgia Italic.ttf", 66)
f_cap   = font("Georgia Bold.ttf", 58)
f_meta  = font("Georgia.ttf", 44)
f_foot  = font("Georgia Italic.ttf", 34)

canvas = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(canvas)

MX = 200

# ---- headline -------------------------------------------------------------
d.text((MX, 118), "The term is seventy years old.", font=f_title, fill=INK)
d.text((MX, 282), "For most of that time it meant something else.",
       font=f_sub, fill=ACCENT)
d.line([(MX, 418), (W - MX, 418)], fill=(185, 183, 180), width=3)

# ---- geometry -------------------------------------------------------------
PANEL_TOP = 505
PANEL_H   = 1130
CAP_Y     = PANEL_TOP + PANEL_H + 62     # 1697
FOOT_RULE = 2010                          # well below the 3-line captions
GAP  = 170
COL_W = (W - 2 * MX - GAP) // 2

def place(path, box_x, box_w, top, max_h, crop=None):
    im = Image.open(path).convert("RGB")
    if crop:                              # (l, t, r, b) as fractions
        l, t, r, b = crop
        im = im.crop((int(l * im.width), int(t * im.height),
                      int(r * im.width), int(b * im.height)))
    scale = min(box_w / im.width, max_h / im.height)
    w, h = int(im.width * scale), int(im.height * scale)
    im = im.resize((w, h), Image.LANCZOS)
    x = box_x + (box_w - w) // 2
    d.rectangle([x - 4, top - 4, x + w + 3, top + h + 3],
                outline=(168, 165, 160), width=4)
    canvas.paste(im, (x, top))
    return x, w

# left: 1955 typescript, cropped to the typed block so it reads from the back row
lx, lw = place("chm_dart-01.png", MX, COL_W, PANEL_TOP, PANEL_H,
               crop=(0.14, 0.16, 0.90, 0.68))
# right: BYTE September 1981, full cover
rx, rw = place("byte_cover-001.png", MX + COL_W + GAP, COL_W,
               PANEL_TOP, PANEL_H)

# ---- captions -------------------------------------------------------------
def caption(cx, y, big, lines):
    d.text((cx, y), big, font=f_cap, fill=INK)
    yy = y + 80
    for ln in lines:
        d.text((cx, yy), ln, font=f_meta, fill=DIM)
        yy += 58

caption(lx, CAP_Y, "August 31, 1955",
        ["McCarthy, Minsky, Rochester and Shannon propose a",
         "summer workshop — the typescript that coined the phrase"])
caption(rx, CAP_Y, "September 1981",
        ["BYTE gives artificial intelligence a whole issue. The",
         "machine on the cover is translating Tolstoy."])

# ---- footer ---------------------------------------------------------------
d.line([(MX, FOOT_RULE), (W - MX, FOOT_RULE)], fill=(185, 183, 180), width=2)
d.text((MX, FOOT_RULE + 42),
       "Computer History Museum 102720392  ·  BYTE vol. 6 no. 9 (McGraw-Hill)  "
       "·  scans: archive.computerhistory.org, vintageapple.org",
       font=f_foot, fill=(118, 116, 112))

canvas.save("ai_term_history_slide_light.png", "PNG", optimize=True)
print("wrote ai_term_history_slide_light.png", canvas.size)
