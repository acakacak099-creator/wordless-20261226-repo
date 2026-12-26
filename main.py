#!/usr/bin/env python3
"""Wordless Standoff: robot vacuum vs one stubborn sock. Pure-python PNG."""
import os, zlib, struct, math

W = H = 1024
px = bytearray(W * H * 3)

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def blend(x, y, c, a):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        for k in range(3):
            px[i+k] = int(px[i+k] * (1-a) + c[k] * a)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0,int(y0)), min(H,int(y1))):
        for x in range(max(0,int(x0)), min(W,int(x1))):
            setp(x, y, c)

def ellipse(cx, cy, rx, ry, c, a=1.0):
    for y in range(max(0,int(cy-ry)), min(H,int(cy+ry+1))):
        t = (y-cy)/ry
        if abs(t) > 1: continue
        dx = rx * math.sqrt(1-t*t)
        for x in range(max(0,int(cx-dx)), min(W,int(cx+dx+1))):
            if a >= 1: setp(x, y, c)
            else: blend(x, y, c, a)

def poly(pts, c, a=1.0):
    ys = [p[1] for p in pts]
    for y in range(max(0,int(min(ys))), min(H,int(max(ys)+1))):
        xs = []
        n = len(pts)
        for i in range(n):
            x0,y0 = pts[i]; x1,y1 = pts[(i+1)%n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y-y0)*(x1-x0)/(y1-y0))
        xs.sort()
        for i in range(0, len(xs)-1, 2):
            for x in range(max(0,int(xs[i])), min(W,int(xs[i+1]+1))):
                if a >= 1: setp(x, y, c)
                else: blend(x, y, c, a)

def line(x0, y0, x1, y1, c, w=4, a=1.0):
    steps = int(max(abs(x1-x0), abs(y1-y0))) + 1
    for s in range(steps+1):
        t = s/steps
        ellipse(x0+(x1-x0)*t, y0+(y1-y0)*t, w/2, w/2, c, a)

def arc(cx, cy, rx, ry, a0, a1, c, w=5):
    steps = 90
    prev = None
    for s in range(steps+1):
        t = a0 + (a1-a0)*s/steps
        p = (cx+rx*math.cos(t), cy+ry*math.sin(t))
        if prev: line(prev[0], prev[1], p[0], p[1], c, w)
        prev = p

# ---- room: warm wall, high-noon window ----
for y in range(H):
    t = y/H
    c = (int(246-40*t), int(214-55*t), int(168-60*t)) if y < 640 else (int(150-30*t), int(102-25*t), int(66-18*t))
    rect(0, y, W, y+1, c)
# window with blazing sun center-back
rect(392, 60, 632, 430, (255, 236, 170))
rect(392, 60, 632, 430, (255, 236, 170))
ellipse(512, 215, 95, 95, (255, 205, 70))
ellipse(512, 215, 70, 70, (255, 226, 110))
for ang in range(0, 360, 30):
    r = math.radians(ang)
    line(512+105*math.cos(r), 215+105*math.sin(r), 512+140*math.cos(r), 215+140*math.sin(r), (255,190,60), 8)
rect(504, 60, 520, 430, (120, 80, 50)); rect(392, 237, 632, 253, (120, 80, 50))
rect(380, 48, 644, 62, (110, 72, 44)); rect(380, 428, 644, 444, (110, 72, 44))
rect(380, 48, 394, 444, (110, 72, 44)); rect(630, 48, 644, 444, (110, 72, 44))
# curtains
poly([(380,48),(440,48),(420,444),(380,444)], (176,64,54))
poly([(644,48),(584,48),(604,444),(644,444)], (176,64,54))
# wall clock stuck at high noon + wanted poster (silhouette only, no text)
ellipse(150, 190, 78, 78, (110, 72, 44)); ellipse(150, 190, 66, 66, (250, 244, 228))
line(150, 190, 150, 140, (40, 40, 46), 9); line(150, 190, 150, 156, (40, 40, 46), 13)
ellipse(150, 190, 8, 8, (40, 40, 46))
for ang in range(0, 360, 30):
    r = math.radians(ang)
    ellipse(150+56*math.cos(r), 190+56*math.sin(r), 4, 4, (110, 72, 44))
rect(826, 110, 962, 320, (238, 220, 182)); rect(826, 110, 962, 132, (150, 52, 44))
poly([(880,160),(920,160),(924,240),(952,258),(950,292),(892,292),(876,258)], (66, 132, 196))
poly([(924,240),(952,258),(950,292),(916,292)], (214, 64, 64))
ellipse(894, 118, 7, 7, (90, 60, 40))
# sofa silhouettes sides
rect(0, 430, 210, 660, (96, 110, 130)); rect(0, 390, 230, 470, (110, 124, 144))
rect(814, 430, 1024, 660, (96, 110, 130)); rect(794, 390, 1024, 470, (110, 124, 144))
ellipse(105, 470, 105, 42, (124, 138, 158)); ellipse(919, 470, 105, 42, (124, 138, 158))
# floor boards
for i in range(7):
    y = 660 + i*54
    line(0, y, W, y, (110, 74, 44), 3)
# rug: big oval, western pattern rings
ellipse(512, 820, 470, 190, (150, 52, 44))
ellipse(512, 820, 430, 168, (196, 120, 62))
ellipse(512, 820, 385, 144, (150, 52, 44))
ellipse(512, 820, 335, 120, (232, 196, 140))
for i in range(24):
    r = math.radians(i*15)
    ellipse(512+408*math.cos(r), 820+156*math.sin(r), 13, 8, (240, 220, 170))
# long dramatic shadows toward viewer
poly([(180,800),(420,800),(330,1010),(60,1010)], (90,40,30), 0.35)
poly([(700,800),(830,800),(900,1010),(760,1010)], (90,40,30), 0.35)

# ---- robot vacuum (left), cowboy ----
ellipse(300, 815, 175, 52, (60,30,20), 0.4)          # ground shadow
ellipse(300, 760, 185, 88, (52, 56, 66))             # body base
ellipse(300, 735, 185, 88, (88, 96, 112))            # body top
ellipse(300, 722, 160, 72, (116, 126, 144))
ellipse(300, 712, 118, 50, (140, 150, 168))
ellipse(300, 700, 52, 26, (60, 64, 76))              # lidar turret
ellipse(300, 694, 40, 19, (92, 100, 118))
ellipse(300, 690, 13, 8, (255, 80, 70))              # glowing eye-sensor
# angry eye on front face
ellipse(395, 745, 34, 30, (245, 245, 240))
ellipse(408, 748, 13, 15, (30, 30, 36))
line(362, 712, 428, 730, (30, 30, 36), 13)           # slanted brow
# gritted vent mouth
rect(368, 782, 440, 798, (40, 42, 50))
for i in range(5):
    line(382+i*14, 782, 382+i*14, 798, (170, 178, 192), 4)
# cowboy hat
ellipse(268, 648, 150, 34, (146, 96, 52))
poly([(188,648),(205,585),(330,578),(350,648)], (166, 112, 62))
rect(196, 628, 344, 648, (96, 58, 34))
ellipse(270, 588, 62, 14, (146, 96, 52))
# bristle gunslinger arm hovering at side brush holster
line(452, 760, 520, 800, (88, 96, 112), 26)
for i, dx in enumerate((-16,-6,4,14)):
    line(520, 800, 545+dx, 838+abs(dx), (240, 200, 90), 7)   # bristle fingers
ellipse(520, 798, 22, 18, (70, 76, 90))
# sweat drop + dust puffs at base
poly([(452,690),(466,716),(438,716)], (110, 190, 235))
ellipse(452, 716, 14, 10, (110, 190, 235))
for (x,y,r) in [(130,830,34),(95,812,24),(470,845,28),(505,828,18)]:
    ellipse(x, y, r, r*0.55, (236, 214, 180), 0.75)

# ---- stubborn sock (right), standing its ground ----
ellipse(760, 825, 105, 30, (60,30,20), 0.4)
# leg tube leaning defiantly toward vacuum
poly([(712,470),(800,458),(812,700),(724,712)], (66, 132, 196))
poly([(712,470),(748,466),(756,706),(724,712)], (92, 156, 218))
# cuff stripes
poly([(712,470),(800,458),(803,500),(714,512)], (240, 240, 235))
poly([(714,512),(803,500),(805,532),(716,544)], (214, 64, 64))
poly([(716,544),(805,532),(807,560),(718,572)], (240, 240, 235))
# heel + foot planted
poly([(724,712),(812,700),(880,742),(884,800),(760,812),(716,770)], (66, 132, 196))
poly([(828,724),(880,742),(884,800),(812,806),(806,758)], (214, 64, 64))  # red toe cap
ellipse(742, 756, 30, 36, (50, 108, 170))                        # heel patch
# bandana knot
poly([(706,452),(812,440),(818,478),(710,490)], (214, 64, 64))
poly([(812,448),(862,420),(850,478),(818,478)], (190, 50, 50))
ellipse(814, 460, 15, 13, (160, 40, 40))
# face: narrowed eyes staring left, flat mouth
ellipse(738, 600, 20, 15, (245,245,240)); ellipse(732, 602, 8, 9, (30,30,36))
ellipse(782, 596, 20, 15, (245,245,240)); ellipse(776, 598, 8, 9, (30,30,36))
line(716, 578, 758, 590, (30,30,36), 9)
line(762, 590, 804, 576, (30,30,36), 9)
line(738, 648, 788, 644, (30,30,36), 8)
# arms akimbo (yarn arms)
line(716, 640, 648, 700, (66, 132, 196), 20)
line(648, 700, 700, 742, (66, 132, 196), 20)
ellipse(700, 742, 17, 15, (240, 240, 235))
line(808, 632, 876, 688, (66, 132, 196), 20)
line(876, 688, 824, 736, (66, 132, 196), 20)
ellipse(824, 736, 17, 15, (240, 240, 235))
# sweat + tremble lines
poly([(690,540),(702,562),(678,562)], (110,190,235))
ellipse(690, 562, 12, 9, (110,190,235))
for (x0,y0,x1,y1) in [(672,600,648,600),(676,640,652,648),(852,560,878,552)]:
    line(x0,y0,x1,y1,(90,60,40),6)
# dust puff at toe
ellipse(892, 812, 30, 16, (236,214,180), 0.75)
ellipse(640, 830, 24, 13, (236,214,180), 0.6)

# ---- tumbleweed of lint rolling between them ----
cx, cy = 565, 830
for i in range(16):
    r = math.radians(i*22.5)
    arc(cx, cy, 52, 47, r, r+2.6, (150, 116, 70), 7)
for i in range(10):
    r = math.radians(i*36+12)
    arc(cx, cy, 32, 29, r, r+2.2, (176, 142, 92), 6)
ellipse(cx, cy, 12, 11, (140, 108, 64))
# stare-down spark between eyes
sx, sy = 575, 668
for ang in (0, 90, 180, 270, 45, 135, 225, 315):
    r = math.radians(ang)
    line(sx+10*math.cos(r), sy+10*math.sin(r), sx+34*math.cos(r), sy+34*math.sin(r), (255, 170, 40), 7)
ellipse(sx, sy, 9, 9, (255, 210, 80))
# dotted sight lines
for t in range(6):
    ellipse(445+t*22, 742-t*13, 5, 5, (90, 60, 40), 0.55)
    ellipse(705-t*22, 600+t*11, 5, 5, (90, 60, 40), 0.55)

def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += px[y*W*3:(y+1)*W*3]
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.png")
write_png(out)
os.chmod(out, 0o644)
print("wrote", out, os.path.getsize(out))
