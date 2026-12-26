"""Realistic-looking props and places for «Егер сен байдың баласы болсаң ше?»: shaded shapes, textures, soft light.
Every picture is built once at the working resolution, kept in memory and in a disk cache, then pasted."""
import os, math, random, hashlib, inspect, tempfile
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from qlab import *   # noqa
import qlab as Q
REAL = .38    # how realistic the picture is: 1 = strong volume, texture and light, 0 = flat cartoon
CACHE = os.path.join(tempfile.gettempdir(), f'uiqy-cache-{REAL}'); os.makedirs(CACHE, exist_ok=True)
INK = (38, 32, 34)

# ---------------------------------------------------------------- numpy helpers
def noise2(w, h, cell, seed=0, oct_=4):
    """smooth fractal noise 0..1"""
    rng = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oct_):
        c = max(2, cell / 2 ** o); g = rng.random((int(h / c) + 3, int(w / c) + 3), np.float32)
        acc += amp * np.asarray(Image.fromarray(g).resize((int(g.shape[1] * c), int(g.shape[0] * c)), Image.BICUBIC))[:h, :w]; tot += amp; amp *= .5
    return np.clip(acc / tot, 0, 1)
def lerp3(a, b, k): k = k[..., None]; return np.asarray(a, np.float32) * (1 - k) + np.asarray(b, np.float32) * k
def to_img(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def grad(w, h, stops):
    """vertical gradient; stops = [(0..1, colour), ...]"""
    y = np.linspace(0, 1, h); return to_img(np.stack([np.interp(y, [s[0] for s in stops], [s[1][i] for s in stops]) for i in range(3)], -1)[:, None, :].repeat(w, 1))

def disk(fn):
    """cache a background/sprite function on disk (keyed by its source, arguments and resolution)."""
    src = hashlib.md5(b''.join(open(f, 'rb').read() for f in sorted({__file__, inspect.getsourcefile(fn)}))).hexdigest()[:10]
    @lru_cache(None)
    def g(*a):
        p = f"{CACHE}/{fn.__name__}-{src}-{hashlib.md5(repr((a, SS)).encode()).hexdigest()[:8]}.png"
        if os.path.exists(p):
            try: im = Image.open(p); im.load(); return im
            except Exception: pass
        im = fn(*a); tmp = f"{p}.{os.getpid()}.tmp"; im.save(tmp, 'PNG', compress_level=1); os.replace(tmp, p); return im
    g.__name__ = fn.__name__; return g

# ---------------------------------------------------------------- shaded canvas
def spline(pts, n=10, closed=True):
    """Catmull-Rom smooth curve through pts"""
    P = np.asarray(pts, float); m = len(P); out = []
    for i in range(m if closed else m - 1):
        p0, p1, p2, p3 = (P[(i - 1) % m], P[i], P[(i + 1) % m], P[(i + 2) % m]) if closed else (P[max(0, i - 1)], P[i], P[i + 1], P[min(m - 1, i + 2)])
        for k in range(n):
            t = k / n; out.append(tuple(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)))
    if not closed: out.append(tuple(P[-1]))
    return out
def tube(path, radii, n=8):
    """outline polygon of a limb: path points with a radius at each one"""
    a = spline([(x, y) for x, y in path], n, False); r = np.interp(np.linspace(0, len(radii) - 1, len(a)), range(len(radii)), radii); L, R = [], []
    for i, (x, y) in enumerate(a):
        x0, y0 = a[max(0, i - 1)]; x1, y1 = a[min(len(a) - 1, i + 1)]; d = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / d, (x1 - x0) / d
        L.append((x + nx * r[i], y + ny * r[i])); R.append((x - nx * r[i], y - ny * r[i]))
    def cap(c, p, q, rr, s):   # round end
        a0 = math.atan2(p[1] - c[1], p[0] - c[0]); return [(c[0] + math.cos(a0 + s * k * math.pi / 6) * rr, c[1] + math.sin(a0 + s * k * math.pi / 6) * rr) for k in range(1, 6)]
    return L + cap(a[-1], L[-1], R[-1], r[-1], -1) + R[::-1] + cap(a[0], R[0], L[0], r[0], -1)

class Art:
    """RGBA drawing surface; coordinates in units, `k` pixels per unit. solid() draws a volume: light from the upper left."""
    def __init__(self, w, h, k=None, ox=0, oy=0, bg=None):
        self.k = k or SS; self.ox, self.oy = ox, oy; self.w, self.h = int(w * self.k), int(h * self.k)
        self.img = Image.new('RGBA', (self.w, self.h), bg or (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.img)
    def P(self, pts): return [((x + self.ox) * self.k, (y + self.oy) * self.k) for x, y in pts]
    def mask(self, pts):
        m = Image.new('L', (self.w * 1, self.h * 1), 0); ImageDraw.Draw(m).polygon(self.P(pts), fill=255); return m
    def solid(self, pts, col, vol=18, lit=.34, dark=.42, ow=3, tex=None, ink=INK, edge=None):
        """filled shape with soft volume. vol = depth of the shading in units; tex(x, y) -> RGB array paints a pattern."""
        lit, dark = lit * REAL, dark * REAL
        polys = pts if isinstance(pts[0][0], (tuple, list)) else None
        if polys:
            for q_ in polys: v_ = self.P(q_); self.d.line(v_ + v_[:2], fill=ink, width=max(1, int(2 * ow * self.k)), joint='curve')
            pts = [v_ for q_ in polys for v_ in q_]; ow = 0
        p = self.P(pts); xs = [q[0] for q in p]; ys = [q[1] for q in p]; m = int(vol * self.k * 2 + ow * self.k + 3)
        x0, y0, x1, y1 = max(0, int(min(xs)) - m), max(0, int(min(ys)) - m), min(self.w, int(max(xs)) + m), min(self.h, int(max(ys)) + m)
        if x1 - x0 < 2 or y1 - y0 < 2: return
        w, h = x1 - x0, y1 - y0; q = [(x - x0, y - y0) for x, y in p]
        big = Image.new('L', (w * 2, h * 2), 0); [ImageDraw.Draw(big).polygon([((x - x0) * 2, (y - y0) * 2) for x, y in g_], fill=255) for g_ in ([self.P(v_) for v_ in polys] if polys else [p])]; mk = big.resize((w, h), Image.BOX)
        if tex is None:
            if isinstance(col[0], (tuple, list)): a = np.asarray(grad(w, h, [(0, col[0]), (1, col[1])]), np.float32)
            else: a = np.empty((h, w, 3), np.float32); a[:] = col[:3]
        else:
            Y, X = np.mgrid[y0:y1, x0:x1]; a = np.asarray(tex(X / self.k - self.ox, Y / self.k - self.oy), np.float32).copy()
        if vol:
            r = max(1, vol * self.k); inside = np.asarray(mk.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
            gx = np.roll(inside, int(r * .8), 1) - np.roll(inside, -int(r * .8), 1); gy = np.roll(inside, int(r * .8), 0) - np.roll(inside, -int(r * .8), 0)
            s = np.clip((-gx * .55 - gy) * -1.3, -1, 1)          # >0: faces the light
            a = np.where(s[..., None] > 0, a + (255 - a) * (np.clip(s, 0, 1) * lit)[..., None], a * (1 + (np.clip(s, -1, 0) * dark)[..., None]))
        im = to_img(a).convert('RGBA'); im.putalpha(mk); self.img.alpha_composite(im, (x0, y0))
        if ow: self.d.line(p + [p[0], p[1]], fill=ink, width=max(1, int(ow * self.k)), joint='curve')
    def flat(self, pts, col): self.d.polygon(self.P(pts), fill=col)
    def line(self, pts, col=INK, w=3): self.d.line(self.P(pts), fill=col, width=max(1, int(w * self.k)), joint='curve')
    def ell(self, x, y, rx, ry, col, ow=0, ink=INK):
        self.d.ellipse([(x - rx + self.ox) * self.k, (y - ry + self.oy) * self.k, (x + rx + self.ox) * self.k, (y + ry + self.oy) * self.k], fill=col, outline=ink if ow else None, width=max(1, int(ow * self.k)))
    def ball(self, x, y, rx, ry, col, ow=3, vol=None, **kw): self.solid([(x + math.cos(a) * rx, y + math.sin(a) * ry) for a in np.linspace(0, 2 * math.pi, 48, False)], col, vol or min(rx, ry) * .55, ow=ow, **kw)
    def box(self, x0, y0, x1, y1, col, vol=6, ow=3, r=0, **kw):
        if r: pts = [(cx + math.cos(a) * r, cy + math.sin(a) * r) for cx, cy, s in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)) for a in np.radians(np.linspace(s, s + 90, 7))]
        else: pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        self.solid(pts, col, vol, ow=ow, **kw)
    def text(self, x, y, s, size, col=(255, 255, 255), path=FB):
        from PIL import ImageFont
        f = ImageFont.truetype(FV, max(1, int(size * self.k))); f.set_variation_by_axes([900 if path == FB else 800]); self.d.text(((x + self.ox) * self.k, (y + self.oy) * self.k), s, font=f, fill=col, anchor='mm')
    def glow(self, x, y, r, col, a=.6):
        """additive soft light"""
        R = int(r * self.k); cx, cy = int((x + self.ox) * self.k), int((y + self.oy) * self.k); Y, X = np.mgrid[-R:R, -R:R]; g = np.clip(1 - np.hypot(X, Y) / R, 0, 1) ** 2 * a
        im = Image.new('RGBA', (2 * R, 2 * R), tuple(col) + (0,)); im.putalpha(to_img(g * 255)); self.over(im, cx - R, cy - R)
    def over(self, im, x, y):
        sx, sy = max(0, -x), max(0, -y); w, h = min(im.width - sx, self.w - max(0, x)), min(im.height - sy, self.h - max(0, y))
        if w > 0 and h > 0: self.img.alpha_composite(im.crop((sx, sy, sx + w, sy + h)), (max(0, x), max(0, y)))
    def shadow(self, pts, blur=14, a=.4, dx=0, dy=0):
        m = Image.new('L', (self.w, self.h), 0); ImageDraw.Draw(m).polygon(self.P([(x + dx, y + dy) for x, y in pts]), fill=int(255 * a)); m = m.filter(ImageFilter.GaussianBlur(blur * self.k)); s = Image.new('RGBA', m.size, (15, 12, 25, 0)); s.putalpha(m); self.img.alpha_composite(s)

def paste(c, im, x, y, a=1.0):
    """paste an RGBA picture with its top-left corner at (x, y) units"""
    px, py = int(round(x * SS)), int(round(y * SS))
    if px >= c.img.width or py >= c.img.height or px + im.width <= 0 or py + im.height <= 0: return
    if a < .995: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    c.img.paste(im, (px, py), im)
_rs = {}
def scaled(key, im, z, flip=False, rot=0):
    """resized copies of a sprite (small cache)"""
    k = (key, round(z, 3), flip, round(rot, 1))
    if k not in _rs:
        if len(_rs) > 160: _rs.clear()
        o = im if abs(z - 1) < 1e-3 else im.resize((max(1, int(im.width * z)), max(1, int(im.height * z))), Image.LANCZOS)
        if flip: o = o.transpose(Image.FLIP_LEFT_RIGHT)
        if rot: o = o.rotate(rot, Image.BICUBIC, expand=True)
        _rs[k] = o
    return _rs[k]
def lights(c, pts, a=1.0):
    """soft additive lamps on a live frame: pts = [(x, y, r, colour, strength)]"""
    for x, y, r, col, s in pts:
        g = _lamp(int(r * SS), tuple(col), round(s * a, 2)); paste(c, g, x - r, y - r)
@lru_cache(200)
def _lamp(R, col, s):
    Y, X = np.mgrid[-R:R, -R:R]; g = np.clip(1 - np.hypot(X, Y) / R, 0, 1) ** 2 * s; im = Image.new('RGBA', (2 * R, 2 * R), col + (0,)); im.putalpha(to_img(g * 255)); return im

# ================================================================ THE GIRAFFE
CREAM, PATCH = (240, 211, 158), (150, 86, 38)
def _patches(seeds, scale, fade):
    """reticulated coat: polygonal brown patches divided by cream lines; fade(x, y) 0..1 = how visible the patches are"""
    S = np.asarray(seeds, np.float32)
    def tex(X, Y):
        X = X.astype(np.float32); Y = Y.astype(np.float32); d1 = np.full(X.shape, 1e9, np.float32); d2 = d1.copy(); idx = np.zeros(X.shape, np.int32)
        wx = X + 5 * scale * np.sin(Y / (17 * scale)); wy = Y + 5 * scale * np.sin(X / (15 * scale))
        for i, (sx, sy) in enumerate(S):
            d = np.hypot(wx - sx, wy - sy); n = d < d1; d2 = np.where(n, d1, np.minimum(d2, d)); d1 = np.where(n, d, d1); idx = np.where(n, i, idx)
        f = fade(X, Y); gap = (d2 - d1) - (7 * scale + (1 - f) * 60 * scale); k = np.clip(gap / (3 * scale), 0, 1) * np.clip(f * 3, 0, 1)
        var = np.random.default_rng(3).random(len(S)).astype(np.float32)[idx] * .3 + .85; core = np.clip(1.12 - d1 / (110 * scale), .8, 1.12)
        base = lerp3(CREAM, (250, 232, 198), np.clip((Y + 250) / 500, 0, 1) * .5); return base * (1 - k[..., None]) + np.asarray(PATCH, np.float32) * (var * core)[..., None] * k[..., None]
    return tex
def _along(path, radii, step, seed):
    """patch seeds scattered along a tube"""
    rng = random.Random(seed); a = spline(path, 12, False); L = [0]
    for p, q in zip(a, a[1:]): L.append(L[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    out = []; s = 0; row = 0
    while s < L[-1] + step:
        r = np.interp(s / L[-1] * (len(radii) - 1), range(len(radii)), radii); st = max(step * .55, r * .72); i = min(len(a) - 2, int(np.searchsorted(L, s)))
        x, y = a[i]; x1, y1 = a[i + 1]; d = math.hypot(x1 - x, y1 - y) or 1; nx, ny = -(y1 - y) / d, (x1 - x) / d; n = max(1, round(2 * r / (st * 1.05)))
        for j in range(-1, n + 1): o = -r + (j + .5 + (.5 if row % 2 else 0)) * 2 * r / n + rng.uniform(-.12, .12) * st; q = rng.uniform(-.12, .12) * st; out.append((x + nx * o + (x1 - x) / d * q, y + ny * o + (y1 - y) / d * q))
        s += st; row += 1
    return out
GW, GH, GOX, GOY = 1700, 1660, 560, 1590     # sprite frame; origin = ground point under the body centre
def _gjoint(p, a, L): return (p[0] + math.sin(a) * L, p[1] + math.cos(a) * L)
def giraffe_art(gait, neck, mood, k):
    """side view, faces right. gait: None = stands, 0..1 = phase of the gallop; neck = lean forward in degrees; mood: calm, closed, wrinkle, sneeze, chew, happy"""
    A = Art(GW, GH, k, GOX, GOY); run = gait is not None; ph = (gait or 0) * 2 * math.pi; by = -690 + (math.sin(ph) * 22 if run else 0); tilt = math.sin(ph + .8) * .05 if run else 0
    def B(x, y): return (x * math.cos(tilt) - y * math.sin(tilt), by + x * math.sin(tilt) + y * math.cos(tilt))
    def leg(hip, a1, a2, a3, far, hind):
        L1, L2, L3 = (250, 302, 120) if hind else (262, 262, 120); kn = _gjoint(hip, a1, L1); fe = _gjoint(kn, a2, L2); ho = _gjoint(fe, a3, L3 - 34); path = [hip, ((hip[0] + kn[0]) / 2, (hip[1] + kn[1]) / 2), kn, ((kn[0] + fe[0]) / 2, (kn[1] + fe[1]) / 2), fe, ho]; rad = [72, 50, 29, 19, 21, 24] if hind else [60, 40, 28, 18, 21, 24]
        fade = lambda X, Y: np.clip(1.15 - np.hypot(X - hip[0], Y - hip[1]) / 420, 0, 1); T = _patches(_along(path[:4], [75, 60, 40, 30], 52, 4 + far), .62, fade)
        tex = (lambda X, Y: T(X, Y) * .66) if far else T; tb = tube(path, rad); A.solid(tb, CREAM, 13, tex=tex, ow=3.5 if far else 0)
        if not far: n_ = (len(tb) - 10) // 2; i_ = int(n_ * .2); A.line(tb[i_:n_ + 5 + n_ - i_], INK, 3.5)
        d = (math.sin(a3), math.cos(a3)); n = (d[1], -d[0]); hx, hy = ho; q = [(hx + n[0] * -23 , hy + n[1] * -23), (hx + n[0] * 24, hy + n[1] * 24), (hx + d[0] * 40 + n[0] * 36, hy + d[1] * 40 + n[1] * 36), (hx + d[0] * 40 - n[0] * 27, hy + d[1] * 40 - n[1] * 27)]; A.solid(q, (74, 54, 44) if not far else (52, 38, 32), 6, ow=3.5)
    def ang(p, hind):
        if not run: return (.05, .0, .0) if not hind else (-.05, .05, .0)
        s = math.sin(p); u = max(0, math.cos(p)); return (s * .62 + .06, s * .55 - u * (1.05 if not hind else .9), s * .45 - u * 1.25)
    f, h = B(168, 45), B(-185, 10); o = (0, .75, 3.0, 3.75) if run else (0, 0, 0, 0); so = 0 if run else 38
    leg((f[0] + 26 + so, f[1]), *ang(ph + o[1], False), 1, False); leg((h[0] - 14 - so, h[1]), *ang(ph + o[3], True), 1, True)
    t0 = B(-262, -92); sw = math.sin(ph * 1 + 1) * 40 if run else 8; tail = [t0, (t0[0] - 44 - (60 if run else 0), t0[1] + (70 if not run else 20)), (t0[0] - 62 - (130 if run else 0) + sw * .4, t0[1] + (200 if not run else 40 + sw))]; A.solid(tube(tail, [13, 8, 6]), CREAM, 4); tx, ty = tail[-1]
    A.solid(spline([(tx - 8, ty - 6), (tx + 10, ty), (tx + 12 - (40 if run else 0), ty + (50 if not run else 20)), (tx - 6 - (70 if run else 0), ty + (96 if not run else 40)), (tx - 18 - (30 if run else 0), ty + 40)]), (48, 32, 26), 6, ow=3)
    # neck and head geometry
    na = math.radians(24 + neck); b0 = B(176, -92); NL = 560; n1 = (b0[0] + math.sin(na * .75) * NL * .5, b0[1] - math.cos(na * .75) * NL * .5); n2 = (n1[0] + math.sin(na * 1.1) * NL * .5, n1[1] - math.cos(na * 1.1) * NL * .5); npath = [(b0[0] - 40, b0[1] + 78), b0, n1, n2]; nrad = [118, 92, 56, 44]
    # mane behind the neck
    ns = spline(npath[1:], 14, False); mane = []
    for i in range(2, len(ns)):
        x, y = ns[i]; x0, y0 = ns[i - 1]; d = math.hypot(x - x0, y - y0) or 1; nx, ny = (y - y0) / d, -(x - x0) / d; r = np.interp(i / (len(ns) - 1), [0, .5, 1], [92, 56, 44]); mane.append((x + nx * (r + 20 + (i % 2) * 8), y + ny * (r + 20 + (i % 2) * 8)))
    A.solid(mane + [(x, y) for x, y in ns[::-1]], (112, 62, 32), 7, ow=3)
    body = spline([B(-262, -70), B(-225, -138), B(-120, -150), B(30, -178), B(150, -205), B(235, -150), B(262, -40), B(225, 70), B(110, 128), B(-40, 132), B(-170, 98), B(-255, 30)]); rng = random.Random(9); seeds = []
    for j in range(-4, 4):
        for i in range(-6, 6): x, y = i * 82 + (41 if j % 2 else 0) + rng.uniform(-15, 15), j * 72 + 20 + rng.uniform(-13, 13); seeds.append(B(x, y))
    ang0 = lambda X, Y: np.where(((X - b0[0]) * math.cos(na) + (Y - b0[1]) * math.sin(na) > -400) & ((X - b0[0]) * math.sin(na) - (Y - b0[1]) * math.cos(na) > 20), 1.0, np.clip((by + 150 - Y) / 55, 0, 1)); nk = _along(npath[1:], nrad[1:], 78, 2)
    keep = [q for q in seeds if (q[0] - b0[0]) * math.sin(na) - (q[1] - b0[1]) * math.cos(na) < -30]; A.solid([body, tube(npath, nrad)], CREAM, 40, tex=_patches(keep + nk, .9, ang0), ow=4, lit=.3, dark=.5)
    leg((h[0], h[1] + 6), *ang(ph + o[2], True), 0, True); leg(f, *ang(ph + o[0], False), 0, False)
    giraffe_head(A, n2[0] + 6, n2[1] - 14, 1.0, math.radians({'sneeze': 26, 'wrinkle': -14, 'closed': -20}.get(mood, 6) + neck * .25), mood); return A.img
def giraffe_head(A, x, y, s, a, mood='calm'):
    """profile head, (x, y) = poll; a = nose-down angle"""
    ca, sa = math.cos(a), math.sin(a); R = lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s); H = lambda pts, n=8: spline([R(*p) for p in pts], n)
    for ex, col in ((-26, (196, 160, 112)), (-2, CREAM)):          # horns (ossicones): far, near
        A.solid(tube([R(ex + 10, -46), R(ex, -84), R(ex - 5, -112)], [13 * s, 10 * s, 11 * s]), col, 4 * s, ow=3 * s); A.ball(*R(ex - 6, -118), 15 * s, 13 * s, (52, 34, 28), 3 * s)
    A.solid(H([(-40, -44), (-78, -72), (-122, -78), (-104, -48), (-62, -22)]), (222, 186, 134), 6 * s, ow=3.5 * s); A.flat(H([(-56, -42), (-82, -60), (-106, -66), (-88, -48)]), (190, 130, 110, 255))
    jaw = {'sneeze': 40, 'chew': 14, 'happy': 12}.get(mood, 0)
    if jaw: A.solid(H([(20, 22), (120, 40 + jaw * .5), (196, 40 + jaw), (214, 56 + jaw), (190, 72 + jaw), (110, 64 + jaw * .6), (10, 44)]), (214, 178, 130), 8 * s, ow=3.5 * s); A.flat(H([(60, 24), (186, 30), (196, 44 + jaw), (110, 46 + jaw * .5)]), (122, 40, 46, 255))
    P = _patches([R(px, py) for px, py in ((-30, -10), (-8, 30), (22, 8), (14, -34), (52, -18), (54, 20), (-46, 26), (84, 4))], .42 * s, lambda X, Y: np.clip(1.0 - np.hypot(X - R(0, 5)[0], Y - R(0, 5)[1]) / (112 * s), 0, 1) * .8)
    wr = 8 if mood in ('wrinkle', 'closed') else 0; A.solid(H([(-52, -38), (-14, -56), (30, -50), (84, -30 - wr), (150, -18 - wr), (204, -8 - wr), (226, 14 - wr * .5), (220, 38), (186, 48), (120, 44), (62, 50), (8, 58), (-40, 46), (-62, 6)]), CREAM, 15 * s, tex=P, ow=4 * s)
    muz = Art(1, 1, A.k); lay = Image.new('L', A.img.size, 0); ImageDraw.Draw(lay).polygon(A.P(H([(150, -20 - wr), (204, -10 - wr), (228, 14), (221, 40), (186, 50), (140, 46)])), fill=120); q = Image.new('RGBA', A.img.size, (150, 104, 78, 0)); q.putalpha(ImageChops.multiply(lay.filter(ImageFilter.GaussianBlur(9 * s * A.k)), A.img.getchannel('A'))); A.img.alpha_composite(q)
    A.flat(H([(198, 2 - wr), (212, -2 - wr), (214, 8 - wr), (202, 11 - wr)]), (52, 32, 30, 255))                              # nostril
    if not jaw: A.line(spline([R(222, 32), R(180, 36), R(134, 30), R(118, 20 if mood != 'wrinkle' else 30)], 6, False), (96, 60, 46), 4 * s)
    if wr: [A.line(spline([R(128 + j * 20, -16 - wr), R(134 + j * 20, -2), R(130 + j * 20, 10)], 5, False), (140, 96, 66), 3.5 * s) for j in range(3)]
    ex, ey = 38, -16
    if mood in ('closed', 'sneeze', 'happy'):
        up = -1 if mood == 'happy' else 1; A.line(spline([R(ex - 24, ey), R(ex, ey + 12 * up), R(ex + 24, ey - 1)], 8, False), INK, 6 * s); [A.line([R(ex - 14 + j * 11, ey + 9 * up), R(ex - 20 + j * 13, ey + 20)], INK, 3.5 * s) for j in range(4) if up > 0]
    else:
        A.ell(*R(ex, ey), 23 * s, 19 * s, (250, 246, 238), 3 * s); A.ell(*R(ex + 3, ey), 16 * s, 16 * s, (58, 34, 22)); A.ell(*R(ex + 3, ey), 9 * s, 9 * s, (14, 10, 12)); A.ell(*R(ex + 9, ey - 7), 5 * s, 5 * s, (255, 255, 255))
        A.line(spline([R(ex - 27, ey + 2), R(ex - 10, ey - 19), R(ex + 14, ey - 18), R(ex + 27, ey)], 8, False), INK, 6 * s); [A.line([R(ex - 18 + j * 11, ey - 16 - (j in (1, 2)) * 4), R(ex - 25 + j * 13, ey - 32 - (j in (1, 2)) * 4)], INK, 3.5 * s) for j in range(4)]
@disk
def giraffe_spr(phase, neck, mood, k): return giraffe_art(None if phase is None else phase / 16, neck, mood, k)
def giraffe(c, x, y, s=1.0, phase=None, neck=0, mood='calm', flip=False, a=1.0):
    """(x, y) = ground under the body; about 1370*s units tall. phase = 0..1 gallop. Returns (sx, sy) of the saddle and the head point."""
    z = 1.0 if s > .8 else .75 if s > .5 else .5; kk = round(SS * z * (1 if s <= 1.05 else 1), 3); im = giraffe_spr(None if phase is None else int(phase * 16) % 16, int(round(neck / 4) * 4), mood, kk); q = s / z
    c.soft_shadow(x, y, 330 * s, 26 * s, 90); o = scaled(('g', phase and int(phase * 16) % 16, int(round(neck / 4) * 4), mood, kk), im, q, flip); f = -1 if flip else 1
    paste(c, o, x - (GOX if not flip else GW - GOX) * s, y - GOY * s, a); bob = math.sin((int(phase * 16) % 16) / 16 * 2 * math.pi) * 22 if phase is not None else 0
    na = math.radians(24 + neck); hx = 176 + (math.sin(na * .75) + math.sin(na * 1.1)) * 280; hy = -782 - (math.cos(na * .75) + math.cos(na * 1.1)) * 280 + bob
    return (x + f * 10 * s, y + (-862 + bob) * s), (x + f * hx * s, y + hy * s)
@disk
def giraffe_face_art(mood, k):
    """the head seen from the front"""
    A = Art(560, 900, k, 280, 330); sm = lambda p, n=8: spline(p, n)
    A.solid([(-92, 60), (92, 60), (140, 640), (-140, 640)], CREAM, 26, tex=_patches([(i * 74 + (37 if j % 2 else 0) - 150, 110 + j * 66) for j in range(8) for i in range(5)], .8, lambda X, Y: np.ones(X.shape, np.float32)), ow=5)
    for sx in (-1, 1):
        A.solid(sm([(sx * 92, -96), (sx * 170, -150), (sx * 228, -138), (sx * 190, -84), (sx * 112, -54)]), (224, 188, 136), 9, ow=5); A.flat(sm([(sx * 124, -96), (sx * 172, -126), (sx * 206, -126), (sx * 168, -90)]), (196, 136, 116, 255))
        A.solid(tube([(sx * 42, -130), (sx * 50, -200), (sx * 54, -246)], [21, 16, 17]), CREAM, 6, ow=5); A.ball(sx * 55, -256, 25, 21, (52, 34, 28), 5)
    P = _patches([(-58, -86), (58, -86), (0, -120), (-84, -20), (84, -20), (0, -52), (-46, 34), (46, 34), (0, 80)], .62, lambda X, Y: np.clip(1.0 - np.hypot(X, Y + 60) / 165, 0, 1) * .85)
    A.solid(sm([(-70, -160), (0, -176), (70, -160), (112, -92), (108, -10), (84, 90), (88, 170), (62, 226), (0, 240), (-62, 226), (-88, 170), (-84, 90), (-108, -10), (-112, -92)]), CREAM, 28, tex=P, ow=5); A.solid(sm([(-80, 150), (0, 128), (80, 150), (78, 204), (48, 232), (0, 238), (-48, 232), (-78, 204)]), (198, 150, 112), 15, ow=0)
    for sx in (-1, 1):
        A.flat(sm([(sx * 24, 166), (sx * 42, 160), (sx * 46, 176), (sx * 30, 182)]), (62, 38, 34, 255)); ex, ey = sx * 84, -40
        if mood == 'closed': A.line(sm([(ex - 28, ey), (ex, ey + 15), (ex + 28, ey)], 8)[:17], INK, 8)
        else:
            A.ell(ex, ey, 31, 29, (250, 246, 238), 5); A.ell(ex - sx * 5, ey + 2, 22, 22, (58, 34, 22)); A.ell(ex - sx * 5, ey + 2, 12, 12, (14, 10, 12)); A.ell(ex - sx * 5 + 8, ey - 8, 7, 7, (255, 255, 255)); A.line(spline([(ex - 36, ey + 2), (ex - 12, ey - 27), (ex + 12, ey - 27), (ex + 36, ey + 2)], 8, False), INK, 8); [A.line([(ex + (j - 1.5) * 15, ey - 26), (ex + (j - 1.5) * 24, ey - 48)], INK, 5) for j in range(4)]
    A.line(spline([(-54, 200), (-24, 210), (0, 205), (24, 210), (54, 200)], 8, False), (90, 54, 44), 6); return A.img
def giraffe_face(c, x, y, s=1.0, mood='calm'): paste(c, scaled(('gf', mood), giraffe_face_art(mood, SS), s), x - 280 * s, y - 330 * s)
