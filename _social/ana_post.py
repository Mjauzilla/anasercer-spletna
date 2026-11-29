"""Ana Šercer Instagram/Facebook post style (light version), measured from her published
carousel "07-spletne-strani" (Nov 2026). Import this for every new post so the grid stays consistent.

Canvas 1080x1350. Fonts: Geist (site font) in /fonts next to this file.
THE CURSOR LINE (wave): identical on every slide, so slides join seamlessly when swiped.
    y = 1164 - 50*sin(2*pi*x/1080), coral, 11 px stroke, antialiased.
    cover (first slide): line fades in from transparent on the left = cursor starts
    some middle slides: small loop above the wave at x~290 (example used slides 2 and 5)
    last slide: line ends with a curl up to a dot at about (910,1150) = cursor stops
"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, math, os

W, H = 1080, 1350
GREEN = (58, 74, 46); CORAL = (232, 93, 63); INK = (46, 42, 36); MUTE = (90, 83, 71)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
def font(w, s, mono=False): return ImageFont.truetype(os.path.join(D, f"geist{'-mono' if mono else ''}-{w}.ttf"), s)
F = {"h1": font(800, 118), "h2": font(800, 92), "h3": font(800, 72), "big": font(800, 260),
     "body": font(400, 38), "pill": font(600, 46), "btn": font(700, 40),
     "mono": font(400, 30, True), "monosm": font(400, 28, True)}

def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    shade = 24 * np.exp(-(((xx - 860) / 260) ** 2 + ((yy - 210) / 190) ** 2))
    shade += 16 * np.exp(-(((xx + 40) / 260) ** 2 + ((yy - 210) / 200) ** 2))
    shade += 8 * np.exp(-(((xx - 540) / 700) ** 2 + ((yy - 150) / 260) ** 2))
    v = np.clip(255 - shade, 0, 255)
    rgb = np.stack([v, v, v - shade * 0.15], -1).astype(np.uint8)
    return Image.fromarray(rgb, "RGB")

def catmull(p, n=10):
    out = []
    p = [p[0]] + p + [p[-1]]
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                     + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(p[-2]); return out

def stamp(d, pts, r, S):
    # smooth round stroke: stamp discs densely along the path
    import math as _m
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(_m.hypot(x1 - x0, y1 - y0) * S / (r / 3)))
        for k in range(n):
            x = (x0 + (x1 - x0) * k / n) * S; y = (y0 + (y1 - y0) * k / n) * S
            d.ellipse([x - r, y - r, x + r, y + r], fill=CORAL + (255,))

def wave_y(x): return 1164 - 50 * math.sin(2 * math.pi * x / 1080)

def cursor(im, kind="plain"):
    """kind: 'start' (cover), 'plain', 'loop', 'end' (last slide)"""
    S = 2; lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sw = 11 * S
    xend = 870 if kind == "end" else W + 10
    pts = [(x * S, wave_y(x) * S) for x in range(-10, xend, 3)]
    if kind == "start":
        for i in range(len(pts) - 1):
            x = pts[i][0] / S
            a = int(255 * min(1, max(0, (x - 0) / 420)) ** 1.3)
            d.line([pts[i], pts[i + 1]], fill=CORAL + (a,), width=sw)
    elif kind != "loop":
        d.line(pts, fill=CORAL + (255,), width=sw, joint="curve")
        for p in (pts[0], pts[-1]): d.ellipse([p[0] - sw / 2, p[1] - sw / 2, p[0] + sw / 2, p[1] + sw / 2], fill=CORAL)
    if kind == "loop":
        # one continuous stroke: wave -> loop (rises right, over the top, down the left, crosses itself)
        # -> dips a little below the wave and blends back into it by x~800. Traced from reference slide 02.
        d.rectangle([0, 0, W * S, H * S], fill=(0, 0, 0, 0))
        d2 = ImageDraw.Draw(lay)
        lay.paste((0, 0, 0, 0), [0, 0, W * S, H * S])
        ctrl = [(x, wave_y(x)) for x in range(-10, 200, 15)] + [(232, 1113),
            (266, 1108), (300, 1102), (338, 1078), (360, 1032), (352, 988), (318, 962), (278, 958),
            (242, 974), (222, 1010), (226, 1052), (248, 1088), (282, 1114), (330, 1131), (390, 1145), (450, 1158)]
        ctrl += [(x, wave_y(x) + 22 * max(0.0, 1 - (x - 450) / 350) ** 2 + (19 if x < 450 else 0))
                 for x in range(500, W + 20, 25)]
        dense = catmull(ctrl, 14)
        stamp(d2, dense, sw / 2, S)
    if kind == "end":
        sx, sy = 870, wave_y(870)
        c = []
        for t in np.linspace(0, 1, 60):  # small S-curl up to the dot
            x = sx + 10 * math.sin(t * math.pi) - 12 * t + 50 * t ** 2
            y = sy - 64 * t + 14 * math.sin(t * math.pi)
            c.append((x * S, y * S))
        d.line([pts[-1]] + c, fill=CORAL + (255,), width=sw, joint="curve")
        ex, ey = c[-1]; r = 12 * S
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=CORAL)
    lay = lay.resize((W, H), Image.LANCZOS)
    im.paste(lay, (0, 0), lay)

def tracked(d, x, y, text, f, fill, track=0.0, anchor="m"):
    ws = [d.textlength(c, font=f) for c in text]
    tot = sum(ws) + track * (len(text) - 1)
    cx = x - tot / 2 if anchor == "m" else x
    for c, w in zip(text, ws):
        d.text((cx, y), c, font=f, fill=fill, anchor="ls"); cx += w + track
    return tot

def frame(i, total, kind=None):
    """Returns (im, draw) with background, brackets, counter, cursor and footer."""
    kind = kind or ("start" if i == 0 else "end" if i == total - 1 else "plain")
    im = background(); cursor(im, kind); d = ImageDraw.Draw(im)
    for x, dx in [(72, 1), (W - 72, -1)]:
        d.line([(x, 72), (x + dx * 48, 72)], fill=CORAL, width=3); d.line([(x, 72), (x, 120)], fill=CORAL, width=3)
    tracked(d, W / 2, 111, f"{i+1:02d} / {total:02d}", F["monosm"], MUTE, 4)
    if i < total - 1:
        tw = tracked(d, 778, 1262, "povlecite", F["mono"], CORAL, 3, anchor="l")
        ax, ay = 778 + tw + 18, 1252
        d.line([(ax, ay), (ax + 16, ay)], fill=CORAL, width=2); d.line([(ax + 10, ay - 5), (ax + 16, ay), (ax + 10, ay + 5)], fill=CORAL, width=2)
    else:
        tracked(d, W / 2, 1258, "ANASERCER.COM", F["mono"], MUTE, 5)
    return im, d

def label(d, y, text):
    """Mono uppercase label with short coral dash under it. y = baseline. Returns next y."""
    tracked(d, W / 2, y, text.upper(), F["mono"], MUTE, 5)
    d.rectangle([W / 2 - 28, y + 30, W / 2 + 28, y + 32], fill=CORAL)
    return y + 32 + 60

def wrap(d, text, f, maxw, track=0):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) + track * len(t) <= maxw: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out

def headline(d, y, text, color, f=None, maxw=900):
    """Heavy tight headline, centred. y = top of first line. Returns y after the block."""
    f = f or F["h1"]; tr = -f.size * 0.05; lh = f.size * 1.0
    for ln in wrap(d, text, f, maxw, tr):
        tracked(d, W / 2, y + f.size * 0.8, ln, f, color, tr); y += lh
    return y

def headline_h(d, text, f=None, maxw=900):
    f = f or F["h1"]; return len(wrap(d, text, f, maxw, -f.size * 0.05)) * f.size * 1.0

def body(d, y, text, f=None, color=INK, maxw=860, mono=False):
    f = f or (F["mono"] if mono else F["body"]); lh = f.size * 1.45
    for ln in wrap(d, text, f, maxw):
        d.text((W / 2, y), ln, font=f, fill=color, anchor="ma"); y += lh
    return y

def body_h(d, text, f=None, maxw=860): f = f or F["body"]; return len(wrap(d, text, f, maxw)) * f.size * 1.45

def pill(d, y, text, w=330, h=96, filled=False):
    x0 = W / 2 - w / 2
    if filled: d.rounded_rectangle([x0, y, x0 + w, y + h], h / 2, fill=CORAL)
    else: d.rounded_rectangle([x0, y, x0 + w, y + h], h / 2, outline=(214, 214, 210), width=3, fill=(255, 255, 255))
    d.text((W / 2, y + h / 2), text, font=F["btn"] if filled else F["pill"], fill=INK if filled else GREEN, anchor="mm")
    return y + h

CONTENT_TOP, CONTENT_BOTTOM = 160, 1060  # keep text above the cursor line
def centre_y(h): return CONTENT_TOP + (CONTENT_BOTTOM - CONTENT_TOP - h) / 2 + 40
