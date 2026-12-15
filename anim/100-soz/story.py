"""Timeline and shots of «Жүз сөз»."""
import json, math, random
from PIL import Image, ImageDraw
import engine as E
from engine import OW, OH
from world import WW, WH
from lines import CH
from anchors import A as ANCH

WORDS = json.load(open("words.json"))
ORDER = ["00", "T", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14"]
PADS = {"00": (0.2, 2.5), "01": (10, 4), "02": (5, 6), "03": (6, 6), "04": (10, 7), "05": (10, 8), "06": (6, 8),
        "07": (8, 10), "08": (6, 8), "09": (10, 10), "10": (10, 10), "11": (8, 8), "12": (8, 8), "13": (6, 12),
        "14": (10, 12)}
TITLE_LEN = 6.5

STARTS, LENS = {}, {}
_t = 0.0
for _c in ORDER:
    STARTS[_c] = _t
    LENS[_c] = TITLE_LEN if _c == "T" else PADS[_c][0] + WORDS[_c]["dur"] + PADS[_c][1]
    _t += LENS[_c]
TOTAL = _t

# word table: per chapter list of (line, k, start, end, word, spk, counted) in chapter-local time
WT = {}
for _c in CH:
    rows, i = [], 0
    for li, (spk, txt) in enumerate(CH[_c]):
        for k, w in enumerate(txt.split()):
            s, e, ww, sp, cnt = WORDS[_c]["words"][i]
            rows.append((li, k, PADS[_c][0] + s, PADS[_c][0] + e, ww, sp, cnt))
            i += 1
    WT[_c] = rows

# counter drop events (global time)
EVENTS = []
for _c in CH:
    for li, k, s, e, w, sp, cnt in WT[_c]:
        if cnt: EVENTS.append(STARTS[_c] + s + 0.04)
_typed = [r for r in WT["02"] if r[4] == "Жазған"][0]
EVENTS.append(STARTS["02"] + _typed[2] + 1.2)
EVENTS.sort()
assert len(EVENTS) == 100, len(EVENTS)


def counter_value(tg):
    if tg < STARTS["01"]: return 4
    n = 0
    for e in EVENTS:
        if e <= tg: n += 1
        else: break
    return 100 - n


def last_drop(tg):
    best = None
    for e in EVENTS:
        if e <= tg: best = e
        else: break
    return best


# SFX list (global time, name, gain)
SFX = []


def sfx(ch, tl, name, gain=1.0):
    SFX.append((STARTS[ch] + tl, name, gain))


for _e in EVENTS:
    SFX.append((_e, "ding", 0.55))


# ------------------------------------------------------------------ helpers
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t


def mv(a, b, t0, t1):
    return lambda tl: lerp(a, b, ease((tl - t0) / max(1e-6, t1 - t0)))


def st(pairs, default=None):
    def f(tl):
        v = default
        for t, val in pairs:
            if tl >= t: v = val
        return v
    return f


def cam_kf(*kfs):
    """kfs: (t, (cx, cy, z)) ... eased interpolation between keyframes."""
    def f(tl):
        if tl <= kfs[0][0]: return kfs[0][1]
        for (t0, a), (t1, b) in zip(kfs, kfs[1:]):
            if tl <= t1:
                u = ease((tl - t0) / max(1e-6, t1 - t0))
                return tuple(lerp(a[i], b[i], u) for i in range(3))
        return kfs[-1][1]
    return f


def head(x, y, s, z=2.2, sit=False, dy=0):
    return (x, y - (560 - (150 if sit else 0)) * s + dy, z)


def act(role, x, y, s=1.0, **kw):
    d = dict(role=role, x=x, y=y, s=s)
    d.update(kw)
    return d


WIDE = (WW / 2, WH / 2, 1.0)


class Ch:
    def __init__(self, ch):
        self.ch, self.pre, self.post = ch, PADS[ch][0], PADS[ch][1]
        self.end = LENS[ch]
        self.shots = []

    def ls(self, i): return self.pre + ANCH[self.ch][i][0]
    def le(self, i): return self.pre + ANCH[self.ch][i][1]

    def w(self, i, k):
        for li, kk, s, e, *_ in WT[self.ch]:
            if li == i and kk == k: return s
        raise KeyError((i, k))

    def wfind(self, word, nth=0):
        sw = lambda x: x.strip("«»,.!?…:")
        hits = [r[2] for r in WT[self.ch] if sw(r[4]) == sw(word)]
        return hits[nth]

    def shot(self, t0, t1, **spec):
        self.shots.append((t0, t1, spec))

    def sfx(self, tl, name, gain=1.0):
        sfx(self.ch, tl, name, gain)


# ------------------------------------------------------------------ overlay builders (screen space)
def ov_tag(title, t0=0.3, t1=4.5):
    def f(img, tl, d):
        if t0 <= tl <= t1:
            a = min(1, (tl - t0) / 0.3, (t1 - tl) / 0.3)
            x = 40 - (1 - a) * 300
            E.pill(d, x, 112, title, 30, (220, 50, 50))
        return img
    return f


def ov_time(s, t0=0.3, t1=4.5):
    def f(img, tl, d):
        if t0 <= tl <= t1:
            a = min(1, (tl - t0) / 0.3, (t1 - tl) / 0.3)
            E.pill(d, OW - 40 - E.tw(s, 30, E.FB) - 44 + (1 - a) * 300, 60, s, 30, (30, 30, 40))
        return img
    return f


def ov_big(s, t0, t1, y=300, size=96, col=(255, 255, 255), sub=None):
    def f(img, tl, d):
        if t0 <= tl <= t1:
            k = min(1.0, (tl - t0) / 0.25)
            sc = 1 + 0.15 * math.sin(k * math.pi) if k < 1 else 1
            a = min(1, (t1 - tl) / 0.3)
            if a <= 0: return img
            E.text(d, OW / 2, y, s, size * sc, fill=col, stroke=size * 0.1, path=E.FB)
            if sub: E.text(d, OW / 2, y + size * 0.95, sub, size * 0.42, fill=(255, 255, 255), stroke=6)
        return img
    return f


def ov_words(words, t0, t1, cross=False, y=260):
    """Floating quoted words; optionally crossed out."""
    def f(img, tl, d):
        if not (t0 <= tl <= t1): return img
        n = len(words)
        for i, w_ in enumerate(words):
            ti = t0 + i * (t1 - t0) * 0.6 / n
            if tl < ti: continue
            x = OW * (i + 1) / (n + 1)
            yy = y + 30 * math.sin(tl * 1.5 + i)
            E.pill(d, x, yy, w_, 40, (255, 255, 255), fg=(30, 30, 30), anchor_left=False, path=E.FX)
            if cross and tl > ti + 0.7:
                ww = E.tw(w_, 40) / 2 + 30
                d.line([(x - ww, yy), (x + ww, yy)], fill=(230, 50, 50), width=7)
        return img
    return f


def ov_phone(title, msgs_fn, typing_fn=None, t0=0, t1=1e9, header=(40, 120, 200)):
    def f(img, tl, d):
        if not (t0 <= tl <= t1): return img
        a = min(1, (tl - t0) / 0.35, (t1 - tl) / 0.35)
        return E.phone(img, tl, title, msgs_fn(tl), typing_fn(tl) if typing_fn else None, alpha=max(0, a), header=header)
    return f


def ov_fx(kind, t0, t1, col=None, k=0.6):
    if col is None: col = (255, 255, 255) if kind == "flash" else (0, 0, 0)
    def f(img, tl, d):
        if not (t0 <= tl <= t1): return img
        u = (tl - t0) / (t1 - t0)
        if kind == "flash": return E.blend(img, col, k * (1 - u))
        if kind == "fadein": return E.blend(img, col, 1 - ease(u))
        if kind == "fadeout": return E.blend(img, col, ease(u))
        if kind == "vig": return E.vignette(img, k, col)
        if kind == "sepia": return E.sepia(img, k)
        if kind == "desat": return E.desat(img, k)
        return img
    return f


def ov_typing(full, t0, t1):
    words = full.split()
    def f(tl):
        if tl < t0: return ""
        n = int(len(words) * min(1.0, (tl - t0) / max(0.01, t1 - t0)) + 0.999)
        return " ".join(words[:n])
    return f


# ------------------------------------------------------------------ chapters
CHAPTERS = {}


def chapter(fn):
    c = Ch(fn.__name__[1:])
    fn(c)
    CHAPTERS[c.ch] = c
    return fn


@chapter
def c00(c):
    mx, ax = 2550, 1150
    turn = c.wfind("Қалған")          # he notices the number
    sad = c.wfind("Ал")               # fully downcast
    close = head(ax, 1450, 1.0, 2.45, dy=-20)
    cam = cam_kf((0, close), (3.0, head(ax, 1450, 1.0, 2.2, dy=-20)), (6.0, (1850, 900, 1.2)), (turn - 0.3, (1700, 900, 1.25)),
                 (sad, head(ax, 1450, 1.0, 2.3, dy=-20)), (c.end, head(ax, 1450, 1.0, 2.7, dy=-20)))
    actors = [act("M", mx, 1450, 1.0, face=st([(0, "smile"), (sad, "sad")]), arms="down"),
              act("A", ax, 1450, 1.0, face=st([(0, "happy"), (turn, "surprised"), (sad, "sad")]),
                  arms=st([(0, "hips"), (turn, "down")]),
                  nod=[(0.6, 1.4), (2.2, 3.0)], hshake=[(sad + 0.6, sad + 2.0)])]
    c.shot(0, c.end, bg="kitchen_night", actors=actors, cam=cam, counter=True,
           post=[ov_fx("vig", sad - 0.5, 1e9, k=0.55),
                 ov_big("100", c.wfind("жүз"), c.wfind("жүз") + 1.6, y=300, size=200, col=(110, 220, 255))])
    c.sfx(turn, "record_scratch", 0.5)
    for k in range(int((c.end - sad) / 0.9)):
        c.sfx(sad + k * 0.9, "heart", 0.5)
    c.sfx(0, "water", 0.3)
    c.sfx(c.end - 0.6, "whoosh", 0.6)


def title_frame(tl):
    """«ЖҮЗ СӨЗ» title card (screen space)."""
    qrays = Image.new("RGB", (OW, OH), (250, 245, 235))
    d = ImageDraw.Draw(qrays)
    for i in range(18):
        a0 = tl * 0.15 + i * 2 * math.pi / 18
        a1 = a0 + math.pi / 18
        R = 2400
        d.polygon([(OW / 2, OH / 2), (OW / 2 + math.cos(a0) * R, OH / 2 + math.sin(a0) * R),
                   (OW / 2 + math.cos(a1) * R, OH / 2 + math.sin(a1) * R)], fill=(255, 236, 200))
    n = max(0, 100 - int(max(0, tl - 0.6) * 60)) if tl < 3.0 else 100
    k = min(1, tl / 0.4)
    E.text(d, OW / 2, 330, "ЕГЕР БІР КҮНДЕ ТЕК", 56 * k + 1, fill=(40, 40, 50), path=E.FB)
    E.draw_counter(qrays, OW / 2, 560, n if tl < 3.0 else 100, 260, tl)
    E.text(d, OW / 2, 800, "СӨЗ АЙТА АЛСАҢ ШЕ?", 64, fill=(40, 40, 50), path=E.FB)
    if tl > 3.2:
        u = min(1, (tl - 3.2) / 0.4)
        E.text(d, OW / 2, 940, "ЖҮЗ СӨЗ", 110 * (0.6 + 0.4 * u), fill=(225, 70, 70), stroke=10, sfill=(255, 255, 255), path=E.FB)
    E.logo(d)
    if tl < 0.5: qrays = E.blend(qrays, (255, 255, 255), 1 - tl / 0.5)
    if tl > TITLE_LEN - 0.5: qrays = E.blend(qrays, (0, 0, 0), (tl - (TITLE_LEN - 0.5)) / 0.5)
    return qrays


sfx("T", 0.1, "swoosh_up", 0.7)
sfx("T", 3.2, "boom", 0.7)


@chapter
def c01(c):
    P = c.pre
    # establishing: city at sunrise
    c.shot(0, 5, bg="courtyard", actors=[], cam=cam_kf((0, (1000, 700, 1.5)), (5, (2100, 760, 1.5))),
           post=[ov_fx("fadein", 0, 1.0, (0, 0, 0)), ov_tag("1-ТАРАУ · ОЯНУ"), ov_time("07:00")])
    # sleeping, alarm
    bedcam = cam_kf((5, (2250, 980, 1.5)), (P, (2300, 1030, 1.8)))
    lie = [act("A", 2430, 1090, 0.8, face="sleep", lying=True)]
    props = [dict(name="blanket", x=2640, y=1190), dict(name="clock", x=1760, y=lambda tl: 1080 + (6 * math.sin(tl * 60) if tl > 6 else 0))]
    c.shot(5, P + 1.0, bg="bedroom", actors=lie, props=props, cam=bedcam, counter=False)
    c.sfx(6, "alarm", 0.6)
    # wakes up and stretches
    c.shot(P + 1.0, P + 4.3, bg="bedroom", cam=cam_kf((P + 1, (1900, 900, 1.3)), (P + 4.3, (1800, 950, 1.4))),
           actors=[act("A", 1400, 1450, 1.0, face=st([(P + 1, "sleep"), (P + 2.6, "cool")]), arms=st([(P + 1, "up"), (P + 2.6, "down")]))],
           props=[dict(name="clock", x=1760, y=1080)], counter=False)
    # bathroom mirror: the number appears
    appear = c.w(0, 13)
    c.shot(P + 4.3, c.ls(2), bg="bathroom",
           actors=[act("A", 1536, 1450, 1.05, face=st([(0, "sleep"), (appear, "surprised")]),
                       arms=st([(0, "down"), (c.ls(1), "think")]))],
           cam=cam_kf((P + 4.3, (1536, 900, 1.3)), (appear, (1536, 760, 1.7)), (c.ls(2), (1536, 700, 2.0))),
           counter=True, counter_from=appear,
           post=[ov_fx("flash", appear, appear + 0.5, k=0.7)])
    c.sfx(appear, "sparkle", 0.8)
    # kitchen
    M = act("M", 2350, 1450, 1.0, face=st([(0, "smile"), (c.ls(3), "smile")]), arms=st([(0, "down"), (c.ls(3), "hips")]))
    G = act("G", 1450, 1600, 1.0, face="happy", pose="sit", arms=st([(0, "down"), (c.ls(4), "up")]))
    A_ = act("A", mv(600, 1050, c.ls(2) - 0.3, c.ls(2) + 1.0), 1450, 1.0, face="surprised", arms="point", walk=True)
    c.shot(c.ls(2), c.ls(3), bg="kitchen", actors=[M, G, A_],
           cam=cam_kf((c.ls(2), (1400, 900, 1.25)), (c.ls(3), (1300, 880, 1.35))), counter=True)
    c.shot(c.ls(3), c.ls(4), bg="kitchen", actors=[M, G, act("A", 1050, 1450, 1.0, face="surprised", arms="point")],
           cam=cam_kf((c.ls(3), head(2350, 1450, 1.0, 2.0)), (c.ls(4), head(2350, 1450, 1.0, 2.2))), counter=False)
    c.shot(c.ls(4), c.ls(5), bg="kitchen", actors=[M, G, act("A", 1050, 1450, 1.0, face="surprised", arms="down")],
           cam=cam_kf((c.ls(4), (1300, 1050, 1.8)), (c.ls(5), (1350, 1060, 2.0))), counter=True)
    c.shot(c.ls(5), c.end, bg="kitchen", actors=[M, G, act("A", 1050, 1450, 1.0, face="sad", arms="think")],
           cam=cam_kf((c.ls(5), head(1050, 1450, 1.0, 1.9)), (c.end, head(1050, 1450, 1.0, 2.4, dy=-60))), counter=True,
           post=[ov_fx("fadeout", c.end - 0.4, c.end, (0, 0, 0))])


@chapter
def c02(c):
    P = c.pre
    A_ = lambda face, arms, **kw: act("A", 1536, 1450, 1.05, face=face, arms=arms, **kw)
    c.shot(0, c.ls(1), bg="bathroom", actors=[A_("think", "think")],
           cam=cam_kf((0, (1536, 860, 1.2)), (c.ls(1), (1536, 800, 1.6))), counter=True,
           post=[ov_fx("fadein", 0, 0.5, (0, 0, 0)), ov_tag("2-ТАРАУ · ЕРЕЖЕЛЕР")])
    c.sfx(0.6, "click", 0.8)
    c.shot(c.ls(1), c.ls(2), bg="bathroom", actors=[A_("smile", "down")], cam=head(1536, 1450, 1.05, 2.4), counter=True,
           post=[ov_big("1-ТӘЖІРИБЕ: СЫБЫР", c.ls(1) - 0.2, c.ls(2) + 1.4, y=120, size=56, col=(255, 230, 120))])
    w_typed = c.wfind("Жазған")
    w_hum = c.wfind("ыңылдау")
    w_rule = c.wfind("Ереже")
    w_but = c.wfind("Бірақ")
    c.shot(c.ls(2), w_typed, bg="bathroom", actors=[A_("smile", "down")], cam=head(1536, 1450, 1.05, 2.0), counter=True,
           post=[ov_big("✓ САНАЛАДЫ", c.ls(2) + 0.2, w_typed, y=850, size=60, col=(120, 230, 140))])
    msgs = lambda tl: [("r", "көмек")] if tl > w_typed + 1.2 else []
    c.shot(w_typed, w_hum, bg="bathroom", actors=[A_("cool", "phone", phone=True)], cam=(1536, 900, 1.6), counter=True,
           post=[ov_phone("2-тәжірибе: жазу", msgs, ov_typing("көмек", w_typed + 0.4, w_typed + 1.1), w_typed, w_hum - 0.1, header=(250, 190, 40))])
    for k in range(5): c.sfx(w_typed + 0.45 + k * 0.14, "tap", 0.6)
    c.shot(w_hum, w_rule, bg="bathroom", actors=[A_("happy", st([(w_hum, "shrug"), (w_hum + 1.5, "wave")]))],
           cam=(1536, 880, 1.4), counter=True, screen_counter=True, parts=[("notes", 3, 10, (1000, 400, 2100, 1000))],
           post=[ov_big("3-ТӘЖІРИБЕ: ЫҢЫЛДАУ, ЫМ, КҮЛКІ", w_hum, w_rule, y=120, size=50, col=(255, 230, 120)),
                 ov_big("✗ САНАЛМАЙДЫ", w_hum + 1.0, w_rule, y=950, size=60, col=(255, 120, 120))])
    c.sfx(w_hum + 0.2, "hum", 0.5)
    c.shot(w_rule, w_but, bg="bathroom", actors=[A_("cool", "hips")], cam=(1536, 860, 1.15), counter=True, screen_counter=True,
           post=[ov_big("ЕРЕЖЕ: КҮНІНЕ 100 СӨЗ", w_rule, w_but + 0.3, y=160, size=78, col=(255, 255, 255),
                        sub="айтсаң да, жазсаң да, сыбырласаң да")])
    c.shot(w_but, c.end, bg="bathroom", actors=[A_("sad", "down")],
           cam=cam_kf((w_but, head(1536, 1450, 1.05, 2.0)), (c.end, head(1536, 1450, 1.05, 2.8, dy=-80))), counter=True,
           post=[ov_big("0 БОЛСА НЕ БОЛАДЫ?", c.wfind("нөлге"), c.end - 0.3, y=160, size=64, col=(255, 90, 90)),
                 ov_fx("vig", w_but, c.end, k=0.6), ov_fx("fadeout", c.end - 0.5, c.end, (0, 0, 0))],
           flicker=(c.le(2), c.end))
    c.sfx(c.le(2) + 0.3, "glitch", 0.6)


@chapter
def c03(c):
    P = c.pre
    M_ = lambda **kw: act("M", kw.pop("x", 2250), 1450, 1.0, **kw)
    A_ = act("A", 1050, 1640, 1.0, pose="sit", face=st([(0, "cool"), (c.ls(1), "smile"), (c.ls(1) + 3, "cool"), (c.le(2), "sad")]),
             arms="down", nod=[(c.ls(0) + 1.0, c.ls(0) + 2.0), (c.ls(0) + 4.0, c.ls(0) + 5.0)],
             hshake=[(c.wfind("басын"), c.wfind("басын") + 1.5)])
    G = act("G", 1650, 1600, 1.0, pose="sit", face="smile")
    c.shot(0, c.ls(0), bg="kitchen", actors=[M_(face="smile", arms="down"), A_, G],
           cam=cam_kf((0, (1500, 900, 1.15)), (c.ls(0), (1550, 920, 1.25))), counter=True,
           post=[ov_fx("fadein", 0, 0.6, (0, 0, 0)), ov_tag("3-ТАРАУ · ТАҢҒЫ АС")])
    c.sfx(1.0, "pour", 0.5)
    c.shot(c.ls(0), c.ls(1), bg="kitchen", actors=[M_(face="smile", arms="hips"), A_, G],
           cam=st([(c.ls(0), head(2250, 1450, 1.0, 1.9)), (c.ls(0) + 1.8, head(1050, 1640, 1.0, 2.0, sit=True)),
                   (c.ls(0) + 4.4, head(2250, 1450, 1.0, 2.0)), (c.ls(0) + 5.4, (1700, 950, 1.3))]), counter=True)
    sighs = c.wfind("Ал", 0)
    habit = c.wfind("Айбектің")
    photo_t = c.wfind("Есесіне")
    c.shot(c.ls(1), photo_t, bg="kitchen",
           actors=[M_(x=mv(2250, 1300, sighs, sighs + 1.6), face=st([(0, "smile"), (sighs, "sad")]), arms="down", walk=True), A_, G],
           cam=(lambda f1, f2: (lambda tl: f1(tl) if tl < sighs else f2(tl)))(
               cam_kf((c.ls(1), head(1050, 1640, 1.0, 2.1, sit=True)), (sighs, head(1050, 1640, 1.0, 2.3, sit=True))),
               cam_kf((sighs, (1600, 900, 1.25)), (habit, (1500, 900, 1.15)), (photo_t, (1300, 860, 1.3)))), counter=True,
           post=[ov_words(["«жарайды»", "«жақсы»", "«кейін»"], habit, photo_t)])
    c.shot(photo_t, c.le(2) + 1.0, bg="kitchen", actors=[],
           cam=cam_kf((photo_t, (1035, 880, 2.6)), (c.le(2) + 1.0, (1035, 880, 3.4))), counter=False,
           post=[ov_fx("sepia", photo_t, c.le(2) + 1.0, k=0.35)])
    c.shot(c.le(2) + 1.0, c.end, bg="kitchen", actors=[M_(x=1300, face="sad"), A_, G],
           cam=cam_kf((c.le(2) + 1.0, head(1050, 1640, 1.0, 2.0, sit=True)), (c.end, head(1050, 1640, 1.0, 2.4, sit=True, dy=-60))),
           counter=True, post=[ov_fx("fadeout", c.end - 0.4, c.end, (0, 0, 0))])


@chapter
def c04(c):
    P = c.pre
    O_ = act("O", 1560, 1470, 1.0, pose="sit", face=st([(0, "smile"), (c.w(0, 7), "think")]), arms="think")
    walk = mv(200, 1150, 0.5, P - 0.5)
    c.shot(0, P, bg="courtyard", actors=[O_, act("A", walk, 1500, 1.0, face="cool", walk=True)],
           cam=cam_kf((0, (900, 860, 1.25)), (P, (1350, 880, 1.25))), counter=True,
           post=[ov_fx("fadein", 0, 0.6, (0, 0, 0)), ov_tag("4-ТАРАУ · АУЛАДАҒЫ АТА"), ov_time("07:40")])
    c.sfx(0.5, "birds", 0.5)
    c.shot(P, c.w(0, 7), bg="courtyard", actors=[O_, act("A", 1150, 1500, 1.0, face="smile", arms=st([(P, "wave"), (P + 1.6, "down")]))],
           cam=(1380, 950, 1.6), counter=True)
    c.shot(c.w(0, 7), c.ls(1), bg="courtyard", actors=[O_, act("A", 1150, 1500, 1.0, face="surprised")],
           cam=cam_kf((c.w(0, 7), head(1560, 1470, 1.0, 2.0, sit=True)), (c.ls(1), head(1560, 1470, 1.0, 2.4, sit=True))), counter=False)
    c.shot(c.ls(1), c.le(1) + 1, bg="courtyard", actors=[O_, act("A", 1150, 1500, 1.0, face="think", arms="think")],
           cam=head(1150, 1500, 1.0, 2.2), counter=True)
    # walk to school along the shops
    c.shot(c.le(1) + 1, c.end, bg="street",
           actors=[act("A", mv(300, 2600, c.le(1) + 1, c.end), 1420, 0.9, face="cool", walk=True)],
           props=[dict(name="car", x=mv(3500, -600, c.le(1) + 1, c.end - 1), y=1560, scale=1.0)],
           cam=cam_kf((c.le(1) + 1, (900, 1000, 1.4)), (c.end, (2200, 1000, 1.4))), counter=True,
           post=[ov_fx("fadeout", c.end - 0.4, c.end, (0, 0, 0))])
    c.sfx(c.le(1) + 2.5, "car", 0.5)


@chapter
def c05(c):
    P = c.pre
    kids = [act("K1", mv(-200, 3300, 0, 9), 1450, 0.95, face="smile", walk=True),
            act("K2", mv(3300, -200, 1, 10), 1450, 0.95, face="happy", walk=True)]
    c.shot(0, P, bg="corridor", actors=kids + [act("A", mv(400, 1250, 3, P - 1), 1450, 1.0, face="cool", walk=True),
                                              act("D", mv(2900, 1900, 4, P - 0.5), 1450, 1.0, face="happy", walk=True)],
           cam=cam_kf((0, (1536, 860, 1.0)), (P, (1580, 900, 1.25))), counter=True,
           post=[ov_fx("fadein", 0, 0.6, (0, 0, 0)), ov_tag("5-ТАРАУ · ҰЛЫ ДАУ"), ov_time("08:25")])
    c.sfx(0.3, "bell", 0.6); c.sfx(1.5, "crowd", 0.5)
    AX, DX = 1250, 1900
    two = (1580, 900, 1.35)
    D_ = lambda face, arms: act("D", DX, 1450, 1.0, face=face, arms=arms)
    A_ = lambda face, arms, **kw: act("A", AX, 1450, 1.0, face=face, arms=arms, **kw)
    c.shot(P, c.ls(1), bg="corridor", actors=[A_("cool", "down"), D_("happy", "point")], cam=two, counter=True)
    c.shot(c.ls(1), c.ls(2), bg="corridor", actors=[A_("surprised", "shrug"), D_("smile", "down")],
           cam=head(AX, 1450, 1.0, 1.9), counter=True)
    c.shot(c.ls(2), c.ls(3), bg="corridor", actors=[A_("cool", "down"), D_("cool", "hips")], cam=head(DX, 1450, 1.0, 1.9), counter=False)
    c.shot(c.ls(3), c.ls(4), bg="corridor", actors=[A_("surprised", "point"), D_("cool", "hips")],
           cam=cam_kf((c.ls(3), head(AX, 1450, 1.0, 1.7)), (c.ls(4), head(AX, 1450, 1.0, 2.0))), counter=True)
    c.shot(c.ls(4), c.ls(5), bg="corridor", actors=[A_("cool", "hips"), D_("smile", "shrug")], cam=two, counter=True)
    c.shot(c.ls(5), c.ls(6), bg="corridor", actors=[A_("happy", st([(c.ls(5), "point"), (c.ls(5) + 4.5, "up")])), D_("surprised", "down")],
           cam=cam_kf((c.ls(5), (1580, 900, 1.3)), (c.ls(6), head(AX, 1450, 1.0, 1.8))), counter=True, shake=st([(c.ls(5) + 4.5, 4)], 0))
    # "Ой." freeze
    c.shot(c.ls(6), c.ls(7), bg="corridor", actors=[A_("surprised", "down"), D_("smile", "down")],
           cam=cam_kf((c.ls(6), head(AX, 1450, 1.0, 2.0)), (c.ls(7), head(AX, 1450, 1.0, 3.0, dy=-180))), counter=True,
           post=[ov_fx("flash", c.ls(6), c.ls(6) + 0.4, k=0.6), ov_fx("vig", c.ls(6), c.ls(7), k=0.7)])
    c.sfx(c.ls(6), "record_scratch", 0.7)
    c.shot(c.ls(7), c.end, bg="corridor", actors=kids + [A_("sad", "down"), D_("smile", "down")],
           cam=cam_kf((c.ls(7), head(AX, 1450, 1.0, 2.4)), (c.end, (1500, 880, 1.3))), counter=True,
           post=[ov_big("38 СӨЗ", c.ls(7), c.ls(7) + 2.2, y=150, size=110, col=(255, 200, 70)),
                 ov_fx("desat", c.ls(7), c.end, k=0.45), ov_fx("fadeout", c.end - 0.4, c.end, (0, 0, 0))])


@chapter
def c06(c):
    P = c.pre
    T_ = act("T", 620, 1450, 1.0, face=st([(0, "smile"), (c.ls(3), "think")]), arms=st([(0, "down"), (c.ls(0), "point"), (c.ls(0) + 2.5, "down")]))
    kids = [act("K1", 1160, 1660, 0.95, pose="sit", face=st([(0, "smile"), (c.wfind("Сынып"), "happy")])),
            act("K2", 2020 + 330 - 120, 1660, 0.95, pose="sit", face=st([(0, "smile"), (c.wfind("Сынып"), "happy")])),
            act("D", 2880, 1660, 0.95, pose="sit", face=st([(0, "smile"), (c.ls(2), "sad")]))]
    A_sit = act("A", 1930, 1660, 0.95, pose="sit", face="cool")
    c.shot(0, c.ls(0), bg="classroom", actors=[T_, A_sit] + kids, cam=WIDE, counter=True,
           post=[ov_fx("fadein", 0, 0.6, (0, 0, 0)), ov_tag("6-ТАРАУ · ТАҚТА АЛДЫНДА"), ov_time("09:10")])
    c.shot(c.ls(0), c.ls(1), bg="classroom", actors=[T_, A_sit] + kids, cam=head(620, 1450, 1.0, 1.9), counter=False)
    walk = mv(1930, 1350, c.ls(1), c.ls(1) + 2.2)
    A_walk = act("A", walk, 1450, 1.0, face="sad", walk=True)
    c.shot(c.ls(1), c.ls(2), bg="classroom", actors=[T_, A_walk] + kids,
           cam=cam_kf((c.ls(1), (1500, 860, 1.25)), (c.ls(2), (1400, 800, 1.35))), counter=True,
           post=[ov_big("16 ЖОЛ · 100+ СӨЗ", c.ls(1) + 0.4, c.ls(2), y=180, size=60, col=(255, 200, 70))])
    A_st = act("A", 1350, 1450, 1.0, face="sad", arms="down")
    c.shot(c.ls(2), c.ls(3), bg="classroom", actors=[T_, A_st] + kids, cam=head(1350, 1450, 1.0, 2.1), counter=True)
    c.shot(c.ls(3), c.ls(4), bg="classroom", actors=[T_, A_st] + kids, cam=(900, 880, 1.5), counter=True,
           post=[ov_big("2", c.wfind("Екі.") , c.ls(4) + 1.0, y=420, size=300, col=(235, 50, 50))])
    c.sfx(c.wfind("Екі."), "stamp", 0.8)
    laugh = c.wfind("Сынып")
    dias_t = c.wfind("Диас")
    c.shot(c.ls(4), dias_t, bg="classroom", actors=[T_, A_st] + kids, cam=WIDE, counter=True,
           post=[ov_big("ХА-ХА-ХА!", laugh, dias_t, y=300, size=90, col=(255, 220, 90))], shake=st([(laugh, 3), (dias_t - 0.5, 0)], 0))
    c.sfx(laugh, "laugh", 0.6)
    c.shot(dias_t, c.wfind("Үндемеудің"), bg="classroom", actors=[T_, A_st] + kids, cam=head(2880, 1660, 0.95, 2.2, sit=True), counter=False)
    c.shot(c.wfind("Үндемеудің"), c.end, bg="classroom", actors=[T_, A_st] + kids,
           cam=cam_kf((c.wfind("Үндемеудің"), head(1350, 1450, 1.0, 2.0)), (c.end, head(1350, 1450, 1.0, 2.6, dy=-60))), counter=True,
           post=[ov_fx("vig", 0, 1e9, k=0.3), ov_fx("fadeout", c.end - 0.4, c.end, (0, 0, 0))])


@chapter
def c07(c):
    P = c.pre
    D_ = act("D", 1450, 1390, 1.0, pose="sit", face="sad", lean=st([(c.ls(5), 1)], 0))
    leaves = [("leaves", 7, 30, (0, 0, WW, WH))]
    c.shot(0, c.ls(1), bg="backyard", actors=[D_, act("A", mv(2900, 1900, 2.0, P), 1530, 1.0, face="sad", walk=True)],
           cam=cam_kf((0, WIDE), (c.ls(1), (1600, 1000, 1.4))), counter=True, parts=leaves,
           post=[ov_fx("fadein", 0, 0.8, (0, 0, 0)), ov_tag("7-ТАРАУ · ТЫҢДАУ"), ov_time("11:30")])
    c.sfx(0.4, "wind", 0.5)
    A_sit = act("A", 1720, 1390, 1.0, pose="sit", face="think")
    c.shot(c.ls(1), c.ls(2), bg="backyard", actors=[D_, act("A", st([(c.ls(1), 1900), (c.ls(1) + 1.6, 1720)]), st([(c.ls(1), 1530), (c.ls(1) + 1.6, 1390)]), 1.0,
                                                                   pose=st([(c.ls(1), "stand"), (c.ls(1) + 1.6, "sit")]), face="sad")],
           cam=cam_kf((c.ls(1), (1600, 1000, 1.4)), (c.ls(2), (1590, 980, 1.6))), counter=True, parts=leaves)
    c.shot(c.ls(2), c.ls(3), bg="backyard", actors=[D_, A_sit], cam=cam_kf((c.ls(2), head(1450, 1390, 1.0, 2.2, sit=True)), (c.ls(3), head(1450, 1390, 1.0, 2.6, sit=True))),
           counter=False, parts=leaves)
    c.shot(c.ls(3), c.ls(4), bg="backyard", actors=[D_, A_sit], cam=head(1720, 1390, 1.0, 2.2, sit=True), counter=True,
           post=[ov_words(["«Бәрі жақсы болады»", "«Уайымдама»", "«Менде де болған»"], c.ls(3), c.ls(4), cross=True, y=230)])
    c.shot(c.ls(4), c.ls(5), bg="backyard", actors=[D_, act("A", 1720, 1390, 1.0, pose="sit", face="smile")],
           cam=head(1720, 1390, 1.0, 2.6, sit=True), counter=True)
    c.shot(c.ls(5), c.end, bg="backyard", actors=[act("D", 1560, 1390, 1.0, pose="sit", face="sad", tremble=2), act("A", 1720, 1390, 1.0, pose="sit", face="smile")],
           cam=cam_kf((c.ls(5), (1640, 1000, 1.8)), (c.end, WIDE)), counter=True, parts=leaves,
           post=[ov_fx("fadeout", c.end - 0.6, c.end, (0, 0, 0))])


@chapter
def c08(c):
    P = c.pre
    c.shot(0, c.ls(1), bg="street", actors=[act("A", mv(200, 1500, 0, c.ls(1)), 1420, 0.9, face="cool", walk=True),
                                          act("X", 2050, 1420, 0.9, face="smile")],
           cam=cam_kf((0, (1000, 1000, 1.3)), (c.ls(1), (1750, 980, 1.4))), counter=True,
           post=[ov_fx("fadein", 0, 0.6, (0, 0, 0)), ov_tag("8-ТАРАУ · ҰСАҚ ШЫҒЫНДАР"), ov_time("14:15")])
    A_ = lambda face, arms, **kw: act("A", 1550, 1420, 0.9, face=face, arms=arms, **kw)
    X_ = act("X", 2050, 1420, 0.9, face="smile")
    c.shot(c.ls(1), c.ls(2), bg="street", actors=[A_("cool", "down"), X_], cam=head(2050, 1420, 0.9, 2.2), counter=False)
    c.shot(c.ls(2), c.ls(3), bg="street", actors=[A_(st([(0, "cool"), (c.ls(2) + 0.5, "sad")]), st([(0, "down"), (c.ls(2) + 0.5, "think")])), X_],
           cam=head(1550, 1420, 0.9, 2.2), counter=True)
    c.sfx(c.ls(2) - 0.6, "ring", 0.45)
    c.shot(c.ls(3), c.ls(4), bg="street", actors=[A_("cool", "phone", phone=True)], cam=head(1550, 1420, 0.9, 1.9), counter=True)
    c.shot(c.ls(4), c.ls(5), bg="street", actors=[A_("cool", "phone", phone=True)], cam=head(1550, 1420, 0.9, 1.9), counter=True,
           post=[lambda img, tl, d: E.call_screen(img, tl, "БАНК", "+7 700 *** ** **")])
    c.shot(c.ls(5), c.ls(6), bg="street", actors=[A_("sad", "phone", phone=True)], cam=head(1550, 1420, 0.9, 2.3), counter=True)
    # phone: mum's message, reply
    mum = lambda tl: [("l", "Айгерімді 17:00-де алып келуді ұмытпа")] + ([("r", "Жарайды")] if tl > c.ls(7) + 0.2 else [])
    c.shot(c.ls(6), c.ls(8), bg="street", actors=[A_("cool", "phone", phone=True)], cam=(1550, 900, 1.6), counter=False, screen_counter=True,
           post=[ov_phone("Мама ❤", mum, ov_typing("Жарайды", c.ls(7) - 0.4, c.ls(7)), c.ls(6), c.ls(8) + 0.05)])
    c.sfx(c.ls(6) + 0.2, "ping", 0.6)
    chat_full = CH["08"][9][1].strip("«»")
    t9, e9 = c.ls(9), c.le(9)
    chat = lambda tl: [("l", "Ерлан: [стикер] Ерлан ағай"), ("l", "Әлия: ахахах")] + ([("r", chat_full)] if tl > e9 + 0.3 else [])
    c.shot(c.ls(8), c.ls(10) + 3.0, bg="street", actors=[A_("happy", "phone", phone=True)], cam=(1550, 900, 1.6), counter=False, screen_counter=True,
           post=[ov_phone("7-Б сынып", chat, lambda tl: "" if tl > e9 + 0.3 else ov_typing(chat_full, t9, e9)(tl), c.ls(8), c.ls(10) + 3.0)])
    for k in range(17): c.sfx(t9 + k * (e9 - t9) / 17, "tap", 0.5)
    c.sfx(e9 + 0.3, "send", 0.7)
    c.shot(c.ls(10) + 3.0, c.ls(11), bg="street", actors=[A_("surprised", "down")],
           cam=cam_kf((c.ls(10) + 3.0, head(1550, 1420, 0.9, 2.0)), (c.ls(11), head(1550, 1420, 0.9, 2.6, dy=-120))), counter=True,
           post=[ov_fx("vig", 0, 1e9, k=0.5)])
    # bullies at the playground
    B = [act("B1", 2200, 1450, 1.0, face="smile", arms="hips"), act("B2", 2550, 1450, 1.0, face="happy", arms="point")]
    c.shot(c.ls(11), c.ls(12), bg="playground", actors=B + [act("A", 1300, 1450, 0.95, face="cool")],
           cam=cam_kf((c.ls(11), (2300, 900, 1.6)), (c.ls(12), (2100, 900, 1.5))), counter=False)
    c.shot(c.ls(12), c.end, bg="playground", actors=B + [act("A", mv(1300, 3300, c.ls(12), c.end), 1450, 0.95, face="cool", walk=True)],
           cam=cam_kf((c.ls(12), (1700, 900, 1.3)), (c.end, (2400, 900, 1.3))), counter=True,
           post=[ov_fx("fadeout", c.end - 0.5, c.end, (0, 0, 0))])


@chapter
def c09(c):
    P = c.pre
    O_ = lambda face="sad", arms="think": act("O", 1500, 1470, 1.0, pose="sit", face=face, arms=arms)
    A_ = lambda face="sad", arms="down": act("A", 1840, 1470, 1.0, pose="sit", face=face, arms=arms)
    c.shot(0, c.ls(0), bg="courtyard_eve", actors=[O_("smile"), act("A", st([(0, -300)], -300), 1500, 1.0)],
           cam=cam_kf((0, (2300, 800, 1.3)), (P - 3, (1700, 900, 1.3))), counter=False,
           post=[ov_fx("fadein", 0, 1.0, (0, 0, 0)), ov_tag("9-ТАРАУ · АТАНЫҢ ҚҰПИЯСЫ"), ov_time("16:20")])
    c.shot(P - 3, c.ls(0), bg="courtyard_eve", actors=[O_("smile"), act("A", mv(2700, 1840, P - 3, P - 0.6), st([(0, 1500), (P - 0.6, 1470)]), 1.0,
                                                                             pose=st([(0, "stand"), (P - 0.6, "sit")]), face="sad", walk=True)],
           cam=(1680, 960, 1.45), counter=True)
    c.shot(c.ls(0), c.ls(1), bg="courtyard_eve", actors=[O_("think"), A_()], cam=head(1500, 1470, 1.0, 2.2, sit=True), counter=False)
    c.shot(c.ls(1), c.ls(2), bg="courtyard_eve", actors=[O_("think"), A_("surprised")], cam=head(1840, 1470, 1.0, 2.2, sit=True), counter=True)
    # story + flashback
    fb0 = c.wfind("Сол", 0); fb1 = c.wfind("ойладым")
    c.shot(c.ls(2), fb0, bg="courtyard_eve", actors=[O_("smile"), A_("think")], cam=(1680, 960, 1.6), counter=True)
    FB = [act("YA", 1300, 1480, 0.95, face=st([(fb0, "cool"), (fb0 + 3, "sad")]), arms=st([(fb0, "point"), (fb0 + 3, "down")])),
          act("AF", 1900, 1480, 1.0, face="sad", arms="down")]
    c.shot(fb0, c.ls(3), bg="courtyard", actors=FB, cam=cam_kf((fb0, (1600, 950, 1.4)), (c.ls(3), (1500, 900, 1.6))), counter=False,
           post=[ov_fx("sepia", 0, 1e9, k=1.0), ov_fx("vig", 0, 1e9, k=0.7, col=(40, 25, 10)),
                 ov_big("ЕЛУ ЖЫЛ БҰРЫН", fb0 + 0.1, fb0 + 2.6, y=120, size=56, col=(255, 235, 200)),
                 ov_big("7", c.wfind("жеті"), fb1, y=260, size=180, col=(255, 90, 90))])
    c.shot(c.ls(3), c.ls(4), bg="courtyard_eve", actors=[O_("sad"), A_("think")], cam=head(1840, 1470, 1.0, 2.2, sit=True), counter=True)
    died = c.wfind("қыста")
    c.shot(c.ls(4), c.ls(5), bg="courtyard_eve", actors=[O_("sad", "down"), A_("sad")],
           cam=cam_kf((c.ls(4), head(1500, 1470, 1.0, 2.0, sit=True)), (c.ls(5), head(1500, 1470, 1.0, 2.6, sit=True))), counter=False,
           parts=st([(died, [("snow", 9, 60, (0, 0, WW, WH))])], []), post=[ov_fx("desat", died, c.ls(5), k=0.5)])
    c.shot(c.ls(5), c.ls(6), bg="courtyard_eve", actors=[O_("smile", "down"), A_("surprised", "down")],
           props=[dict(name="bird", x=mv(1600, 1950, c.ls(5), c.ls(5) + 2.0), y=1230, scale=0.8)],
           cam=cam_kf((c.ls(5), (1720, 1150, 2.0)), (c.ls(6), (1900, 1180, 2.6))), counter=False)
    c.shot(c.ls(6), c.end, bg="courtyard_eve", actors=[O_("smile", "down"), A_("sad", "down")],
           props=[dict(name="bird", x=1950, y=1230, scale=0.8)],
           cam=cam_kf((c.ls(6), head(1500, 1470, 1.0, 2.2, sit=True)), (c.le(6) + 1.0, (1680, 980, 1.5)), (c.end, (1800, 700, 1.0))), counter=True,
           post=[ov_fx("fadeout", c.end - 0.6, c.end, (0, 0, 0))])
    for k in range(5): c.sfx(c.le(6) + 3 + k * 1.1, "chime", 0.45)


@chapter
def c10(c):
    P = c.pre
    c.shot(0, c.ls(0), bg="kinder_road", actors=[act("A", 1100, 1260, 1.0, face="cool"),
                                               act("G", mv(2200, 1400, 2.5, P - 1), 1260, 1.0, face="happy", arms="up", walk=True)],
           cam=cam_kf((0, (1800, 800, 1.2)), (P, (1300, 900, 1.5))), counter=True,
           post=[ov_fx("fadein", 0, 0.8, (0, 0, 0)), ov_tag("10-ТАРАУ · ЕКІ СӨЗ"), ov_time("17:00")])
    c.sfx(2.6, "kids", 0.5)
    G_talk = act("G", 1400, 1260, 1.0, face="happy", arms=st([(0, "up"), (c.ls(0) + 2.5, "down")]))
    c.shot(c.ls(0), c.ls(1), bg="kinder_road", actors=[act("A", 1100, 1260, 1.0, face="smile"), G_talk],
           cam=cam_kf((c.ls(0), head(1400, 1260, 0.66, 2.6)), (c.ls(1), (1250, 1000, 2.0))), counter=True)
    c.shot(c.ls(1), c.ls(2), bg="kinder_road", actors=[act("A", 1150, 1260, 1.0, face="happy", arms="bags"), act("G", 1330, 1262, 1.0, face="happy")],
           cam=(1240, 880, 2.0), counter=True)
    run_t = c.wfind("Сосын")
    think = c.wfind("Бұл")
    ballx = lambda tl: (1700 + (tl - c.ls(2)) * 260 if tl < run_t else 1700 + (run_t - c.ls(2)) * 260 + (tl - run_t) * 380)
    bally = lambda tl: (1230 - abs(math.sin((tl - c.ls(2)) * 4)) * 120 if tl < run_t else min(1640, 1230 + (tl - run_t) * 300))
    G_run = act("G", lambda tl: min(ballx(tl) - 150, 2750), lambda tl: 1262 if tl < run_t + 0.4 else min(1560, 1262 + (tl - run_t - 0.4) * 230),
                1.0, face="happy", arms="up", walk=True)
    c.shot(c.ls(2), think, bg="kinder_road", actors=[act("A", 1150, 1260, 1.0, face="smile"), G_run],
           props=[dict(name="ball", x=ballx, y=bally)],
           cam=cam_kf((c.ls(2), (1500, 1000, 1.4)), (think, (2000, 1100, 1.3))), counter=True)
    c.shot(think, c.ls(3), bg="kinder_road", actors=[act("A", 1150, 1260, 1.0, face="surprised", arms="point"), G_run],
           props=[dict(name="ball", x=ballx, y=bally), dict(name="car", x=mv(-500, -150, think, c.ls(3)), y=1560, scale=1.2)],
           cam=cam_kf((think, (1600, 1150, 1.4)), (c.ls(3), head(1150, 1260, 1.0, 2.4))), counter=True,
           post=[ov_fx("vig", think, c.ls(3), k=0.8, col=(120, 0, 0))])
    for k in range(5): c.sfx(think + k * 0.55, "heart", 0.8)
    c.sfx(think + 0.8, "horn", 0.6)
    # the shout
    c.shot(c.ls(3), c.ls(4), bg="kinder_road", actors=[act("A", 1150, 1260, 1.0, face="surprised", arms="up")],
           cam=head(1150, 1260, 1.0, 2.6), counter=True, shake=st([(c.ls(3), 8)], 0),
           post=[ov_fx("flash", c.ls(3) + 0.3, c.ls(3) + 0.9, k=0.8)])
    car_x = mv(-600, 3600, c.ls(4), c.ls(4) + 1.6)
    stop_x = 2400
    c.shot(c.ls(4), c.wfind("Айбек"), bg="kinder_road", actors=[act("A", mv(1150, 2250, c.ls(4) + 1.4, c.ls(4) + 2.6), 1260, 1.0, face="surprised", walk=True),
                                                         act("G", stop_x, 1330, 1.0, face="surprised", arms="down")],
           props=[dict(name="car", x=car_x, y=1600, scale=1.25)],
           cam=cam_kf((c.ls(4), (2000, 1150, 1.4)), (c.wfind("Айбек"), (2300, 1050, 1.6))), counter=True)
    c.sfx(c.ls(4) - 0.1, "skid", 0.7); c.sfx(c.ls(4) + 0.4, "pop", 0.6)
    hug = [act("G", 2400, 1330, 1.0, face="sad", tremble=3), act("A", 2280, 1300, 1.0, face="sad", arms="bags", tremble=3)]
    c.shot(c.wfind("Айбек"), c.end, bg="kinder_road", actors=hug,
           cam=cam_kf((c.wfind("Айбек"), (2330, 1020, 2.2)), (c.le(4), (2330, 1000, 2.4)), (c.end, (2000, 900, 1.2))), counter=True,
           post=[ov_fx("fadeout", c.end - 0.6, c.end, (0, 0, 0))])


@chapter
def c11(c):
    P = c.pre
    M_ = act("M", mv(2300, 3400, c.wfind("бетін"), c.wfind("бетін") + 2.2), 1450, 1.0, face=st([(0, "sad")]), arms=st([(0, "phone"), (c.ls(0), "hips"), (c.wfind("бетін"), "think")]),
             phone=st([(0, True), (c.ls(0), False)]), walk=True)
    A_ = act("A", mv(300, 1150, 1.5, 4.5), 1450, 1.0, face="sad", walk=True,
             hshake=[(c.wfind("бөтен") + 0.4, c.wfind("бөтен") + 1.9)], nod=[(c.ls(1) + 0.5, c.ls(1) + 2.0)])
    G = act("G", mv(150, 800, 1.7, 4.8), 1450, 1.0, face="smile", walk=True)
    c.shot(0, c.ls(0), bg="kitchen", actors=[M_, A_, G], cam=cam_kf((0, (1500, 900, 1.15)), (c.ls(0), (1700, 880, 1.25))), counter=True,
           post=[ov_fx("fadein", 0, 0.6, (0, 0, 0)), ov_tag("11-ТАРАУ · ҮНСІЗ ҰРЫС"), ov_time("18:30")])
    c.sfx(1.0, "door", 0.7)
    c.shot(c.ls(0), c.ls(1), bg="kitchen", actors=[M_, A_, G],
           cam=st([(c.ls(0), head(2300, 1450, 1.0, 2.0)), (c.ls(0) + 3.2, (1700, 900, 1.35))]), counter=True)
    c.shot(c.ls(1), c.end, bg="kitchen", actors=[M_, A_],
           cam=cam_kf((c.ls(1), head(1150, 1450, 1.0, 2.0)), (c.end, head(1150, 1450, 1.0, 2.8, dy=-100))), counter=True,
           post=[ov_fx("vig", 0, 1e9, k=0.45), ov_fx("fadeout", c.end - 0.5, c.end, (0, 0, 0))])


@chapter
def c12(c):
    P = c.pre
    c.shot(0, c.ls(1), bg="bedroom_night", actors=[act("A", 1500, 1450, 1.0, face="sad", arms=st([(0, "down"), (3.5, "phone")]), phone=st([(0, False), (3.5, True)]))],
           cam=cam_kf((0, (1200, 860, 1.2)), (c.ls(1), head(1500, 1450, 1.0, 1.7))), counter=True,
           post=[ov_fx("fadein", 0, 0.8, (0, 0, 0)), ov_tag("12-ТАРАУ · 21:00"), ov_time("21:00"),
                 lambda img, tl, d: E.call_screen(img, tl, "Папа", "бейнеқоңырау…") if 1.2 < tl < 3.6 else img])
    c.sfx(1.2, "ring", 0.6); c.sfx(2.6, "ring", 0.6)

    def call_ui(img, tl, d):
        d.rounded_rectangle([OW - 330, 40, OW - 40, 240], radius=20, outline=(255, 255, 255), width=4, fill=(40, 50, 70))
        E.text(d, OW - 185, 140, "Айбек", 30, path=E.FB)
        d.ellipse([OW - 70, 50, OW - 50, 70], fill=(230, 60, 60))
        E.pill(d, 40, 112, "● Папа · Атырау", 28, (30, 30, 40))
        return img
    P_ = lambda face, arms: act("P", 1550, 1450, 1.05, face=face, arms=arms)
    c.shot(c.ls(1), c.ls(2), bg="wagon", actors=[P_("happy", "wave")], cam=(1550, 900, 1.5), counter=False, post=[call_ui])
    c.shot(c.ls(2), c.ls(3), bg="bedroom_night", actors=[act("A", 1500, 1450, 1.0, face="think", arms="phone", phone=True)],
           cam=head(1500, 1450, 1.0, 2.1), counter=True,
           post=[ov_words(["«Жақсы, пап»"], c.wfind("жауап:"), c.ls(3), cross=True, y=230)])
    c.shot(c.ls(3), c.ls(4), bg="bedroom_night", actors=[act("A", 1500, 1450, 1.0, face="sad", arms="phone", phone=True)],
           cam=cam_kf((c.ls(3), head(1500, 1450, 1.0, 2.2)), (c.ls(4), head(1500, 1450, 1.0, 2.7))), counter=True)
    c.shot(c.ls(4), c.ls(5), bg="wagon", actors=[P_(st([(0, "surprised"), (c.ls(4) + 1.8, "sad")]), st([(0, "down"), (c.ls(4) + 2.2, "think")]))],
           cam=cam_kf((c.ls(4), (1550, 900, 1.6)), (c.ls(5), head(1550, 1450, 1.05, 2.2))), counter=False, post=[call_ui])
    c.shot(c.ls(5), c.le(5) + 1.5, bg="wagon", actors=[P_("smile", st([(0, "down"), (c.le(5) - 1.5, "wave")]))],
           cam=head(1550, 1450, 1.05, 2.0), counter=False, post=[call_ui])
    c.shot(c.le(5) + 1.5, c.end, bg="bedroom_night", actors=[act("A", 1500, 1450, 1.0, face="smile", arms="down")],
           cam=cam_kf((c.le(5) + 1.5, (1500, 900, 1.6)), (c.end, head(1500, 1450, 1.0, 2.3, dy=-80))), counter=True,
           post=[ov_big("Қоңырау аяқталды", c.le(5) + 1.5, c.le(5) + 3.0, y=980, size=40),
                 ov_fx("fadeout", c.end - 0.5, c.end, (0, 0, 0))])
    c.sfx(c.le(5) + 1.5, "hangup", 0.6)


@chapter
def c13(c):
    P = c.pre
    mx = 2550
    hug_t = c.wfind("құшақтады.")
    A_walk = act("A", mv(1150, mx - 230, c.ls(0) + 5.5, hug_t - 0.3), 1450, 1.0, face="sad", walk=True)
    M_ = act("M", mx, 1450, 1.0, face=st([(0, "sad"), (c.ls(2), "sad")]), arms="down")
    c.shot(0, hug_t, bg="kitchen_night", actors=[M_, A_walk],
           cam=cam_kf((0, (1150, 900, 1.9)), (c.ls(0) + 4, WIDE), (hug_t, (mx - 150, 900, 1.5))), counter=True,
           post=[ov_fx("fadein", 0, 0.8, (0, 0, 0)), ov_fx("vig", 0, 1e9, k=0.5)])
    c.sfx(0, "water", 0.35)
    hug = [M_, act("A", mx - 230, 1450, 1.0, face=st([(0, "sad"), (c.ls(1), "smile")]), arms="bags")]
    zero = c.le(1)
    c.shot(hug_t, c.ls(2), bg="kitchen_night", actors=hug, cam=cam_kf((hug_t, (mx - 150, 900, 1.5)), (c.ls(2), (mx - 120, 880, 1.75))),
           counter=True, burst=zero)
    c.sfx(zero + 0.1, "sparkle", 1.0)
    c.shot(c.ls(2), c.ls(3), bg="kitchen_night", actors=[act("M", mx, 1450, 1.0, face="happy"), act("A", mx - 200, 1450, 1.0, face="happy", arms="bags")],
           cam=(mx - 100, 880, 1.75), counter=True, burst=zero,
           parts=[("stars", 4, 14, (mx - 600, 400, mx + 400, 1200))])
    c.shot(c.ls(3), c.end, bg="kitchen_night", actors=[act("M", mx, 1450, 1.0, face="happy"), act("A", mx - 200, 1450, 1.0, face="happy", arms="bags")],
           cam=cam_kf((c.ls(3), (mx - 100, 880, 1.75)), (c.le(3) + 1, (1900, 860, 1.3)), (c.end, (1140, 600, 2.2))), counter=False,
           post=[ov_fx("fadeout", c.end - 1.5, c.end, (0, 0, 0))])


def end_card(t0, cta, t_end):
    def f(img, tl, d):
        if tl < t0 + 0.3: return img
        a = min(1, (tl - t0 - 0.3) / 0.4)
        img = Image.new("RGB", (OW, OH), (12, 12, 16))
        d = ImageDraw.Draw(img)
        E.text(d, OW / 2, 380 if tl < cta else 220, "Бүгін айт.", 130 * (0.8 + 0.2 * a), fill=(255, 255, 255), path=E.FB)
        if tl > cta:
            u = min(1, (tl - cta) / 0.4)
            E.text(d, OW / 2, 470, "Соңғы 4 сөзіңді кімге арнар едің?", 60 * u + 1, fill=(255, 200, 70), path=E.FB)
            E.text(d, OW / 2, 580, "Комментке жаз!", 56 * u + 1, fill=(255, 255, 255), path=E.FX)
            if tl > cta + 3.5:
                E.pill(d, OW / 2, 760, "ҚиялLab-қа жазыл", 52, (225, 70, 70), anchor_left=False)
        E.logo(d)
        if tl > t_end - 1.0: img = E.blend(img, (0, 0, 0), (tl - (t_end - 1.0)))
        return img
    return f


@chapter
def c14(c):
    P = c.pre
    c.shot(0, 4.5, bg="courtyard", actors=[], cam=cam_kf((0, (2000, 700, 1.4)), (4.5, (1200, 760, 1.4))),
           post=[ov_fx("fadein", 0, 1.2, (0, 0, 0)), ov_tag("ФИНАЛ"), ov_time("07:00")])
    c.sfx(0.5, "birds", 0.5)
    c.shot(4.5, P + 3.2, bg="bathroom", actors=[act("A", 1536, 1450, 1.05, face=st([(0, "sleep"), (P + 0.6, "surprised"), (P + 2.0, "happy")]))],
           cam=cam_kf((4.5, (1536, 900, 1.3)), (P + 3.2, head(1536, 1450, 1.05, 2.0))), counter=False,
           post=[ov_big("?", P + 0.4, P + 2.0, y=220, size=160, col=(110, 220, 255))])
    c.sfx(4.6, "alarm", 0.3)
    msg = lambda tl: [("l", "Мен де сені сағындым, ұлым ❤")]
    ata_t = c.wfind("аулада")
    c.shot(P + 3.2, ata_t, bg="bathroom", actors=[act("A", 1536, 1450, 1.05, face="happy", arms="phone", phone=True)], cam=(1536, 900, 1.6),
           post=[ov_phone("Папа", msg, None, P + 3.2, ata_t)])
    c.sfx(P + 3.4, "ping", 0.6)
    O_ = act("O", 1500, 1470, 1.0, pose="sit", face="smile", arms="down")
    c.shot(ata_t, c.ls(1), bg="courtyard", actors=[O_, act("A", mv(2700, 1840, ata_t, c.ls(1)), st([(0, 1500), (c.ls(1) - 0.1, 1470)]), 1.0,
                                                       pose=st([(0, "stand"), (c.ls(1) - 0.1, "sit")]), face="happy", walk=True)],
           cam=(1680, 960, 1.4))
    A_s = act("A", 1840, 1470, 1.0, pose="sit", face=st([(0, "smile"), (c.ls(2), "cool")]))
    c.shot(c.ls(1), c.ls(2), bg="courtyard", actors=[O_, A_s], cam=head(1500, 1470, 1.0, 2.1, sit=True))
    c.shot(c.ls(2), c.ls(3), bg="courtyard", actors=[O_, A_s], cam=head(1840, 1470, 1.0, 2.2, sit=True))
    today = c.wfind("Бүгін")
    cta = c.wfind("Егер", 0)
    c.shot(c.ls(3), today, bg="courtyard", actors=[O_, A_s], cam=cam_kf((c.ls(3), (1680, 960, 1.5)), (today, (1600, 500, 1.0))))
    c.shot(today, c.end, bg="courtyard", actors=[O_, A_s], cam=(1600, 500, 1.0),
           post=[ov_fx("fadeout", today, today + 0.6, (0, 0, 0)), end_card(today, cta, c.end)])


# speaker names for subtitles
NAMES = {"A": ("АЙБЕК", (254, 190, 20)), "M": ("МАМАСЫ", (190, 110, 220)), "G": ("АЙГЕРІМ", (240, 120, 170)),
         "D": ("ДИАС", (240, 130, 40)), "T": ("МҰҒАЛІМ", (60, 170, 130)), "O": ("АТА", (90, 180, 110)),
         "P": ("ПАПАСЫ", (80, 140, 220))}
XNAMES = {("08", 1): ("КАССИР", (80, 170, 90)), ("08", 4): ("БАНК", (120, 120, 140)), ("08", 11): ("БАЛА", (170, 40, 40))}
