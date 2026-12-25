"""«Шексіз байлықтан бас тартсаң ше?» — TikTok 1080x1920. Uses the characters and places of video/bai.
python3 film.py sheet out.png | still <s> out.png | render"""
import json, math, os, subprocess, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else ''
os.environ.setdefault('QLAB_SS', '0.75' if MODE == 'sheet' else '2.0')
D = os.path.dirname(os.path.abspath(__file__)) + '/'; ROOT = os.path.abspath(D + '../..') + '/'; OUTD = ROOT + 'out/'
sys.path.insert(0, ROOT + 'video/bai')
from scenes import *   # noqa  characters, places, props (its own shot list is not used)
import qlab as Q, engine as E, world, kit, places as P
from PIL import ImageOps
TL = json.load(open(D + 'timeline.json')); L = TL['lines']; END = TL['total']; E.LINES = L; E.MOUTH = json.load(open(D + 'mouth.json'))
VW, VH, FPS = 1080, 1920, 30
WORDS = [E.words_of(l) for l in L]
def a_(i): return L[i]['start']
def z_(i): return L[i]['end']
def w_(i, word): return next(a for w, a, b in WORDS[i] if w.lower().strip('.,!?:').startswith(word.lower()))
def pp(t, s, T, d=.25): return pop(t, T - s.a, d)
class Shot_:
    def __init__(s, a, b, fn, v0, v1=None, trans='cut', td=.3, keep=False): s.a, s.b, s.fn, s.v0, s.v1, s.trans, s.td, s.keep = a, b, fn, v0, v1 or v0, trans, td, keep; s.start = a
    dur = property(lambda s: s.b - s.a)
    def view(s, t): k = ease(t / max(.01, s.dur)); return lerp(s.v0[0], s.v1[0], k), lerp(s.v0[1], s.v1[1], k)

# ---------------------------------------------------------------- characters of this story
def butler2(c, x, y, s, t=0, face="happy", arms="down", role=None, **kw):
    """the helper without jacket and glasses: shirt sleeves"""
    c.aibek(x, y, s, t, face=face, arms=arms, cap=False, shirt=(250, 250, 250), pants=(34, 34, 44), tie=True, ornament=False, hair=(196, 196, 202), talk=0, **kw)
def broom(c, x, y0, y1): c.line([(x, y0), (x + 30, y1 - 90)], INK, 22); c.line([(x, y0), (x + 30, y1 - 90)], (190, 136, 80), 13); c.poly([(x + 4, y1 - 100), (x + 60, y1 - 100), (x + 96, y1), (x - 30, y1)], (236, 196, 90), 5); [c.line([(x + 14 + k * 12, y1 - 80), (x - 6 + k * 24, y1 - 8)], (190, 146, 50), 4) for k in range(4)]
def tap(c, x, y, s, k): big_text(c, x, y, s, 70, k, fill=WHITE)

# ---------------------------------------------------------------- scenes
def hook(c, t, s):
    bg(c, myroom()); no = t >= w_(0, "Керек") - s.a - .05; spot(c, 960, 470, 520, .45)
    aibek(c, 900, 1060, 1.02, t, face="surprised" if not no else "cool", look=(1, 0), arms="down" if not no else "shrug")
    k = ease(clamp(t / .25)); x = lerp(1500, 1130, k); card(c, x, 560 + 8 * math.sin(t * 4), .62, 6 * math.sin(t * 3)); c.line([(x + 150, 600), (1500, 640)], INK, 78); c.line([(x + 150, 600), (1500, 640)], (44, 44, 54), 64); c.ell(x + 150, 600, 40, 38, SKIN, 6)
    no and cross(c, 1130, 560, 120, pop(t, w_(0, "Керек") - s.a, .25))
def shocked(c, t, s):
    bg(c, myroom()); butler(c, 960, 1070, 1.12, 0, face="surprised", role=None); sweat(c, 1090, 330, 1.2, t)
    label(c, 960, 570, "30 ЖЫЛ ЖҰМЫС", 48, bg=(60, 110, 180), sc=pp(t, s, w_(1, "отыз"))); label(c, 960, 660, "0 БАС ТАРТУ", 48, bg=(214, 50, 50), sc=pp(t, s, w_(1, "бірінші")))
def wrong(c, t, s): bg(c, myroom()); aibek(c, 690, 1060, .95, t, face="cool", arms="hips"); butler(c, 1190, 1060, 1.0, t, face="think", arms="phone"); card(c, 1190, 610, .36, 4 * math.sin(t * 5))
def helicopter(c, t, s):
    bg(c, street_day()); k = ease(clamp(t / .9)); heli(c, 1030, lerp(-60, 420, k), .78, t); dust(c, 1030, 960, t, 1.1) if k > .6 else None; butler(c, 1300, 1060, .82, t, face="happy", arms="wave"); aibek(c, 640, 1060, .78, t, face="think", look=(1, -1))
def across(c, t, s):
    bg(c, street_day()); heli(c, 1180, 330, .5, t); aibek(c, 860, 1060, .92, t, face="cool", arms="point"); label(c, 1130, 590, "МЕКТЕП", 60, bg=(62, 104, 170), sc=pp(t, s, w_(4, "көшенің"))); label(c, 1130, 690, "18 қадам", 54, bg=(214, 50, 50), sc=pp(t, s, w_(4, "арғы")))
def rooms(c, t, s):
    bg(c, palace()); butler(c, 960, 1060, .86, t, face="happy", arms="up"); label(c, 960, 165, "140 БӨЛМЕ", 62, bg=(200, 150, 40), sc=pp(t, s, w_(5, "Жүз"))); coin_rain(c, t, 8)
def sweep(c, t, s):
    bg(c, palace_hall()); m = math.sin(t * 7) * 40; broom(c, 1060 + m, 560, 1060); aibek(c, 930, 1060, .8, t, face="sad", arms="point"); [c.ell(1180 + k * 34, 1040 - 10 * abs(math.sin(t * 7 + k)), 15, 11, (214, 200, 176), 3, (170, 150, 120)) for k in range(4)]
    label(c, 960, 170, "1 / 140", 74, bg=(214, 50, 50), sc=pop(t, .25))
def giraffe_q(c, t, s): bg(c, myroom()); win_g(c, 'happy' if t > .45 else 'calm', lerp(1100, 440, ease(clamp(t / .5)))); butler(c, 930, 1070, .92, t, face="happy", arms="point")
def pause_(c, t, s):
    bg(c, myroom()); win_g(c, 'closed' if 1.5 < t % 2.4 < 1.62 else 'happy' if t > 1 else 'calm', 440 + 7 * math.sin(t * 3)); aibek(c, 930, 1075, 1.0, t, face="think", arms="think", look=(1, -1))
    q = z_(8) - s.a; [c.text(1180 + j * 70, 800, "•", 110, GOLD, 8, INK) for j in range(3) if t > q + j * .27]
def nope(c, t, s): bg(c, myroom()); win_g(c, 'calm', lerp(440, 900, ease(clamp((t - .4) / .6)))); aibek(c, 930, 1075, 1.0, t, face="surprised" if t < .12 else "sad", arms="shrug", look=(-1, 0)); big_text(c, 960, 210, "ЖОҚ!", 120, pop(t, 0, .2), fill=(255, 90, 80))
def whatneed(c, t, s): bg(c, garage()); butler(c, 960, 1070, 1.02, t, face="sad", arms="shrug"); [c.text(960 + d * 250, 330 + 14 * math.sin(t * 5 + d), "?", 130, GOLD, 10, INK) for d in (-1, 1)]
def carwash(c, t, s):
    bg(c, garage()); lada(c, 960, 940, .9, wet=True); m = math.sin(t * 6) * 40; foam(c, 850, 760, .9, t); foam(c, 1110, 780, .7, t); aibek(c, 660, 1066, .88, t, face="happy", arms="point"); ake(c, 1290, 1066, .94, t, face="happy", arms="think", role=None); rag(c, 905 + m, 560, .3, m * .3); bubbles(c, t, 580, 1340, 160, 760)
    label(c, 960, 170, "1. ӘКЕММЕН МАШИНА ЖУУ", 50, bg=(30, 130, 75), sc=pop(t, .1))
def plate(c, x, y, s_, t):
    c.ell(x, y, 200 * s_, 48 * s_, (250, 250, 250), 6); c.ell(x, y - 4, 150 * s_, 32 * s_, (232, 238, 244)); [cutlet(c, x + d * 80 * s_, y - 26 * s_, .8 * s_) for d in (-1, 0, 1)]
    [c.line([(x + j * 70 + 12 * math.sin(t * 3 + q * .8 + j), y - 90 * s_ - q * 16) for q in range(7)], (255, 255, 255), 7) for j in (-1, 0, 1)]
def cutlets(c, t, s): bg(c, bg_kitchen()); mama(c, 1140, 1060, .98, t, face="happy", role=None, arms="phone"); aibek(c, 740, 1060, .92, t, face="happy", role="aibek"); plate(c, 1130, 700, .8, t); label(c, 960, 180, "2. АНАМНЫҢ КОТЛЕТІ", 58, bg=(30, 130, 75), sc=pop(t, .1))
def thatsall(c, t, s): bg(c, garage()); spot(c, 960, 480, 500, .4); aibek(c, 960, 1080, 1.14, t, face="cool", arms="hips"); [tick(c, 960 + d * 235, 330, 46, pop(t, .05 + (d > 0) * .18)) for d in (-1, 1)]
def silent(c, t, s):
    off = t > w_(12, "Сосын") - s.a - .35; bg(c, garage(True), (236, 224, 226)); dim(c, (24, 22, 46), .34); spot(c, 960, 380, 520, .5); butler(c, 960, 1080, 1.12, t, face="cry" if off else "sad", glasses=not off, role=None, arms="phone" if off else "down")
    if off:      # the glasses come down in his hand
        k = ease(clamp((t - (w_(12, "Сосын") - s.a - .35)) / .7)); y = lerp(300, 545, k); [c.ell(960 + d * 32, y, 27, 27, None, w, col) for w, col in ((11, INK), (6, (232, 236, 244))) for d in (-1, 1)]; c.line([(954, y), (966, y)], (232, 236, 244), 6)
def ask(c, t, s): bg(c, garage(True), (246, 232, 226)); dim(c, (30, 24, 40), .14); spot(c, 1060, 420, 520, .4); aibek(c, 730, 1070, .84, t, face="surprised" if t < 2.1 else "smile", look=(1, 0)); butler(c, 1130, 1080, 1.04, t, face="sad", glasses=False, arms="think" if t > 1.6 else "down")
def dayoff(c, t, s):
    bg(c, garage()); lada(c, 960, 950, .98, wet=True); foam(c, 800, 740, 1.0, t); foam(c, 1130, 770, .8, t); j = abs(math.sin(t * 6)) * 24; ake(c, 640, 1066, .86, t, face="happy", role=None); butler2(c, 975, 1080 - j, 1.0, t, face="happy", arms="up"); foam(c, 975, 270 - j, .55, t); aibek(c, 1290, 1066, .84, t, face="happy", role=None, arms="wave"); bubbles(c, t, 560, 1380, 160, 760)
    label(c, 960, 170, "30 ЖЫЛДА 1-ШІ ДЕМАЛЫС", 56, bg=(30, 130, 75), sc=pp(t, s, w_(14, "алғаш")))
def dance(c, t, s): bg(c, garage()); radio(c, 700, 540, 1.3, t); tune(c, t, 800, 300); lada(c, 960, 930, .8, wet=True); j = abs(math.sin(t * 7)) * 30; butler2(c, 960, 1080 - j, 1.08, t, face="happy", arms="wave" if int(t * 2) % 2 else "up"); foam(c, 960, 210 - j, .6, t); bubbles(c, t, 600, 1320, 160, 760)
def morning(c, t, s): bg(c, myroom()); lights(c, [(1375, 380, 560, (255, 244, 200), .5)]); aibek(c, 930, 1066, 1.02, t, face="sleep" if t < .35 else "surprised", look=(-1, 0)); [tap(c, 668 + j * 14, 330 + j * 110, "ТЫҚ!", pop(t, .3 + j * .28, .2)) for j in range(3)]
def queue(c, t, s):
    bg(c, street_day()); giraffe(c, 850, 930, .64, mood='chew' if int(t * 4) % 2 else 'calm')
    for k in range(7): chef(c, 660 + k * 105, 890 + (k % 2) * 26, .5, t + k, k=k, face="happy", arms="up" if k % 3 == 0 else "down", role="x")
    for k in range(3): chef(c, 690 + k * 270, 1075 - abs(math.sin(t * 7 + k)) * 14, .86, t + k, k=k + 1, face="happy", arms=("wave", "up", "wave")[k], role="chefs" if k == 1 else "x")
def sun(d, cx, cy, t, R):
    for j in range(18): a = t * .12 + j * math.pi / 9; d.polygon([(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a)), (cx + R * math.cos(a + math.pi / 18), cy + R * math.sin(a + math.pi / 18))], fill=(40, 116, 176))
def choose(c, t, s):
    c.rect(0, 0, 1920, 1080, (30, 96, 150)); sun(c.d, 960 * Q.SS, 540 * Q.SS, t, 1500 * Q.SS); T1 = w_(16, "шексіз"); T2 = w_(16, "орташа"); hot = 1 if T1 - .1 <= Q.STATE['T'] < T2 - .1 else 2 if T2 - .1 <= Q.STATE['T'] < w_(16, "Комментке") else 0
    k1, k2 = pop(t, .25), pop(t, .45)
    if k1 > .05: z = k1 * (1.1 if hot == 1 else 1); c.rect(960 - 380, 130, 960 - 15, 455, (255, 244, 214), 7, r=30); card(c, 768, 285, .5 * z, 4 * math.sin(t * 3)); c.text(768, 170, "1", 70, (214, 50, 50), 0, INK); c.text(768, 418, "ШЕКСІЗ КАРТА", 38, INK)
    if k2 > .05: z = k2 * (1.1 if hot == 2 else 1); c.rect(960 + 15, 130, 960 + 380, 455, (220, 244, 226), 7, r=30); lada(c, 1150, 375, .3 * z, wet=False); c.text(1152, 170, "2", 70, (30, 130, 75), 0, INK); c.text(1152, 418, "ОРТАША ӨМІР", 38, INK)
    aibek(c, 960, 1075, .72, t, face="happy" if hot == 0 and t > 1.2 else "smile", arms="shrug" if hot == 0 and t < 3.6 else "down")
SH_ = [Shot_(0, z_(0) + .25, hook, (1000, 760), (980, 640)),
       Shot_(z_(0) + .25, z_(1) + .15, shocked, (960, 760), (960, 660)),
       Shot_(z_(1) + .15, a_(3) - .1, wrong, (950, 880), (980, 820)),
       Shot_(a_(3) - .1, a_(4) - .1, helicopter, (985, 1000), None, 'whip'),
       Shot_(a_(4) - .1, a_(5) - .1, across, (960, 860), (970, 800)),
       Shot_(a_(5) - .1, a_(6) - .1, rooms, (930, 607), (990, 607), 'whip'),
       Shot_(a_(6) - .1, a_(7) - .1, sweep, (990, 760), (1000, 700)),
       Shot_(a_(7) - .1, a_(8) - .15, giraffe_q, (1170, 860), (1230, 820), 'whip'),
       Shot_(a_(8) - .15, a_(9) - .04, pause_, (1160, 880), (1180, 780)),
       Shot_(a_(9) - .04, a_(10) - .12, nope, (1120, 860)),
       Shot_(a_(10) - .12, a_(11) - .1, whatneed, (960, 760), (960, 680), 'zoom'),
       Shot_(a_(11) - .1, w_(11, "Кешке") - .06, carwash, (965, 960), (965, 900)),
       Shot_(w_(11, "Кешке") - .06, w_(11, "Болды") - .06, cutlets, (950, 880), (980, 800)),
       Shot_(w_(11, "Болды") - .06, a_(12) - .15, thatsall, (960, 720)),
       Shot_(a_(12) - .15, a_(13) - .15, silent, (960, 760), (960, 640), 'fade', .45),
       Shot_(a_(13) - .15, a_(14) - .15, ask, (950, 880), (1000, 780)),
       Shot_(a_(14) - .15, z_(14) + .15, dayoff, (965, 1000), (965, 940), 'fade', .4),
       Shot_(z_(14) + .15, z_(14) + 1.1, dance, (960, 820), (960, 760)),
       Shot_(z_(14) + 1.1, a_(15) - .12, morning, (900, 760), (890, 680), 'dip', .3),
       Shot_(a_(15) - .12, a_(16) - .2, queue, (960, 960), (960, 900), 'zoom'),
       Shot_(a_(16) - .2, END + .01, choose, (960, 820), None, 'whip')]
for p, q in zip(SH_, SH_[1:]): assert abs(p.b - q.a) < 1e-6 and p.dur > .3, (p.fn.__name__, p.b, q.a)

# ---------------------------------------------------------------- 9:16 picture
def edge(im, x0, x1, y0, y1, h, up):
    """rows that continue the wall / floor above and below the picture, melting into a calm colour"""
    SS = Q.SS; r = np.asarray(im.crop((round(x0 * SS), round(y0 * SS), round(x1 * SS), round(y1 * SS))).resize((270, 16), Image.BOX)).astype(np.float32); row = np.median(r, 0); p = np.pad(row, ((24, 24), (0, 0)), 'edge'); row = np.median(np.lib.stride_tricks.sliding_window_view(p, 49, axis=0), -1); flat = np.median(row, 0)
    d = np.arange(h, dtype=np.float32); d = d[::-1] if up else d; k = np.clip(d / 260, 0, 1); k = (k * k * (3 - 2 * k))[:, None, None]; return Image.fromarray((row[None] * (1 - k) + flat * k).astype(np.uint8)).resize((VW, h), Image.BILINEAR)
def picture(s, T):
    t = T - s.a; x, w = s.view(t); x0 = clamp(x - w / 2, 0, 1920 - w); k = VW / w; h = round(1080 * k); top = round((VH - h) * .56); PLATE[0] = None
    c = Canvas((0, 0, 0)); world.HEADS.clear(); world.FROZEN.clear(); world.OVR.clear(); world.FRAME_CHARS.clear(); world.BUBBLES.clear(); s.fn(c, t, s); world.BUBBLES.clear(); SS = Q.SS
    pic = c.img.resize((VW, h), Image.LANCZOS, box=(x0 * SS, 0, (x0 + w) * SS, 1080 * SS))
    if s.fn is choose: o = Image.new('RGB', (VW, VH), (30, 96, 150)); sun(ImageDraw.Draw(o), VW / 2, top + h / 2, t, 2400); o.paste(pic, (0, top)); return o
    if top <= 0: return pic.crop((0, -top, VW, -top + VH))
    src = PLATE[0] or c.img; bg_ = Image.new('RGB', (VW, VH)); bg_.paste(edge(src if PLATE[0] else c.img, x0, x0 + w, 2, 30, top + 2, True), (0, 0)); bg_.paste(edge(src, x0, x0 + w, 1046, 1078, VH - top - h + 2, False), (0, top + h - 2)); bg_.paste(pic, (0, top)); return bg_
PLATE = [None]; _bg = bg
def bg(c, im, amb=None): _bg(c, im, amb); PLATE[0] = c.img.copy()
_dim = dim
def dim(c, col=(20, 30, 80), a=.4): _dim(c, col, a); PLATE[0] = PLATE[0] and Image.blend(PLATE[0], Image.new('RGB', PLATE[0].size, col), a)
def subtitle(im, T):
    i = next((k for k, l in enumerate(L) if l['start'] - .05 <= T < l['end'] + .12), None)
    if i is None: return
    ch = [[]]
    for w in WORDS[i]:
        if ch[-1] and (len(ch[-1]) >= 5 or sum(len(q[0]) + 1 for q in ch[-1]) + len(w[0]) > 26 or ch[-1][-1][0][-1] in '.!?:'): ch.append([])
        ch[-1].append(w)
    show = next((q for q in ch if T < q[-1][2]), ch[-1]); d = ImageDraw.Draw(im); f = E.f1(68, 880); sp = d.textlength(' ', font=f); ln = [[]]
    for w in show:
        if ln[-1] and sum(d.textlength(q[0], font=f) + sp for q in ln[-1] + [w]) > 900: ln.append([])
        ln[-1].append(w)
    y = 1330 - (len(ln) - 1) * 45
    for r in ln:
        x = VW / 2 - (sum(d.textlength(q[0], font=f) for q in r) + sp * (len(r) - 1)) / 2
        for w, a, b in r: d.text((x, y), w, font=f, fill=(255, 214, 40) if a <= T < b + .04 else (255, 255, 255), anchor='lm', stroke_width=9, stroke_fill=(20, 20, 20)); x += d.textlength(w, font=f) + sp
        y += 90
def overlay(im, T):
    d = ImageDraw.Draw(im); f = E.f1(34, 900); w = d.textlength("ҚиялLab", font=f) + 38; d.rounded_rectangle((44, 126, 44 + w, 182), 20, fill=(225, 70, 70), outline=(43, 43, 43), width=4); d.text((44 + w / 2, 154), "ҚиялLab", font=f, fill=(255, 255, 255), anchor='mm')
    e = SH_[2].b
    if T < e:      # the viewer's comment; TikTok's own reply sticker can be laid over it
        y = 210 - 260 * ease(clamp((T - e + .3) / .3)); d.rounded_rectangle((50, y, 1030, y + 170), 30, fill=(255, 255, 255), outline=(43, 43, 43), width=5); d.polygon([(170, y + 166), (230, y + 166), (170, y + 206)], fill=(255, 255, 255)); d.text((92, y + 42), "Көрермен пікірі:", font=E.f1(32, 700), fill=(130, 134, 146), anchor='lm'); d.text((92, y + 108), "«Керек жоқ, орташа өмір нормально маған»", font=E.f1(34, 850), fill=(30, 30, 36), anchor='lm')
    if T > w_(16, "Комментке") - .1:
        k = pop(T, w_(16, "Комментке") - .1); f = E.f1(max(8, int(58 * k)), 900); w = d.textlength("1 ме, 2 ме? ТІРКЕЛ!", font=f) + 80; d.rounded_rectangle((540 - w / 2, 300 - 56 * k, 540 + w / 2, 300 + 56 * k), 50, fill=(225, 40, 50), outline=(43, 43, 43), width=5); d.text((540, 300), "1 ме, 2 ме? ТІРКЕЛ!", font=f, fill=(255, 255, 255), anchor='mm')
def frame(T):
    E.set_state(T); i = max(k for k, s in enumerate(SH_) if s.a <= T + 1e-6); s = SH_[i]; im = picture(s, T); tt = T - s.a
    if i and s.trans != 'cut' and tt < s.td:
        p = SH_[i - 1]; k = ease(tt / s.td); old = picture(p, T)
        if s.trans == 'whip': o = Image.new('RGB', (VW, VH)); q = int(VW * k); o.paste(old, (-q, 0)); o.paste(im, (VW - q, 0)); im = o
        elif s.trans == 'dip': im = Image.blend(old if k < .5 else im, Image.new('RGB', im.size), 1 - abs(2 * k - 1))
        else:
            if s.trans == 'zoom': z = lerp(1.3, 1, k); im = im.resize((VW, VH), Image.BICUBIC, box=(VW / 2 * (1 - 1 / z), VH / 2 * (1 - 1 / z), VW / 2 * (1 + 1 / z), VH / 2 * (1 + 1 / z)))
            im = Image.blend(old, im, k)
    subtitle(im, T); overlay(im, T); return im
def chunk(a, b, o):
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o], stdin=subprocess.PIPE)
    for i in range(a, b): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
if __name__ == '__main__':
    if MODE == 'still': frame(float(sys.argv[2])).save(sys.argv[3])
    elif MODE == 'sheet':
        from multiprocessing import Pool
        ts = [s.a + s.dur * u for s in SH_ for u in ((.75,) if s.dur < 1.3 else (.4, .92))]
        def one(T): im = frame(T).resize((324, 576), Image.LANCZOS); ImageDraw.Draw(im).text((4, 560), f'{T:.1f}', fill=(255, 0, 255)); return im
        with Pool(4) as p: ims = p.map(one, ts, chunksize=1)
        n = 9; S_ = Image.new('RGB', (324 * n, 576 * math.ceil(len(ims) / n))); [S_.paste(m, (324 * (k % n), 576 * (k // n))) for k, m in enumerate(ims)]; S_.save(sys.argv[2]); print(len(ims))
    elif MODE == 'chunk': chunk(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif MODE == 'render':
        n = int(END * FPS); q = math.ceil(n / 4); ps = [(subprocess.Popen([sys.executable, __file__, 'chunk', str(k * q), str(min(n, k * q + q)), f'{OUTD}orta_p{k}.mp4'])) for k in range(4)]; assert not any([p.wait() for p in ps])
        open(OUTD + 'orta.txt', 'w').write(''.join(f"file 'orta_p{k}.mp4'\n" for k in range(4))); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', OUTD + 'orta.txt', '-i', OUTD + 'orta-audio.m4a', '-c:v', 'copy', '-c:a', 'copy', '-t', f'{n / FPS:.3f}', '-movflags', '+faststart', OUTD + 'orta-tiktok.mp4'], check=True); [os.remove(f'{OUTD}orta_p{k}.mp4') for k in range(4)]; os.remove(OUTD + 'orta.txt'); print('done', n / FPS)
