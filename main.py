"""Code-drawn scene: a penguin on the night shift at a tiny lighthouse.

The penguin, in a red scarf and nightcap, polishes the lamp with one
flipper and holds a mug with the other, keeping the beam lit for two
sleepy boats with drooping sails. Drawn at 2x with Pillow primitives,
downscaled to 1024x1024. No text or captions anywhere.
Writes entry.png to $MAKEFUN_OUTPUT_DIR (/output).
"""
import math
import os
from PIL import Image, ImageDraw

S = 2
W = H = 1024 * S
img = Image.new("RGB", (W, H), (18, 30, 66))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def ellipse(box, **kw):
    d.ellipse([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], **kw)


def rect(box, **kw):
    d.rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], **kw)


def rrect(box, r, **kw):
    d.rounded_rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
                        radius=sc(r), **kw)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=int(round(sc(width))), joint="curve")
    for x, y in pts:
        ellipse([x - width / 2, y - width / 2, x + width / 2, y + width / 2],
                fill=fill)


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


# --- night sky gradient, deterministic stars, sleepy moon -------------------
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)],
           fill=(int(14 + 26 * t), int(24 + 34 * t), int(62 + 40 * t)))
for i in range(150):
    x = (i * 389 + (i * i) * 37 + 41) % 1024
    y = (i * 151 + (i * i) * 23 + 23) % 560
    r = 2 + (i % 3)
    ellipse([x - r, y - r, x + r, y + r],
            fill=(255, 246, 214, 120 + (i % 4) * 34))
    if i % 17 == 0:                                      # sparkle crosses
        line([(x - 11, y), (x + 11, y)], (255, 246, 214, 170), 3)
        line([(x, y - 11), (x, y + 11)], (255, 246, 214, 170), 3)
ellipse([806, 66, 936, 196], fill=(252, 236, 186))       # moon
ellipse([768, 48, 892, 180], fill=(22, 34, 76))         # crescent bite
d.arc([sc(852), sc(104), sc(888), sc(140)], 20, 160,
      fill=(190, 168, 120), width=sc(6))                 # closed moon eye

# --- sea with moonlight and lamp-light sparkle ------------------------------
rect([0, 700, 1024, 1024], fill=(16, 62, 96))
for y in range(700, 1024, 6):
    t = (y - 700) / 324
    d.line([(0, sc(y)), (W, sc(y))],
           fill=(int(16 + 10 * t), int(62 + 26 * t), int(96 + 34 * t)))
for i in range(46):                                      # wave dashes
    x = (i * 211 + 60) % 980
    y = 724 + (i * 53) % 272
    w = 34 + (i % 4) * 14
    d.arc([sc(x), sc(y), sc(x + w), sc(y + 18)], 180, 360,
          fill=(120, 190, 220, 150), width=sc(4))

# --- lamp beams sweeping to the boats (under everything solid) --------------
poly([(512, 262), (30, 690), (210, 760)], fill=(255, 214, 120, 84))
poly([(512, 262), (820, 660), (1000, 740)], fill=(255, 214, 120, 70))
poly([(512, 262), (90, 700), (190, 748)], fill=(255, 236, 170, 76))

# --- sleepy boats: drooping sails, closed-eye hulls, tiny lanterns ----------
def boat(cx, cy, scale, hull, sail):
    # hull
    poly([(cx - 92 * scale, cy), (cx + 92 * scale, cy),
          (cx + 62 * scale, cy + 46 * scale),
          (cx - 62 * scale, cy + 46 * scale)], fill=hull)
    rect([cx - 92 * scale, cy - 10 * scale, cx + 92 * scale, cy + 2 * scale],
         fill=(120, 78, 48))
    # mast leaning with tiredness
    line([(cx, cy - 6 * scale), (cx + 16 * scale, cy - 150 * scale)],
         (96, 62, 38), 8 * scale)
    # drooping sail: a sagging curve, half asleep
    pts = [(cx + 14 * scale, cy - 146 * scale)]
    for i in range(1, 13):
        t = i / 12
        pts.append((cx + (14 + 66 * math.sin(t * math.pi * 0.72)) * scale,
                    cy - (146 - 128 * t) * scale))
    pts.append((cx + 10 * scale, cy - 14 * scale))
    poly(pts, fill=sail)
    # small jib on the other side, also drooping
    pts = [(cx + 12 * scale, cy - 140 * scale)]
    for i in range(1, 11):
        t = i / 10
        pts.append((cx + (12 - 52 * math.sin(t * math.pi * 0.7)) * scale,
                    cy - (140 - 118 * t) * scale))
    pts.append((cx + 8 * scale, cy - 16 * scale))
    poly(pts, fill=tuple(min(255, c + 18) for c in sail))
    # closed eye on the hull: this boat is dreaming
    d.arc([sc(cx - 34 * scale), sc(cy + 8 * scale),
           sc(cx + 6 * scale), sc(cy + 34 * scale)], 20, 160,
          fill=(255, 240, 214), width=int(sc(5 * scale)))
    # stern lantern, warm dot
    ellipse([cx - 88 * scale, cy - 44 * scale,
             cx - 62 * scale, cy - 16 * scale], fill=(255, 206, 110))
    line([(cx - 75 * scale, cy - 44 * scale),
          (cx - 75 * scale, cy - 58 * scale)], (96, 62, 38), 4 * scale)
    # gentle wake
    for k in range(3):
        d.arc([sc(cx - 80 * scale + k * 16), sc(cy + 48 * scale + k * 12),
               sc(cx + 80 * scale - k * 16), sc(cy + 78 * scale + k * 12)],
              15, 165, fill=(150, 205, 230, 140), width=sc(4))


boat(168, 792, 1.0, (150, 74, 58), (246, 236, 216))
boat(862, 828, 0.82, (58, 102, 140), (238, 228, 206))

# --- rocky island -------------------------------------------------------------
poly([(300, 1024), (340, 820), (420, 760), (620, 760), (700, 840),
      (740, 1024)], fill=(74, 80, 102))
poly([(340, 820), (420, 760), (520, 760), (470, 880), (380, 940)],
     fill=(92, 98, 122))
poly([(620, 760), (700, 840), (740, 1024), (610, 1024), (580, 860)],
     fill=(62, 68, 90))
ellipse([330, 742, 710, 806], fill=(104, 112, 136))      # island top
for cx, cy in [(392, 856), (640, 900), (452, 958), (596, 822)]:
    ellipse([cx - 34, cy - 14, cx + 34, cy + 14], fill=(88, 94, 116))
for cx in (352, 688):                                    # foam at the shore
    d.arc([sc(cx - 90), sc(936), sc(cx + 90), sc(1004)], 180, 360,
          fill=(190, 226, 244, 190), width=sc(7))

# --- tiny lighthouse: red and white bands, gallery, glowing lamp ------------
# tapered tower built from stacked bands
bands = [(246, 228, 206), (206, 64, 58), (246, 228, 206), (206, 64, 58),
         (246, 228, 206)]
top_y, bot_y = 330, 772
for i, color in enumerate(bands):
    y0 = top_y + i * (bot_y - top_y) / 5
    y1 = top_y + (i + 1) * (bot_y - top_y) / 5
    half0 = 62 + 34 * (y0 - top_y) / (bot_y - top_y)
    half1 = 62 + 34 * (y1 - top_y) / (bot_y - top_y)
    poly([(512 - half0, y0), (512 + half0, y0),
          (512 + half1, y1), (512 - half1, y1)], fill=color)
poly([(450, 330), (574, 330), (608, 772), (416, 772)],
     outline=(70, 52, 60))
# little round windows, one lit by the keeper's kettle steam
for cy, lit in [(470, False), (580, True)]:
    ellipse([488, cy - 24, 536, cy + 24],
            fill=(255, 214, 130) if lit else (44, 64, 96))
    ellipse([488, cy - 24, 536, cy + 24], outline=(70, 52, 60), width=sc(5))
    line([(512, cy - 24), (512, cy + 24)], (70, 52, 60), 4)
# arched door at the base, warm light in the crack
rrect([472, 656, 552, 772], 34, fill=(96, 58, 40))
rrect([472, 656, 552, 772], 34, outline=(64, 38, 26), width=sc(5))
line([(512, 664), (512, 770)], (255, 214, 130), 5)
ellipse([530, 714, 544, 728], fill=(232, 188, 92))
# gallery deck and railing
rect([428, 306, 596, 332], fill=(52, 58, 84))
for x in range(440, 592, 24):
    line([(x, 306), (x, 272)], (52, 58, 84), 5)
line([(432, 272), (592, 272)], (52, 58, 84), 6)
# lamp room: glass, glowing lamp, red cap
rect([456, 196, 568, 308], fill=(255, 226, 150))
rect([456, 196, 568, 308], outline=(52, 58, 84), width=sc(7))
for x in (484, 512, 540):
    line([(x, 196), (x, 308)], (52, 58, 84), 6)
ellipse([482, 216, 542, 290], fill=(255, 248, 206))      # the lamp itself
ellipse([496, 230, 528, 276], fill=(255, 214, 110))
poly([(440, 198), (512, 128), (584, 198)], fill=(206, 64, 58))   # cap
ellipse([498, 112, 526, 140], fill=(206, 64, 58))        # finial ball
# halo of light around the lamp
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([sc(404), sc(144), sc(620), sc(360)], fill=(255, 214, 120, 34))
gd.ellipse([sc(440), sc(180), sc(584), sc(324)], fill=(255, 232, 170, 40))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

# --- the penguin keeper, standing on the gallery, nearly lamp-sized ---------
# (drawn after the glow so he stays crisp; he is the hero of the shift)
INK = (34, 38, 56)
BELLY = (252, 250, 244)
ORANGE = (244, 146, 52)
# feet planted on the gallery deck
ellipse([560, 296, 606, 316], fill=ORANGE)
ellipse([612, 296, 658, 316], fill=ORANGE)
# body: round, upright, diligent
ellipse([548, 128, 676, 308], fill=INK)
ellipse([548, 128, 676, 308], outline=(18, 20, 34), width=sc(5))
ellipse([574, 176, 650, 300], fill=BELLY)
# left flipper raised, polishing the lamp glass with a cloth
pts = [(566, 196), (528, 222), (508, 252)]
line(pts, INK, 30)
ellipse([486, 238, 532, 282], fill=(150, 205, 230))      # polishing cloth
ellipse([486, 238, 532, 282], outline=(110, 168, 200), width=sc(4))
# right flipper holding a steaming mug against the cold
pts = [(660, 202), (694, 232), (692, 262)]
line(pts, INK, 28)
rrect([668, 248, 714, 292], 8, fill=(206, 64, 58))       # mug
d.arc([sc(706), sc(256), sc(734), sc(286)], 270, 90,
      fill=(206, 64, 58), width=sc(7))
for dx in (682, 698):                                    # steam curls
    pts = [(dx + 6 * math.sin(i / 3.0), 244 - i * 4) for i in range(9)]
    line(pts, (255, 246, 232, 200), 5)
# face: wide awake, proud, slightly cross-eyed from lamp-watching
ellipse([578, 140, 646, 206], fill=BELLY)
for cx in (596, 628):
    ellipse([cx - 13, 152, cx + 13, 182], fill=(255, 255, 255))
    ellipse([cx - 6, 160, cx + 6, 178], fill=(24, 26, 38))
    ellipse([cx - 4, 158, cx + 2, 166], fill=(255, 255, 255))
poly([(600, 182), (624, 182), (612, 198)], fill=ORANGE)  # beak
ellipse([566, 184, 592, 202], fill=(248, 170, 150, 160))  # cheeks
ellipse([632, 184, 658, 202], fill=(248, 170, 150, 160))
# red scarf, tail streaming in the sea wind
rrect([566, 202, 658, 230], 13, fill=(206, 64, 58))
pts = [(648, 222), (694, 238), (730, 228), (758, 246)]
line(pts, (206, 64, 58), 22)
for x, y in [(694, 238), (730, 228)]:                    # scarf stripes
    line([(x - 4, y - 11), (x + 4, y + 11)], (246, 228, 206), 7)
for k in range(4):                                       # fringe
    line([(758, 246), (776, 234 + k * 9)], (206, 64, 58), 5)
# nightcap with a pompom, because it is still technically bedtime
poly([(566, 146), (612, 84), (664, 132), (640, 152), (584, 158)],
     fill=(70, 110, 180))
rrect([560, 138, 664, 162], 11, fill=(246, 228, 206))
ellipse([600, 66, 632, 98], fill=(246, 228, 206))        # pompom
# revised: a tiny star pinned to the nightcap, keeper-of-the-light badge
for a in range(5):
    ang = -math.pi / 2 + a * 2 * math.pi / 5
    line([(612, 122), (612 + 13 * math.cos(ang), 122 + 13 * math.sin(ang))],
         (255, 214, 110), 5)

# spare lantern and a tiny stool on the island: the rest of the shift kit
ellipse([352, 712, 392, 758], fill=(255, 206, 110))
rrect([348, 704, 396, 764], 8, outline=(52, 58, 84), width=sc(6))
line([(372, 704), (372, 684)], (52, 58, 84), 5)
ellipse([624, 724, 700, 746], fill=(150, 102, 62))       # stool seat
line([(640, 742), (634, 782)], (110, 72, 42), 9)
line([(684, 742), (690, 782)], (110, 72, 42), 9)

img = img.resize((1024, 1024), Image.LANCZOS)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.png")
img.save(out_path, "PNG", optimize=True)
check = Image.open(out_path)
print(f"{check.size[0]}x{check.size[1]} {os.path.getsize(out_path)} bytes -> {out_path}")
assert check.size == (1024, 1024) and os.path.getsize(out_path) <= 1048576
