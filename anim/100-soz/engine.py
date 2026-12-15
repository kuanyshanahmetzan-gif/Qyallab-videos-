"""Rendering engine: sprites, camera, counter, subtitles, overlays."""
import math, random, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import qlab
from qlab import Canvas, OUT
import world
from world import WW, WH

import os
VERT = bool(os.environ.get("QL_VERT"))
OW, OH, FPS = (1080, 1920, 30) if VERT else (1920, 1080, 30)
PHONE_DY = -230 if VERT else 0
FB, FX = qlab.FB, qlab.FX

# ------------------------------------------------------------------ characters
RECIPES = {
    "A": dict(),
    "M": dict(scarf=True, dress=(130, 70, 160), ornament=False),
    "G": dict(cap=False, dress=(240, 120, 170), ornament=False, hair=(40, 30, 25), long_hair=True),
    "D": dict(cap=False, shirt=(240, 130, 40), ornament=False, hair=(90, 60, 40)),
    "O": dict(cap=False, hat="skullcap", beard=True, chapan=(40, 120, 70), shirt=(245, 245, 245), ornament=False, hair=(200, 200, 200)),
    "T": dict(cap=False, dress=(60, 140, 110), glasses=True, ornament=False, hair=(50, 35, 30), long_hair=True),
    "P": dict(cap=False, shirt=(40, 90, 160), pants=(40, 60, 110), ornament=False, hair=(30, 25, 20), beard=(60, 45, 35)),
    "X": dict(cap=False, shirt=(80, 170, 90), ornament=False, hair=(30, 25, 20), long_hair=True),
    "B1": dict(cap=False, shirt=(110, 110, 125), ornament=False, hair=(20, 20, 20)),
    "B2": dict(cap=False, shirt=(170, 40, 40), ornament=False, hair=(60, 40, 25)),
    "K1": dict(cap=False, shirt=(230, 80, 120), ornament=False, hair=(40, 30, 20)),
    "K2": dict(cap=False, dress=(250, 200, 60), ornament=False, hair=(70, 45, 30), long_hair=True),
    "K3": dict(cap=False, shirt=(120, 90, 200), ornament=False, hair=(25, 20, 20)),
    "YA": dict(cap=False, shirt=(150, 110, 70), pants=(80, 70, 60), ornament=False, hair=(40, 30, 25)),
    "AF": dict(cap=False, hat="skullcap", beard=(130, 120, 110), chapan=(110, 60, 40), shirt=(240, 240, 240), ornament=False, hair=(90, 80, 70)),
}
SMALL = {"G": 0.66}
_spr = {}


def sprite(role, s, face="cool", arms="down", pose="stand", phone=False, lying=False, tq=0):
    key = (role, round(s, 3), face, arms, pose, phone, lying, tq)
    if key in _spr: return _spr[key]
    s = s * SMALL.get(role, 1.0)
    qlab.SS = 2
    kw = dict(RECIPES[role])
    if lying:
        tmp = Canvas((0, 0, 0, 0), size=(1000, 1000), mode="RGBA")
        tmp.aibek(500, 500 + 430 * s, s, tq * 0.1, face=face, arms=arms, **kw)
        im = tmp.img.rotate(90, resample=Image.BICUBIC).resize((1000, 1000), Image.LANCZOS)
        res = (im, 500, 500)   # anchor = body centre
    else:
        w, h = int(760 * s) + 40, int(1000 * s) + 40
        c = Canvas((0, 0, 0, 0), size=(w, h), mode="RGBA")
        c.aibek(w / 2, h - 20, s, tq * 0.1, face=face, arms=arms, pose=pose, phone=phone, **kw)
        im = c.img.resize((w, h), Image.LANCZOS)
        res = (im, w / 2, h - 20)
    _spr[key] = res
    return res


# ------------------------------------------------------------------ props
def _prop_car():
    qlab.SS = 2
    c = Canvas((0, 0, 0, 0), size=(820, 360), mode="RGBA")
    c.rect(40, 150, 780, 290, (220, 50, 50), 7, r=40)
    c.poly([(190, 150), (270, 50), (560, 50), (660, 150)], (220, 50, 50), 7)
    c.poly([(220, 145), (285, 70), (405, 70), (405, 145)], (170, 220, 245), 5)
    c.poly([(430, 145), (430, 70), (545, 70), (620, 145)], (170, 220, 245), 5)
    c.ell(770, 200, 26, 20, (255, 240, 170), 5)
    for x in (200, 620):
        c.ell(x, 290, 62, 62, (40, 40, 45), 7)
        c.ell(x, 290, 26, 26, (190, 190, 195), 4)
    return c.img.resize((820, 360), Image.LANCZOS)


def _prop_ball():
    qlab.SS = 2
    c = Canvas((0, 0, 0, 0), size=(120, 120), mode="RGBA")
    c.ell(60, 60, 52, 52, (240, 70, 70), 6)
    c.line([(12, 60), (108, 60)], (255, 255, 255), 10)
    c.ell(60, 60, 14, 14, (255, 230, 80))
    return c.img.resize((120, 120), Image.LANCZOS)


def _prop_clock():
    qlab.SS = 2
    c = Canvas((0, 0, 0, 0), size=(200, 220), mode="RGBA")
    for sx in (-1, 1):
        c.ell(100 + sx * 55, 45, 30, 24, (230, 60, 60), 5)
    c.ell(100, 120, 78, 78, (230, 60, 60), 6)
    c.ell(100, 120, 60, 60, (255, 255, 255), 4)
    c.line([(100, 120), (100, 78)], OUT, 6); c.line([(100, 120), (130, 130)], OUT, 6)
    c.line([(50, 190), (70, 170)], OUT, 6); c.line([(150, 190), (130, 170)], OUT, 6)
    return c.img.resize((200, 220), Image.LANCZOS)


def _prop_bird():
    qlab.SS = 2
    c = Canvas((0, 0, 0, 0), size=(220, 160), mode="RGBA")
    c.ell(110, 95, 70, 42, (200, 150, 90), 6)
    c.ell(165, 62, 32, 30, (200, 150, 90), 6)
    c.poly([(192, 60), (218, 68), (192, 74)], (230, 170, 60), 4)
    c.ell(170, 56, 5, 5, OUT)
    c.poly([(45, 90), (5, 60), (20, 110)], (180, 130, 75), 5)
    c.d.arc([80 * 2, 70 * 2, 140 * 2, 120 * 2], 200, 340, fill=OUT, width=8)
    return c.img.resize((220, 160), Image.LANCZOS)


def _prop_blanket():
    qlab.SS = 2
    c = Canvas((0, 0, 0, 0), size=(520, 200), mode="RGBA")
    c.rect(10, 20, 510, 190, (9, 142, 149), 7, r=40)
    for k in range(4):
        c.line([(60 + k * 110, 40), (60 + k * 110, 170)], (20, 120, 128), 6)
    return c.img.resize((520, 200), Image.LANCZOS)


PROPS = {"car": _prop_car, "ball": _prop_ball, "clock": _prop_clock, "bird": _prop_bird, "blanket": _prop_blanket}
_props = {}


def prop(name, scale=1.0):
    k = (name, round(scale, 2))
    if k not in _props:
        if name not in _props:
            _props[name] = PROPS[name]()
        im = _props[name]
        _props[k] = im if scale == 1.0 else im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    return _props[k]


# ------------------------------------------------------------------ fonts/text
_fonts = {}


def F(size, path=FX):
    k = (int(size), path)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(path, int(size))
    return _fonts[k]


def text(d, x, y, s, size, fill=(255, 255, 255), stroke=0, sfill=(20, 20, 20), path=FX, anchor="mm"):
    d.text((x, y), s, font=F(size, path), fill=fill, anchor=anchor, stroke_width=int(stroke), stroke_fill=sfill)


def tw(s, size, path=FX):
    return F(size, path).getlength(s)


# ------------------------------------------------------------------ counter
_glow = {}


def counter_col(v):
    if v >= 50: return (110, 220, 255)
    if v >= 10: return (255, 200, 70)
    return (255, 80, 80)


def draw_counter(img, x, y, v, size, tl, alpha=1.0):
    if alpha <= 0.02: return
    col = counter_col(v)
    if v < 10:
        size *= 1 + 0.07 * math.sin(tl * 7)
    size = max(20, int(size / 4) * 4)
    s = str(v)
    k = (s, col, size)
    if k not in _glow:
        w, h = int(tw(s, size, FB) + size * 1.4), int(size * 2.0)
        g = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dg = ImageDraw.Draw(g)
        dg.text((w / 2, h / 2), s, font=F(size, FB), fill=col + (255,), anchor="mm", stroke_width=int(size * 0.14), stroke_fill=col + (255,))
        g = g.filter(ImageFilter.GaussianBlur(size * 0.22))
        dg = ImageDraw.Draw(g)
        dg.text((w / 2, h / 2), s, font=F(size, FB), fill=(255, 255, 255, 255), anchor="mm",
                stroke_width=max(2, int(size * 0.07)), stroke_fill=col + (255,))
        _glow[k] = g
    g = _glow[k]
    if alpha < 0.99:
        a = np.asarray(g).copy(); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8)
        g = Image.fromarray(a, "RGBA")
    img.paste(g, (int(x - g.width / 2), int(y - g.height / 2)), g)


# ------------------------------------------------------------------ overlays
def pill(d, x, y, s, size, bg, fg=(255, 255, 255), path=FB, anchor_left=True, pad=22):
    w = tw(s, size, path) + pad * 2
    h = size * 1.55
    x0 = x if anchor_left else x - w / 2
    d.rounded_rectangle([x0, y - h / 2, x0 + w, y + h / 2], radius=h / 2.6, fill=bg)
    text(d, x0 + w / 2, y + 1, s, size, fill=fg, path=path)
    return w


def logo(d):
    pill(d, 40, 52, "ҚиялLab", 26, (225, 70, 70))


def vignette_mask(strength=0.6, col=(0, 0, 0)):
    yy, xx = np.mgrid[0:OH, 0:OW]
    r = np.sqrt(((xx - OW / 2) / (OW / 2)) ** 2 + ((yy - OH / 2) / (OH / 2)) ** 2)
    return np.clip((r - 0.55) / 0.75, 0, 1) ** 1.6 * strength


_VIG = None


def vignette(img, strength, col=(0, 0, 0)):
    global _VIG
    if _VIG is None: _VIG = vignette_mask(1.0)
    a = np.asarray(img).astype(np.float32)
    m = (_VIG * strength)[..., None]
    a = a * (1 - m) + np.array(col, np.float32) * m
    return Image.fromarray(a.astype(np.uint8))


def blend(img, col, k):
    if k <= 0: return img
    a = np.asarray(img).astype(np.float32)
    a = a * (1 - k) + np.array(col, np.float32) * k
    return Image.fromarray(a.astype(np.uint8))


def sepia(img, k=1.0):
    a = np.asarray(img).astype(np.float32)
    g = a @ np.array([0.299, 0.587, 0.114], np.float32)
    sep = np.stack([g * 1.07 + 20, g * 0.9 + 8, g * 0.7], -1)
    a = a * (1 - k) + sep * k
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def desat(img, k):
    a = np.asarray(img).astype(np.float32)
    g = (a @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    a = a * (1 - k) + g * k
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ phone screen
def phone(img, tl, title, msgs, typing=None, scale=1.0, alpha=1.0, header=(40, 120, 200)):
    """msgs: list of (side 'l'/'r', text). typing: (text_so_far) shown in input box."""
    base = img.filter(ImageFilter.GaussianBlur(10))
    base = blend(base, (10, 15, 30), 0.45)
    img = Image.blend(img, base, alpha) if alpha < 1 else base
    d = ImageDraw.Draw(img)
    pw, ph = 560 * scale, 980 * scale
    x0, y0 = OW / 2 - pw / 2, OH / 2 - ph / 2 + PHONE_DY + (1 - alpha) * 200
    d.rounded_rectangle([x0 - 16, y0 - 16, x0 + pw + 16, y0 + ph + 16], radius=60, fill=(25, 25, 30))
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=46, fill=(236, 240, 246))
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + 120], radius=46, fill=header)
    d.rectangle([x0, y0 + 70, x0 + pw, y0 + 120], fill=header)
    text(d, x0 + pw / 2, y0 + 75, title, 34, path=FB)
    y = y0 + 160
    for side, s in msgs:
        lines, cur = [], ""
        for w_ in s.split():
            t_ = (cur + " " + w_).strip()
            if tw(t_, 28) > pw * 0.62 and cur:
                lines.append(cur); cur = w_
            else:
                cur = t_
        lines.append(cur)
        bw = max(tw(l, 28) for l in lines) + 40
        bh = len(lines) * 36 + 26
        bx = x0 + 24 if side == "l" else x0 + pw - 24 - bw
        d.rounded_rectangle([bx, y, bx + bw, y + bh], radius=22, fill=(255, 255, 255) if side == "l" else (190, 235, 170))
        for i, l in enumerate(lines):
            text(d, bx + 20, y + 30 + i * 36, l, 28, fill=(30, 30, 30), anchor="lm")
        y += bh + 18
    # input box
    iy = y0 + ph - 100
    d.rounded_rectangle([x0 + 20, iy, x0 + pw - 20, iy + 70], radius=35, fill=(255, 255, 255))
    if typing is not None:
        lines, cur = [], ""
        s = typing + ("|" if int(tl * 3) % 2 == 0 else "")
        words = s.split()
        show = s
        while tw(show, 26) > pw - 90 and " " in show:
            show = "…" + show[show.index(" ", 2):]
        text(d, x0 + 44, iy + 35, show, 26, fill=(30, 30, 30), anchor="lm")
    else:
        text(d, x0 + 44, iy + 35, "Хабарлама…", 26, fill=(160, 160, 170), anchor="lm")
    return img


def call_screen(img, tl, name, sub, col=(30, 160, 90)):
    base = img.filter(ImageFilter.GaussianBlur(12))
    base = blend(base, (10, 15, 30), 0.5)
    d = ImageDraw.Draw(base)
    pw, ph = 560, 980
    x0, y0 = OW / 2 - pw / 2, OH / 2 - ph / 2 + PHONE_DY
    d.rounded_rectangle([x0 - 16, y0 - 16, x0 + pw + 16, y0 + ph + 16], radius=60, fill=(25, 25, 30))
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=46, fill=(40, 50, 70))
    r = 90 + 8 * math.sin(tl * 6)
    d.ellipse([OW / 2 - r, y0 + 300 - r, OW / 2 + r, y0 + 300 + r], fill=(90, 110, 150))
    text(d, OW / 2, y0 + 300, name[:1], 90, path=FB)
    text(d, OW / 2, y0 + 470, name, 44, path=FB)
    text(d, OW / 2, y0 + 530, sub, 28, fill=(200, 210, 225))
    for k, c in ((-1, (220, 60, 60)), (1, col)):
        d.ellipse([OW / 2 + k * 140 - 52, y0 + 820 - 52, OW / 2 + k * 140 + 52, y0 + 820 + 52], fill=c)
    return base


# ------------------------------------------------------------------ particles
def particles(d, kind, tl, x0, y0, sc, seed=1, n=40, area=(0, 0, WW, WH)):
    rnd = random.Random(seed)
    for i in range(n):
        px = rnd.uniform(area[0], area[2]); py0 = rnd.uniform(area[1], area[3])
        sp = rnd.uniform(0.6, 1.4)
        if kind == "leaves":
            y = area[1] + ((py0 - area[1] + tl * 120 * sp) % (area[3] - area[1]))
            x = px + math.sin(tl * 1.5 * sp + i) * 60
            col = [(230, 150, 50), (210, 110, 40), (240, 190, 70)][i % 3]
            r = 14 * sp
            X, Y = (x - x0) * sc, (y - y0) * sc
            d.ellipse([X - r * sc, Y - r * 0.6 * sc, X + r * sc, Y + r * 0.6 * sc], fill=col, outline=(60, 40, 20), width=2)
        elif kind == "snow":
            y = area[1] + ((py0 - area[1] + tl * 90 * sp) % (area[3] - area[1]))
            x = px + math.sin(tl * sp + i) * 40
            r = 7 * sp
            X, Y = (x - x0) * sc, (y - y0) * sc
            d.ellipse([X - r * sc, Y - r * sc, X + r * sc, Y + r * sc], fill=(255, 255, 255))
        elif kind == "notes":
            ph = (tl * 0.5 * sp + i / n) % 1.0
            x = px; y = area[3] - ph * (area[3] - area[1])
            X, Y = (x - x0) * sc, (y - y0) * sc
            a = int(255 * math.sin(ph * math.pi))
            text(d, X, Y, "♪" if i % 2 else "♫", 70 * sc, fill=(60, 60, 160, a), path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
        elif kind == "stars":
            X, Y = (px - x0) * sc, (py0 - y0) * sc
            a = 0.5 + 0.5 * math.sin(tl * 3 + i)
            r = (4 + 6 * a) * sc
            d.ellipse([X - r, Y - r, X + r, Y + r], fill=(255, 240, 180))


def sparkle_burst(d, cx, cy, u, sc=1.0, n=26, col=(255, 230, 120)):
    if u < 0 or u > 1.6: return
    rnd = random.Random(5)
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(200, 520)
        r = sp * (1 - math.exp(-u * 3)) * sc
        x, y = cx + math.cos(a) * r, cy + math.sin(a) * r + 60 * u * u
        s = max(0, (1.6 - u) / 1.6) * 12 * sc
        d.ellipse([x - s, y - s, x + s, y + s], fill=col)
