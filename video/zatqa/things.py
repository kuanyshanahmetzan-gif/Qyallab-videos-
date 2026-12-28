"""Aibek as a thing: every thing he turns into wears his small yellow cap and has his face. Plus the toys, the blue umbrella and new people."""
from cast import *   # noqa
from cast import _breath, _g, _say
import world

# ================================================================ sprites
def sprite(w, h, ox, oy, fn):
    q = Canvas((0, 0, 0, 0), size=(w, h), mode='RGBA'); q.amb = None; q.ox, q.oy = ox, oy; fn(q, ox, oy); return q.img
def put(c, key, w, h, ox, oy, fn, x, y, s=1.0, rot=0, flip=False, a=1.0):
    """cached drawing: fn(canvas, ox, oy) at size 1; (x, y) = its origin on the frame"""
    k = ('put', key)
    if k not in _pt:
        if len(_pt) > 400: _pt.clear()
        _pt[k] = sprite(w, h, ox, oy, fn)
    im = tinted(k, _pt[k], c.amb) if c.amb else _pt[k]
    z = max(.02, s); im = im.resize((max(2, int(im.width * z)), max(2, int(im.height * z))), Image.LANCZOS if z < 1 else Image.BICUBIC); dx, dy = ox * z, oy * z
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT); dx = w * z - dx
    if rot:
        W0, H0 = im.width / SS, im.height / SS; im = im.rotate(rot, resample=Image.BICUBIC, expand=True); r = math.radians(rot); vx, vy = dx - W0 / 2, dy - H0 / 2; dx, dy = im.width / SS / 2 + vx * math.cos(r) + vy * math.sin(r), im.height / SS / 2 - vx * math.sin(r) + vy * math.cos(r)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    paste(c, im, x - dx, y - dy)
_pt = {}

def cap0(c, x, y, s=1.0):
    """Aibek's cap; (x, y) = middle of its lower edge"""
    P = lambda a, b: (x + a * s, y + b * s); ow = 7 * s; c.d.chord([v * SS for v in (*P(-114, -110), *P(114, 110))], 180, 360, fill=YEL, outline=OUT, width=int(ow * SS)); c.line([P(0, -107), P(0, -3)], YEL_D, 4 * s)
    c.poly([P(40, -17), P(120, -25), P(178, -13), P(186, 1), P(120, 5), P(50, 15)], YEL_D, ow); c.poly([P(40, -17), P(120, -25), P(178, -13), P(160, -7), P(110, -11), P(50, -1)], YEL); c.ell(*P(0, -111), 9 * s, 9 * s, YEL, ow)
def cap(c, x, y, s=1.0, rot=0): pass      # the owner's rule: no cap on the things Aibek turns into, his eyes and mouth are enough
IR = (112, 70, 40)
def mug(c, x, y, s, face='smile', talk=0.0, look=(0, 0), blink=True):
    """Aibek's face on a thing"""
    T = Q.STATE.get('T', 0); ow = 5 * s; shut = blink and (T % 3.1) < .12 and face not in ('scared', 'pain'); ey = y - 14 * s
    if face in ('sleep', 'laugh', 'pain') or shut:
        for d in (-1, 1):
            X = x + d * 40 * s
            if face == 'pain': c.line([(X - d * 22 * s, ey - 12 * s), (X + d * -2 * s + d * 16 * s, ey), (X - d * 22 * s, ey + 12 * s)], OUT, 8 * s)
            else: a, b = (200, 340) if face == 'laugh' else (20, 160); c.d.arc([v * SS for v in (X - 20 * s, ey - 14 * s, X + 20 * s, ey + 14 * s)], a, b, fill=OUT, width=int(8 * s * SS))
    else:
        r = 25 if face in ('scared', 'wow') else 20
        for d in (-1, 1):
            X = x + d * 40 * s; c.ell(X, ey, r * s, (r + 3) * s, WHITE, ow); q = 9 if face == 'scared' else 12; lx, ly = X + look[0] * 8 * s, ey + look[1] * 8 * s; c.ell(lx, ly, q * s, q * s, IR); c.ell(lx, ly, q * .55 * s, q * .55 * s, (20, 16, 16)); c.ell(lx - 4 * s, ly - 5 * s, 4 * s, 4 * s, WHITE)
            if face == 'cool': c.d.chord([v * SS for v in (X - (r + 3) * s, ey - (r + 6) * s, X + (r + 3) * s, ey + (r + 2) * s)], 190, 350, fill=OUT)
    if face not in ('laugh', 'sleep'):      # brows
        for d in (-1, 1):
            X = x + d * 42 * s; a, b = {'angry': (14, -8), 'sad': (-10, 8), 'scared': (-14, 4), 'pain': (12, -4), 'cool': (0, 0)}.get(face, (0, 0)); c.line([(X - d * 22 * s, ey - 42 * s + a * s), (X + d * 20 * s, ey - 42 * s + b * s)], OUT, 9 * s)
    my = y + 38 * s
    if talk > .1: c.ell(x, my, (17 + 7 * talk) * s, (7 + 19 * talk) * s, (150, 40, 50), ow); talk > .45 and c.ell(x, my + 9 * s * talk, 11 * s, 6 * s, (236, 110, 120))
    elif face in ('scared', 'wow'): c.ell(x, my + 2 * s, 14 * s, 18 * s, (150, 40, 50), ow)
    elif face == 'laugh': c.d.chord([v * SS for v in (x - 34 * s, my - 30 * s, x + 34 * s, my + 32 * s)], 0, 180, fill=(176, 44, 56), outline=OUT, width=int(ow * SS))
    elif face in ('sad', 'pain', 'angry'): c.d.arc([v * SS for v in (x - 24 * s, my - 4 * s, x + 24 * s, my + 30 * s)], 200, 340, fill=OUT, width=int(8 * s * SS))
    elif face == 'cool': c.line([(x - 26 * s, my + 2 * s), (x - 4 * s, my + 9 * s), (x + 16 * s, my + 5 * s), (x + 30 * s, my - 8 * s)], OUT, 8 * s)
    elif face == 'sleep': c.ell(x, my, 9 * s, 7 * s, (150, 40, 50), 3 * s)
    else: c.d.arc([v * SS for v in (x - 28 * s, my - 26 * s, x + 28 * s, my + 16 * s)], 20, 160, fill=OUT, width=int(8 * s * SS))
def says(c, x, top, s=.5, role='aibek'):
    """a thing speaks: the cloud goes above `top`; returns the mouth"""
    return _say(c, role, x, top + 845 * s, s)

# ================================================================ Aibek's things ((x, y) = middle of the base)
def chair0(c, x, y):
    W0, W1 = (196, 128, 70), (150, 92, 48)
    for d in (-1, 1): c.rect(x + d * 92 - 13, y - 420, x + d * 92 + 13, y - 190, W1, 6, r=8)
    c.rect(x - 118, y - 470, x + 118, y - 300, W0, 7, r=30)
    for d in (-1, 1): c.rect(x + d * 78 - 11, y - 200, x + d * 78 + 11, y - 34, W1, 6); c.poly([(x + d * 88, y - 170), (x + d * 116, y - 170), (x + d * 126, y), (x + d * 100, y)], W0, 6)
    c.poly([(x - 122, y - 232), (x + 122, y - 232), (x + 142, y - 168), (x - 142, y - 168)], (214, 74, 74), 7); c.poly([(x - 104, y - 224), (x + 104, y - 224), (x + 110, y - 208), (x - 110, y - 208)], (236, 116, 108))
def chair(c, x, y, s=1.0, me=False, face='smile', look=(0, 0), hop=0, rot=0, speak=True):
    c.soft_shadow(x, y, 150 * s, 16 * s, 70); y -= hop; put(c, 'chair', 420, 560, 210, 520, chair0, x, y, s, rot)
    if me: r = math.radians(rot); hx, hy = x - 385 * s * math.sin(r), y - 385 * s * math.cos(r); mug(c, hx, hy, .85 * s, face, says(c, hx, hy - 210 * s, .55 * s) if speak else 0, look); cap(c, x - 462 * s * math.sin(r), y - 462 * s * math.cos(r), .82 * s, rot)
def pillow0(c, x, y):
    q = spline([(x - 200, y - 130), (x, y - 112), (x + 200, y - 130), (x + 176, y), (x + 200, y + 130), (x, y + 112), (x - 200, y + 130), (x - 176, y)], 10); c.poly(q, (248, 248, 252), 8)
    for k in range(-1, 2): c.line([(x + k * 110 - 26, y - 96), (x + k * 110 + 22, y + 96)], (190, 214, 240), 16)
    for a, b in ((-168, -96), (168, -96), (-168, 96), (168, 96)): c.line([(x + a, y + b), (x + a * .82, y + b * .74)], (180, 186, 205), 6)
def pillow(c, x, y, s=1.0, face='smile', rot=0, sq=0.0, look=(0, 0), speak=True):
    """(x, y) = middle; sq = squeezed by a blow"""
    put(c, 'pillow', 480, 340, 240, 170, pillow0, x, y, s, rot); r = math.radians(rot); mug(c, x, y + 8 * s, (1.05 - .15 * sq) * s, face, says(c, x, y - 250 * s, .55 * s) if speak else 0, look); cap(c, x - 122 * s * math.sin(r), y - 118 * s * math.cos(r), .72 * s, rot)
def pen0(c, x, y):
    """tip at (x, y), body goes up"""
    c.poly([(x, y), (x - 34, y - 86), (x + 34, y - 86)], (240, 214, 170), 6); c.poly([(x, y), (x - 13, y - 32), (x + 13, y - 32)], (206, 30, 40), 4); c.rect(x - 38, y - 520, x + 38, y - 82, (218, 40, 46), 7, r=8); c.rect(x - 24, y - 510, x - 12, y - 100, (246, 120, 116), 0, r=5); c.rect(x - 40, y - 150, x + 40, y - 122, (240, 240, 244), 5)
def pen(c, x, y, s=1.0, rot=0, face='smile', look=(0, 0), speak=True, capx=0):
    put(c, 'pen', 160, 580, 80, 550, pen0, x, y, s, rot); r = math.radians(rot); F = lambda h: (x - h * s * math.sin(r), y - h * s * math.cos(r)); fx, fy = F(320); mug(c, fx, fy, .62 * s, face, says(c, fx, F(660)[1], .55 * s) if speak else 0, look); q = F(520 + capx); cap(c, *q, .5 * s, rot)
def ballme(c, x, y, r=60, rot=0.0, face='smile', shadow=None, look=(0, 0), speak=True, tilt=0):
    ball(c, x, y, r, rot, shadow); mug(c, x, y + r * .12, r / 92, face, says(c, x, y - r * 2.2, r / 170) if speak else 0, look); a = math.radians(tilt); cap(c, x - r * .72 * math.sin(a), y - r * .72 * math.cos(a), r / 128, tilt)
def bush0(c, x, y):
    for a, b, r in ((-130, -70, 78), (130, -70, 78), (-70, -130, 84), (70, -130, 84), (0, -80, 100), (0, -170, 72)): c.ell(x + a, y + b, r + 6, r + 1, OUT)
    for a, b, r in ((-130, -70, 78), (130, -70, 78), (-70, -130, 84), (70, -130, 84), (0, -80, 100), (0, -170, 72)): c.ell(x + a, y + b, r, r - 5, (70, 156, 66)); c.ell(x + a - r * .25, y + b - r * .35, r * .45, r * .32, (106, 190, 90))
    for a, b in ((-150, -50), (-60, -180), (110, -130), (150, -60), (-20, -30)): c.ell(x + a, y + b, 11, 11, (240, 90, 110), 3)
def bush(c, x, y, s=1.0, me=True, face='cool', look=(0, 0), speak=True): c.soft_shadow(x, y, 210 * s, 18 * s, 70); put(c, 'bush', 500, 320, 250, 290, bush0, x, y, s); me and (mug(c, x, y - 100 * s, .95 * s, face, says(c, x, y - 380 * s, .55 * s) if speak else 0, look), cap(c, x, y - 220 * s, .75 * s, 4))
def post0(c, x, y):
    c.rect(x - 24, y - 150, x + 24, y, (90, 100, 120), 6); c.d.pieslice([v * SS for v in (x - 120, y - 520, x + 120, y - 290)], 180, 360, fill=(44, 110, 190), outline=OUT, width=int(7 * SS)); c.rect(x - 120, y - 410, x + 120, y - 140, (54, 126, 208), 7, r=10); c.rect(x - 116, y - 414, x + 116, y - 396, (54, 126, 208)); c.rect(x - 78, y - 392, x + 78, y - 366, (24, 40, 70), 5, r=8); c.text(x, y - 172, "ПОШТА", 34, WHITE, path=FB)
def postbox(c, x, y, s=1.0, face='cool', look=(0, 0), speak=True): c.soft_shadow(x, y, 130 * s, 14 * s, 70); put(c, 'post', 300, 580, 150, 550, post0, x, y, s); mug(c, x, y - 275 * s, .85 * s, face, says(c, x, y - 640 * s, .55 * s) if speak else 0, look); cap(c, x, y - 500 * s, .72 * s)
def bin0(c, x, y):
    c.poly([(x - 128, y - 300), (x + 128, y - 300), (x + 104, y), (x - 104, y)], (92, 166, 104), 7)
    for k in (-1, 0, 1): c.line([(x + k * 62, y - 286), (x + k * 50, y - 14)], (66, 130, 80), 9)
    c.rect(x - 142, y - 326, x + 142, y - 290, (70, 138, 84), 7, r=12)
def binme(c, x, y, s=1.0, face='cool', look=(0, 0), lid=0.0, speak=True, trash=0):
    c.soft_shadow(x, y, 140 * s, 14 * s, 70)
    if trash: [c.poly([(x + (a - 14) * s, y - 318 * s), (x + (a + 8) * s, y - (370 + b) * s), (x + (a + 34) * s, y - 318 * s)], q, 5 * s) for a, b, q in ((-90, 10, (240, 214, 80)), (-30, 40, (236, 236, 240)), (40, 16, (210, 120, 70)))]
    put(c, 'bin', 340, 380, 170, 350, bin0, x, y, s); mug(c, x, y - 165 * s, .95 * s, face, says(c, x, y - 520 * s, .55 * s) if speak else 0, look); lid < .5 and not trash and cap(c, x, y - 326 * s, .85 * s); trash and cap(c, x + 100 * s, y - 335 * s, .62 * s, -16)
def bill0(c, x, y, col=((178, 214, 168), (96, 150, 92)), v='20 000'):
    c.rect(x - 260, y - 130, x + 260, y + 130, col[0], 8, r=12); c.rect(x - 240, y - 110, x + 240, y + 110, None, 5, r=8, outline=col[1]); [c.ell(x + d * 196, y + 72, 20, 20, col[1]) for d in (-1, 1)]; c.text(x - 172, y - 76, v, 34, col[1], path=FB); c.text(x + 172, y - 76, v, 34, col[1], path=FB); c.text(x, y + 84, "ТЕҢГЕ", 34, col[1], path=FB)
def bill(c, x, y, s=1.0, rot=0, face='smile', look=(0, 0), speak=True):
    put(c, 'bill', 580, 320, 290, 160, bill0, x, y, s, rot); mug(c, x, y - 8 * s, .95 * s, face, says(c, x, y - 300 * s, .55 * s) if speak else 0, look); r = math.radians(rot); cap(c, x - 128 * s * math.sin(r), y - 128 * s * math.cos(r), .62 * s, rot)
def bill5(c, x, y, s=1.0, rot=0): put(c, 'bill5', 580, 320, 290, 160, lambda q, a, b: bill0(q, a, b, ((214, 176, 200), (150, 84, 124)), '5 000'), x, y, s, rot)
def coin0(c, x, y): c.ell(x, y, 120, 120, (206, 146, 40), 8); c.ell(x, y, 98, 98, (250, 204, 74)); [c.line([(x + math.cos(a) * 104, y + math.sin(a) * 104), (x + math.cos(a) * 114, y + math.sin(a) * 114)], (150, 100, 24), 5) for a in np.linspace(0, 6.28, 36, False)]; c.ell(x - 40, y - 52, 22, 13, (255, 236, 160))
def coinme(c, x, y, s=1.0, rot=0, face='smile', look=(0, 0), speak=True):
    put(c, 'coin', 260, 260, 130, 130, coin0, x, y, s, rot % 360 if rot else 0); a = math.radians(rot); mug(c, x, y + 6 * s, .85 * s, face, says(c, x, y - 260 * s, .5 * s) if speak else 0, look); cap(c, x - 100 * s * math.sin(a), y - 100 * s * math.cos(a), .6 * s, rot)
def dombrame(c, x, y, s=1.0, rot=0, face='smile', look=(0, 0), speak=True, strings=0.0):
    """(x, y) = middle of the round body; rot > 0 leans the neck to the left"""
    def f(q, a, b): paste(q, scaled(('dom', 1.0, None), dombra_spr(), 1.0), a - 130, b - 640)
    put(c, 'dome', 300, 920, 150, 650, f, x, y, s, rot); mug(c, x, y + 16 * s, .78 * s, face, says(c, x, y - 300 * s, .55 * s) if speak else 0, look); r = math.radians(rot); cap(c, x - 640 * s * math.sin(r), y - 640 * s * math.cos(r), .4 * s, rot)
def ice(c, x, y, s=1.0, melt=0.0, face='smile', look=(0, 0), speak=True):
    """(x, y) = middle of the base; melt 0..1"""
    w = 150 * s * (1 - .25 * melt); h = 270 * s * (1 - .62 * melt); d = 44 * s
    if melt > 0: c.ell(x + 10 * s, y + 4 * s, (170 + 170 * melt) * s, (20 + 26 * melt) * s, (170, 220, 246), 4 * s); c.ell(x - 40 * s, y - 2 * s, (60 + 60 * melt) * s, 9 * s, (226, 246, 255))
    else: c.soft_shadow(x, y, 180 * s, 18 * s, 60)
    top = spline([(x - w, y - h * .5), (x - w * .96, y - h), (x, y - h - 6 * s), (x + w * .96, y - h), (x + w, y - h * .5), (x + w * .98, y), (x, y + 6 * s), (x - w * .98, y)], 8); c.poly(top, (164, 216, 244), 8 * s); c.poly(spline([(x - w * .84, y - h * .5), (x - w * .8, y - h * .88), (x, y - h * .9), (x + w * .8, y - h * .88), (x + w * .84, y - h * .5), (x + w * .8, y - h * .12), (x, y - h * .1), (x - w * .8, y - h * .12)], 6), (204, 236, 252)); c.line([(x - w * .62, y - h * .74), (x - w * .62, y - h * .4)], WHITE, 13 * s); c.ell(x - w * .62, y - h * .24, 7 * s, 7 * s, WHITE)
    for k in range(3):
        if melt > .02: u = (Q.STATE['T'] * .8 + k / 3) % 1; c.ell(x + (k - 1) * w * .7, y - h * (1 - u) - 4 * s, 9 * s, 13 * s, (140, 204, 240), 3 * s)
    mug(c, x, y - h * .46, (.98 - .32 * melt) * s, face, says(c, x, y - h - 200 * s, .55 * s) if speak else 0, look); cap(c, x + 8 * s * melt, y - h * .99, (.78 - .08 * melt) * s, -10 * melt)
BR, BD, BL = (190, 126, 74), (150, 92, 50), (240, 212, 172)
def bear0(c, x, y, smirk=False, face=True, body=BR, leg=0, ribbon=True):
    """toy bear, sitting; (x, y) = middle of the base"""
    for d in (-1, 1): c.ell(x + d * 84, y - 268, 40, 40, body, 7); c.ell(x + d * 84, y - 266, 22, 22, BL)
    for d in (-1, 1): c.ell(x + d * 104, y - 110, 34, 58, body, 7)
    c.ell(x, y - 92, 100, 94, body, 7); c.ell(x, y - 82, 62, 62, BL)
    for d in (-1, 1): c.ell(x + d * 74, y - 26, 50, 38, body, 7); c.ell(x + d * 78, y - 24, 27, 21, BL)
    c.ell(x, y - 206, 110, 94, body, 7); c.ell(x, y - 178, 46, 34, BL, 0)
    if face:
        for d in (-1, 1): c.ell(x + d * 42, y - 222, 13, 15, (30, 24, 24)); c.ell(x + d * 42 - 4, y - 228, 4, 5, WHITE)
        mouth(c, x, y, smirk)
    c.ell(x, y - 194, 16, 11, (60, 36, 30))
    if ribbon: c.poly([(x, y - 122), (x - 46, y - 146), (x - 46, y - 100)], (220, 60, 70), 5); c.poly([(x, y - 122), (x + 46, y - 146), (x + 46, y - 100)], (220, 60, 70), 5); c.ell(x, y - 122, 13, 13, (240, 90, 90), 5)
def mouth(c, x, y, smirk):
    if smirk: c.line([(x - 24, y - 168), (x - 4, y - 161), (x + 16, y - 166), (x + 34, y - 184)], OUT, 7); c.line([(x + 30, y - 192), (x + 40, y - 180)], OUT, 5)
    else: c.d.arc([v * SS for v in (x - 24, y - 196, x + 24, y - 160)], 20, 160, fill=OUT, width=int(6 * SS))
def bear(c, x, y, s=1.0, me=False, smirk=False, rot=0, flip=False, tag=None, face=None, look=(0, 0), speak=None, shadow=True, sale=0.0):
    """me = wears the cap; face = Aibek's living face instead of the plain toy one"""
    shadow and c.soft_shadow(x, y, 130 * s, 13 * s, 60); lively = face is not None
    put(c, ('bear', smirk, not lively), 360, 360, 180, 330, lambda q, a, b: bear0(q, a, b, smirk, not lively), x, y, s, rot, flip); r = math.radians(rot); F = lambda a, b: (x + (a * math.cos(r) - b * math.sin(r)) * s, y - (a * math.sin(r) + b * math.cos(r)) * s)
    if lively:
        tk = says(c, x, y - 460 * s, .55 * s) if speak is not False else 0; T = Q.STATE['T']; shut = face != 'scared' and T % 3.3 < .13 or face == 'sleep'
        for d in (-1, 1):
            q = F(d * 42, 224); R = 24 if face in ('scared', 'wow') else 20
            if shut: c.d.arc([v * SS for v in (q[0] - 18 * s, q[1] - 12 * s, q[0] + 18 * s, q[1] + 12 * s)], 20, 160, fill=OUT, width=int(7 * s * SS))
            else: c.ell(*q, R * s, (R + 2) * s, WHITE, 5 * s); c.ell(q[0] + look[0] * 7 * s, q[1] + look[1] * 7 * s, 11 * s, 11 * s, IR); c.ell(q[0] + look[0] * 7 * s, q[1] + look[1] * 7 * s, 6 * s, 6 * s, (20, 16, 16)); c.ell(q[0] + look[0] * 7 * s - 4 * s, q[1] - 5 * s, 4 * s, 4 * s, WHITE)
            a, b = {'sad': (8, -8), 'scared': (12, -4), 'angry': (-12, 8), 'blank': (0, 0)}.get(face, (0, 0)); face != 'blank' and c.line([F(d * 24, 262 + a), F(d * 60, 262 + b)], OUT, 8 * s)
        if tk > .1 or face in ('scared', 'wow'): k = max(tk, .5 if face in ('scared', 'wow') else 0); c.ell(*F(0, 166), 15 * s, (5 + 15 * k) * s, (150, 40, 50), 4 * s)
        elif face in ('sad', 'angry'): q = F(0, 158); c.d.arc([v * SS for v in (q[0] - 22 * s, q[1] - 6 * s, q[0] + 22 * s, q[1] + 20 * s)], 200, 340, fill=OUT, width=int(6 * s * SS))
        elif smirk or face == 'cool': c.line([F(-24, 168), F(-4, 161), F(16, 166), F(34, 184)], OUT, 7 * s)
        else: q = F(0, 172); c.d.arc([v * SS for v in (q[0] - 22 * s, q[1] - 14 * s, q[0] + 22 * s, q[1] + 14 * s)], 20, 160, fill=OUT, width=int(6 * s * SS))
    if me: cap(c, *F(0, 282), .82 * s, rot)
    if tag:
        q = F(58, 92); c.line([F(30, 118), q], (90, 70, 60), 4 * s); w = (c.tw(tag, 40 * s, FB) + 36 * s); c.rect(q[0] - 14 * s, q[1], q[0] - 14 * s + w, q[1] + 66 * s, (255, 250, 230), 5 * s, r=10 * s); c.text(q[0] - 14 * s + w / 2, q[1] + 33 * s, tag, 40 * s, (200, 40, 40), path=FB)
    if sale > 0: q = F(-66, 96); star_x(c, *q, 92 * s * sale, (240, 50, 50), 12, 5 * s); c.text(*q, "−50%", 44 * s * sale, (255, 240, 120), path=FB)

# ================================================================ other toys, the umbrella, the kettle
RG, RD, RI = (176, 170, 172), (132, 126, 132), (226, 190, 194)
def rabbit0(c, x, y, eyes=True):
    """old toy rabbit with a torn ear, a patch and one button eye"""
    c.poly(spline([(x - 60, y - 262), (x - 92, y - 400), (x - 64, y - 470), (x - 30, y - 400), (x - 20, y - 268)]), RG, 7); c.poly(spline([(x - 56, y - 290), (x - 72, y - 390), (x - 60, y - 430), (x - 44, y - 380), (x - 38, y - 290)]), RI)
    c.poly([(x + 20, y - 268), (x + 34, y - 372), (x + 58, y - 350), (x + 66, y - 378), (x + 84, y - 340), (x + 62, y - 262)], RG, 7); [c.line([(x + 46 + k * 11, y - 352 - (k % 2) * 14), (x + 52 + k * 11, y - 386 - (k % 2) * 10)], (240, 236, 226), 5) for k in range(3)]
    for d in (-1, 1): c.ell(x + d * 92, y - 112, 27, 56, RG, 7)
    c.ell(x, y - 90, 88, 90, RG, 7); c.rect(x - 40, y - 110, x + 22, y - 50, (120, 140, 180), 5, r=4); [c.line([(x - 44 + k * 18, y - 116), (x - 44 + k * 18, y - 102)], (240, 230, 200), 4) for k in range(4)]
    for d in (-1, 1): c.ell(x + d * 64, y - 22, 50, 30, RG, 7)
    c.ell(x, y - 200, 92, 82, RG, 7); c.ell(x, y - 180, 15, 10, (190, 110, 120), 4); c.line([(x, y - 170), (x, y - 160)], OUT, 5); c.line([(x - 62, y - 176), (x - 100, y - 184)], RD, 4); c.line([(x + 62, y - 176), (x + 100, y - 184)], RD, 4)
def rabbit(c, x, y, s=1.0, alive=True, look=(0, 0), rot=0, speak=True):
    c.soft_shadow(x, y, 120 * s, 12 * s, 60); put(c, 'rabbit', 340, 540, 170, 510, rabbit0, x, y, s, rot); tk = says(c, x, y - 600 * s, .55 * s, 'rabbit') if speak else 0; ex, ey = x - 36 * s, y - 214 * s; T = Q.STATE['T']
    if alive and T % 3.7 > .14: c.ell(ex, ey, 21 * s, 23 * s, WHITE, 5 * s); c.ell(ex + look[0] * 7 * s, ey + look[1] * 7 * s, 11 * s, 11 * s, (60, 90, 150)); c.ell(ex + look[0] * 7 * s - 3 * s, ey - 4 * s, 4 * s, 4 * s, WHITE)
    elif alive: c.line([(ex - 20 * s, ey), (ex + 20 * s, ey)], OUT, 7 * s)
    else: c.ell(ex, ey, 14 * s, 15 * s, (40, 36, 40)); c.ell(ex - 4 * s, ey - 5 * s, 4 * s, 4 * s, WHITE)
    bx = x + 36 * s; c.ell(bx, ey, 20 * s, 20 * s, (214, 170, 80), 5 * s); [c.ell(bx + a * 6 * s, ey + b * 6 * s, 3 * s, 3 * s, OUT) for a in (-1, 1) for b in (-1, 1)]      # button eye
    if tk > .1: c.ell(x, y - 148 * s, 13 * s, (4 + 13 * tk) * s, (120, 50, 60), 4 * s)
    else: c.line([(x - 18 * s, y - 154 * s), (x, y - 160 * s), (x + 18 * s, y - 154 * s)], OUT, 5 * s)
def dino0(c, x, y):
    G, D = (96, 190, 110), (60, 140, 80); c.poly(spline([(x + 40, y - 40), (x + 150, y - 30), (x + 240, y - 84), (x + 160, y - 110), (x + 60, y - 130)]), G, 7)
    [c.poly([(x + 60 + k * 26 - 20 * (k < 1), y - 240 + k * 44), (x + 110 + k * 26, y - 246 + k * 44), (x + 78 + k * 26, y - 196 + k * 44)], (250, 160, 60), 5) for k in range(4)]
    c.ell(x + 14, y - 110, 96, 108, G, 7); c.ell(x - 6, y - 96, 58, 78, (222, 244, 190)); [c.rect(x + d * 52 - 34, y - 44, x + d * 52 + 30, y, G, 7, r=16) for d in (-1, 1)]; c.ell(x - 26, y - 250, 100, 68, G, 7); c.ell(x - 6, y - 288, 20, 22, WHITE, 5); c.ell(x - 10, y - 286, 9, 10, OUT); c.poly([(x - 116, y - 232), (x - 20, y - 222), (x - 40, y - 200), (x - 104, y - 206)], (200, 60, 70), 5); [c.poly([(x - 106 + k * 20, y - 231 + k * 2), (x - 92 + k * 20, y - 229 + k * 2), (x - 99 + k * 20, y - 214 + k * 2)], WHITE, 2) for k in range(4)]; c.line([(x - 66, y - 140), (x - 104, y - 124)], OUT, 26); c.line([(x - 66, y - 140), (x - 104, y - 124)], G, 15)
def dino(c, x, y, s=1.0, rot=0, flip=False): put(c, 'dino', 520, 400, 200, 370, dino0, x, y, s, rot, flip)
UB, UD, UL = (44, 104, 206), (26, 68, 150), (92, 150, 236)
def umb0(c, x, y):
    """closed blue umbrella hanging by its handle; (x, y) = top of the handle"""
    c.d.arc([v * SS for v in (x - 34, y, x + 34, y + 68)], 180, 380, fill=OUT, width=int(20 * SS)); c.d.arc([v * SS for v in (x - 31, y + 3, x + 31, y + 65)], 180, 380, fill=(150, 92, 48), width=int(12 * SS)); c.rect(x - 34, y + 30, x - 18, y + 110, (150, 92, 48), 4)
    X = x - 26; c.poly([(X - 20, y + 104), (X + 20, y + 104), (X + 52, y + 190), (X + 38, y + 330), (X + 8, y + 460), (X - 8, y + 460), (X - 38, y + 330), (X - 52, y + 190)], UB, 6); c.poly([(X - 6, y + 112), (X + 14, y + 112), (X + 26, y + 200), (X + 4, y + 440)], UL); c.line([(X - 16, y + 116), (X - 28, y + 220), (X - 4, y + 452)], UD, 6); c.rect(X - 50, y + 212, X + 50, y + 236, UD, 5, r=5); c.ell(X + 30, y + 224, 7, 7, (250, 214, 90), 3); c.line([(X, y + 458), (X, y + 494)], (190, 196, 210), 8)
def umbrella(c, x, y, s=1.0, rot=0, eye=0.0, look=0.0, speak=False):
    """eye 0..1 = how far the eye is open"""
    put(c, 'umb', 180, 560, 100, 30, umb0, x, y, s, rot)
    if eye > 0:
        X, Y = x - 26 * s, y + 300 * s; h = 25 * eye; c.poly(spline([(X - 33 * s, Y), (X, Y - h * s), (X + 33 * s, Y), (X, Y + h * s)], 8), WHITE, 5 * s)
        if eye > .25: r = min(16, h * .8); c.ell(X + look * 11 * s, Y, 15 * s, r * s, (250, 190, 40)); c.ell(X + look * 11 * s, Y, 5 * s, r * .9 * s, (20, 16, 30))
        speak and says(c, X, y - 60 * s, .4 * s, 'umbrella')
def umbopen(c, x, y, s=1.0, rot=0):
    """open umbrella; (x, y) = the hand on the stick"""
    def f(c, x, y):
        c.line([(x, y + 40), (x, y - 330)], OUT, 14); c.line([(x, y + 40), (x, y - 330)], (190, 196, 210), 7); c.d.pieslice([v * SS for v in (x - 230, y - 420, x + 230, y - 40)], 180, 360, fill=UB, outline=OUT, width=int(7 * SS)); [c.d.pieslice([v * SS for v in (x - 230 + k * 115, y - 256, x - 115 + k * 115, y - 206)], 180, 360, fill=UD if k % 2 else UB, outline=OUT, width=int(5 * SS)) for k in range(4)]; c.d.arc([v * SS for v in (x - 115, y - 420, x + 115, y - 40)], 180, 360, fill=UD, width=int(6 * SS)); c.line([(x, y - 420), (x, y - 448)], OUT, 9); c.ell(x - 100, y - 340, 30, 18, UL)
    put(c, 'umbo', 520, 540, 260, 470, f, x, y, s, rot)
def kettle0(c, x, y):
    c.d.arc([v * SS for v in (x - 84, y - 300, x + 84, y - 110)], 180, 360, fill=OUT, width=int(24 * SS)); c.d.arc([v * SS for v in (x - 80, y - 296, x + 80, y - 114)], 180, 360, fill=(70, 60, 64), width=int(14 * SS)); c.poly([(x + 96, y - 96), (x + 190, y - 176), (x + 206, y - 150), (x + 110, y - 30)], (206, 50, 50), 7); c.poly(spline([(x - 130, y - 70), (x - 96, y - 176), (x, y - 206), (x + 96, y - 176), (x + 130, y - 70), (x + 110, y), (x, y + 6), (x - 110, y)]), (222, 60, 56), 8); c.ell(x - 66, y - 140, 22, 34, (244, 130, 120)); c.rect(x - 52, y - 216, x + 52, y - 190, (190, 40, 44), 6, r=8); c.ell(x, y - 226, 16, 14, (250, 214, 90), 5)
def kettle(c, x, y, s=1.0, alive=False, t=0, face='pain'):
    put(c, 'kettle', 460, 360, 210, 330, kettle0, x, y, s); steam(c, x + 200 * s, y - 180 * s, t, .9 * s); alive and mug(c, x, y - 84 * s, .8 * s, face, says(c, x, y - 420 * s, .55 * s, 'kettle'))
def poof(c, x, y, t, s=1.0, col=(255, 252, 240)):
    """puff of a transformation, t = seconds since it began"""
    if not 0 <= t < .75: return
    k = t / .75
    for j in range(12):
        a = j * math.pi / 6 + .2; d = (60 + 210 * ease(min(1, k * 1.4))) * s; r = (96 * (1 - k) ** .7 + 6) * s * (1 if j % 2 else .75)
        c.ell(x + math.cos(a) * d, y + math.sin(a) * d * .8, r, r, col, 5 * s)
    if k < .55: c.ell(x, y, 190 * s * (1 - k), 170 * s * (1 - k), col)
    for j in range(7): a = j * .9 + .4; d = (120 + 330 * k) * s; star_x(c, x + math.cos(a) * d, y + math.sin(a) * d * .8, 30 * s * (1 - k), ((255, 214, 60), (120, 220, 230), (255, 140, 120))[j % 3], 5, 3)
def pencilcase(c, x, y): pass

# ================================================================ people
def friend(c, x, y, s, t=0, face="smile", arms="down", **kw): dauren(c, x, y, s, t, face=face, arms=arms, role=kw.pop('role', 'erlan'), **kw)
def teach(c, x, y, s, t=0, face="smile", arms="down", **kw): saule(c, x, y, s, t, face=face, arms=arms, role=kw.pop('role', 'teacher'), **kw)
def serik(c, x, y, s, t=0, face="smile", arms="down", role="serik", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(245, 240, 230), chapan=(150, 40, 60), pants=(50, 50, 70), ornament=False, hair=(46, 38, 34), mustache=(46, 38, 34), hat="skullcap", talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
def driver(c, x, y, s, t=0, face="smile", arms="down", role="driver", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(70, 120, 170), pants=(60, 62, 74), ornament=False, hair=(60, 50, 44), beard=(90, 70, 56), talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw); flatcap(c, x, y, s, (200, 70, 60), kw)
def satushy(c, x, y, s, t=0, face="smile", arms="down", role="satushy", **kw):
    c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, shirt=(120, 90, 180), pants=(50, 50, 70), ornament=False, hair=(120, 80, 50), glasses=True, talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw)
    if kw.get('pose') != 'sit' and arms not in ('phone', 'hips'): q = y + _breath(x, s, kw); c.poly([(x - 50 * s, q - 470 * s), (x + 50 * s, q - 470 * s), (x + 62 * s, q - 220 * s), (x - 62 * s, q - 220 * s)], mul((250, 206, 70), c.amb), 5 * s); c.line([(x - 48 * s, q - 468 * s), (x - 34 * s, q - 564 * s)], mul((236, 180, 50), c.amb), 9 * s); c.line([(x + 48 * s, q - 468 * s), (x + 34 * s, q - 564 * s)], mul((236, 180, 50), c.amb), 9 * s)
def kyz(c, x, y, s, t=0, face="happy", arms="down", role="kyz", **kw): c.aibek(x, y, s, t, face=face, arms=_g(role, arms), cap=False, dress=(250, 190, 60), ornament=False, hair=(130, 76, 40), long_hair=True, talk=_say(c, role, x, y, s, kw.get("pose", "stand")), **kw); [c.ell(x + d * 74 * s, y - 792 * s + _breath(x, s, kw), 26 * s, 20 * s, (240, 80, 120), 5 * s) for d in (-1, 1)]
def korshi(c, x, y, s, t=0, face="smile", arms="down", **kw): c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(120, 150, 90), pants=(70, 66, 74), ornament=False, hair=(110, 106, 104), mustache=(110, 106, 104), talk=0, **kw)
