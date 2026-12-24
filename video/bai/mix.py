"""Voice + sound effects for «Егер сен байдың баласы болсаң ше?». Every effect is synthesised here (no downloads, no credits). Writes out/bai-audio.m4a."""
import os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/home/user/Qyallab-videos-/out/'; SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json'))); LN = {(l['scene'], l['idx']): l for l in TL['lines']}; SC = TL['scenes']
N = int((TL['total'] + 3.2) * SR); rng = np.random.default_rng(7)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'bai-voice.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
v = np.frombuffer(r.stdout, np.float32); voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N]
sfx = np.zeros(N, np.float32); VR = float(np.sqrt(np.mean(voice[np.abs(voice) > 1e-3] ** 2)))
def add(t, x, db):
    """place x at t; db = RMS level against the voice."""
    x = np.asarray(x, np.float32); q = x[np.abs(x) > 1e-3 * np.abs(x).max()]; x = x / (np.sqrt(np.mean(q ** 2)) + 1e-9) * VR * 10 ** (db / 20)
    a = int(t * SR); b = min(N, a + len(x)); sfx[a:b] += x[:b - a]
tt = lambda d: np.arange(int(d * SR)) / SR
noise = lambda d: rng.standard_normal(int(d * SR))
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(X * g, len(x))
def fade(x, a=0.02, b=0.1): n = len(x); e = np.ones(n); i, j = max(1, int(a * SR)), max(1, int(b * SR)); e[:i] = np.linspace(0, 1, i); e[-j:] *= np.linspace(1, 0, j); return x * e
def bell(f=1320, d=1.6): t = tt(d); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * dd) for k, a, dd in ((1, 1, 3), (2.01, .5, 5), (2.98, .3, 8), (4.2, .15, 12)))
def ding(t, db=-9, f=1320, d=1.2): add(t, bell(f, d), db)
def pop(f=260): t = tt(.13); return np.sin(2 * np.pi * (f + 500 * t / .13) * t) * np.exp(-t / .035)
def thud(f=70, d=.35): t = tt(d); return np.sin(2 * np.pi * f * t * (1 + .6 * np.exp(-t / .03))) * np.exp(-t / .08) + band(noise(d), 100, 900) * np.exp(-t / .02) * .5
def whoosh(d=.45): t = tt(d); return band(noise(d), 400, 3500) * np.sin(np.pi * t / d) ** 2
def vanish(): t = tt(.7); f = 900 * np.exp(-t * 2.2) + 120; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4)
def sparkle(d=1.4):
    x = np.zeros(int(d * SR))
    for k in range(16): a = int(rng.uniform(0, d * .7) * SR); b = bell(rng.choice([1760, 2093, 2637, 3136, 3520]), .4) * rng.uniform(.3, 1); x[a:a + len(b)] += b[:len(x) - a]
    return fade(x, .01, .3)
def claps(d, dens=90):
    x = np.zeros(int(d * SR) + 4000); k0 = band(noise(.03), 900, 4500) * np.exp(-tt(.03) / .006)
    for _ in range(int(d * dens)): a = int(rng.uniform(0, d) * SR); x[a:a + len(k0)] += k0 * rng.uniform(.3, 1)
    return fade(x, .3, .8)
def tick(f=2100): t = tt(.04); return np.sin(2 * np.pi * f * t) * np.exp(-t / .005) + band(noise(.04), 1500, 7000) * np.exp(-t / .003) * .4
def heart_(): a = thud(58, .3); x = np.zeros(int(.6 * SR)); x[:len(a)] += a; x[int(.22 * SR):int(.22 * SR) + len(a)] += a * .7; return x
def bark():
    t = tt(.2); f = 620 * np.exp(-t * 3.5) + 160; ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k for k in range(1, 9)) + band(noise(.2), 500, 3000) * .5; return band(x * np.sin(np.pi * np.minimum(1, t / .2)) ** .7, 300, 3200)
def pour(d): t = tt(d); return fade(band(noise(d), 500 + 0, 2600) * (.7 + .3 * np.sin(2 * np.pi * 17 * t + 3 * np.sin(9 * t))), .1, .15)
def flutter(d=1.6): t = tt(d); return fade(band(noise(d), 250, 2200) * np.clip(np.sin(2 * np.pi * 13 * t), 0, 1) ** 2, .02, .8)
def birds(d):
    x = np.zeros(int(d * SR))
    for _ in range(int(d * .8)): t = tt(.12); f = rng.uniform(2600, 4200); b = np.sin(2 * np.pi * (f * t + 2500 * t ** 2 * rng.choice([-1, 1]))) * np.sin(np.pi * t / .12); a = int(rng.uniform(0, max(.1, d - .5)) * SR); [x.__setitem__(slice(a + j * 7000, a + j * 7000 + len(b)), b) for j in range(2) if a + j * 7000 + len(b) < len(x)]
    return x
def crickets(d): t = tt(d); return fade(np.sin(2 * np.pi * 4300 * t) * np.clip(np.sin(2 * np.pi * 26 * t), 0, 1) * (np.sin(2 * np.pi * .9 * t) > .1) + .02 * noise(d)[:len(t)], .8, .8)
def murmur(d): t = tt(d); return fade(band(noise(d), 180, 900) * (.6 + .4 * np.abs(np.sin(2 * np.pi * 2.7 * t) * np.sin(2 * np.pi * 1.1 * t))), .5, .6)
# the lullaby «Әлди-әлди»: a gentle six-note tune in A minor
A3, C4, D4, E4, G4, A4 = 220., 261.6, 293.7, 329.6, 392., 440.
TUNE = [(E4, .55), (G4, .55), (E4, .9), (D4, .5), (E4, .5), (C4, .9), (D4, .45), (E4, .45), (D4, .55), (C4, .5), (A3, 1.3)]
def hum(d, tempo=.85):
    """closed-mouth humming, a soft woman's voice."""
    out = []; tot = 0; k = 0
    while tot < d: f, L = TUNE[k % len(TUNE)]; out.append((f, L * tempo)); tot += L * tempo; k += 1
    f = np.concatenate([np.full(int(L * SR), f) for f, L in out])[:int(d * SR)]; w = int(.07 * SR); f = np.convolve(np.pad(f, w, 'edge'), np.hanning(w) / np.hanning(w).sum(), 'same')[w:-w]; t = np.arange(len(f)) / SR
    e = np.concatenate([1 - .45 * np.exp(-np.arange(int(L * SR)) / (.06 * SR)) for _, L in out])[:len(f)]; e = np.convolve(e, np.hanning(2000) / np.hanning(2000).sum(), 'same')
    ph = 2 * np.pi * np.cumsum(f * (1 + .008 * np.sin(2 * np.pi * 5.2 * t))) / SR; x = sum(a * np.sin(k * ph) for k, a in ((1, 1), (2, .42), (3, .13), (4, .05))) + band(rng.standard_normal(len(f)), 300, 1500) * .04
    return fade(x * e, .25, .5)
def musicbox(d, tempo=1.0):
    x = np.zeros(int((d + 2) * SR)); p = 0; k = 0
    while p < d: f, L = TUNE[k % len(TUNE)]; b = bell(f * 2, 1.6) + .4 * bell(f, 1.6); a = int(p * SR); x[a:a + len(b)] += b[:len(x) - a]; p += L * tempo; k += 1
    return fade(x[:int(d * SR)], .01, 1.2)

S = lambda sc, i: LN[(sc, i)]['start']
E = lambda sc, i: LN[(sc, i)]['end']
def W(sc, i, word, occ=0):
    n = 0
    for k, x in enumerate(LN[(sc, i)]['text'].split()):
        if x.strip('«»!?.,:;—…').lower().startswith(word.strip('«»!?.,:;—…').lower()):
            if n == occ: return LN[(sc, i)]['words'][k][0]
            n += 1
    raise KeyError((sc, i, word, occ))
def amb(a, b, fn, db): add(a, fn(b - a), db)
def ticks(a, b, db=-15, step=1.0):
    k = 0
    while a + k * step < b: add(a + k * step, tick(2100 if k % 2 else 1700), db); k += 1

def cough(): t = tt(.32); return band(noise(.32), 120, 1500) * np.exp(-t / .07) + thud(75, .32) * .8
def bang(): t = tt(.5); return band(noise(.5), 60, 2600) * np.exp(-t / .07) + thud(55, .5)
def rotor(d): t = tt(d); return fade(band(noise(d), 60, 700) * (.25 + np.clip(np.sin(2 * np.pi * 11 * t), 0, 1) ** 2), .4, .5)
def engine_(d): t = tt(d); return fade(sum(np.sin(2 * np.pi * 38 * k * t + np.sin(2 * np.pi * 7 * t)) / k for k in range(1, 9)) * (.7 + .3 * np.sin(2 * np.pi * 9 * t)) + band(noise(d), 80, 500) * .5, .3, .4)
def hooves(a, b, step=.26, db=-15):
    k = 0
    while a + k * step < b: add(a + k * step, thud(150, .12), db); add(a + k * step + .09, thud(120, .12), db - 3); k += 1
def crowd_(d): return fade(band(noise(d), 350, 2200) * (.7 + .3 * np.sin(2 * np.pi * 3 * tt(d))), .15, .7)
def buzz(d): t = tt(d); return fade(sum(np.sin(2 * np.pi * (190 + 20 * np.sin(2 * np.pi * .7 * t)) * k * t) / k for k in (1, 2, 3, 5)), .1, .3)
def scrub(d): return fade(band(noise(d), 1200, 5000) * np.abs(np.sin(2 * np.pi * 2 * tt(d))), .1, .3)
def click(): x = np.zeros(int(.3 * SR)); a = tick(1500); x[:len(a)] += a; b = tick(900); q = int(.07 * SR); x[q:q + len(b)] += b * 1.4; return x
def paper(d=.3): t = tt(d); return band(noise(d), 2000, 8000) * np.abs(np.sin(2 * np.pi * 14 * t)) * np.exp(-t / .15)
def sneeze(): t = tt(.6); return band(noise(.6), 500, 6500) * np.exp(-t / .13) + thud(95, .6) * .7
def creak(d=1.3): t = tt(d); f = 95 + 60 * t + 12 * np.sin(2 * np.pi * 3 * t); ph = 2 * np.pi * np.cumsum(f) / SR; return fade(band(np.sign(np.sin(ph)) * (.5 + .5 * np.sin(2 * np.pi * 23 * t)), 200, 1800), .1, .3)
def buzzer(): t = tt(.55); return fade(np.sign(np.sin(2 * np.pi * 150 * t)) + np.sign(np.sin(2 * np.pi * 157 * t)), .01, .05)
def crunch(): t = tt(.12); return band(noise(.12), 900, 4500) * np.exp(-t / .03)
def whistle(d=.5): t = tt(d); return fade(np.sin(2 * np.pi * 2750 * t + 3 * np.sin(2 * np.pi * 28 * t)), .02, .06)
def cough2(t, db=-8): add(t, cough(), db); add(t + .3, cough(), db)
def dz(sc, i, k=0): t = W(sc, i, "Дзынь", k); ding(t, -9, 1760, 1.4); add(t + .05, sparkle(1.0), -15)
# 0 hook
add(0, whoosh(.5), -14); amb(0, 2.3, rotor, -21); [ding(.4 + k * .13, -17, 2200 + 90 * k, .4) for k in range(9)]
ticks(S(0, 2), W(0, 2, "Сен") - .2, -13); hooves(W(0, 2, "Сен"), S(0, 3) - .3); add(W(0, 2, "Артыңнан") - .1, whoosh(), -13); ticks(S(0, 3), W(0, 3, "әкеңнің"), -12, .5); add(W(0, 3, "әкеңнің"), vanish(), -14); add(W(0, 3, "болмайды"), thud(60, .5), -8); hooves(S(0, 4) - .1, E(0, 4) + .3, .2, -13)
add(S(0, 5) - .2, whoosh(1.2)[::-1], -12); ticks(S(0, 5), W(0, 5, "Бәрі") - .1, -14, .13); ding(W(0, 5, "Бәрі"), -11, 880)
# 1 the deal
amb(S(1, 1) - .3, W(1, 1, "Әкең"), birds, -25); amb(W(1, 1, "Әкең") - .1, W(1, 1, "өшіп"), engine_, -19); cough2(W(1, 1, "жөтеліп")); [add(W(1, 1, "атылып") + k * .24, bang(), -6) for k in range(3)]; add(W(1, 1, "өшіп") + .1, vanish(), -13)
ding(W(1, 2, "Мә"), -12); add(S(1, 3), pop(), -11); add(W(1, 3, "бір"), pop(200), -11); amb(S(1, 5), W(1, 6, "Сен") - .1, buzz, -23); [add(t, pop(500), -12) for t in (S(1, 5), W(1, 5, "Екеуін"))]; add(W(1, 6, "Сен"), thud(70, .4), -10)
add(S(1, 8) - .05, thud(55, .6), -8); add(W(1, 8, "Тек") + .1, scrub(2.4), -21); amb(S(1, 9) - .3, S(2, 1) - .4, crickets, -28); ding(W(1, 9, "хабарлама"), -10, 1560, .7); add(W(1, 9, "«Бай") - .1, whoosh(.3), -14); add(W(1, 9, "тегін"), pop(), -10); [add(W(1, 9, "Астында") + k * .1, paper(.12), -17) for k in range(22)]; add(W(1, 9, "басасың"), click(), -4); ding(W(1, 9, "басасың") + .1, -11, 990)
# 2 the palace
amb(S(2, 1) - .2, S(2, 1) + 3, birds, -26); [add(W(2, 1, "шетіне") + k * .22, tick(700), -13) for k in range(8)]; add(W(2, 1, "Төсектің"), pop(), -13); add(W(2, 2, "Дәретханаға"), pop(), -11); add(S(2, 3), sparkle(1.2), -14); [add(W(2, 3, "Таңғы") + k * .13, thud(130, .1), -16) for k in range(12)]
add(W(2, 3, "нанға"), scrub(1.2), -21); add(W(2, 3, "қол"), claps(1.6, 14), -12); add(W(2, 4, "Аузыңды"), scrub(1.4), -18); add(W(2, 4, "«жақсы»"), pop(), -10); add(W(2, 4, "біреу", 1), pop(200), -10); add(S(2, 5), thud(55, .7), -12)
add(S(2, 6), whoosh(.3), -16); ding(W(2, 6, "Экранда"), -12, 1180, .8); add(S(2, 8) - .15, vanish(), -13); add(S(2, 8) - .1, click(), -11); add(W(2, 9, "автоматты"), buzzer(), -19); add(W(2, 10, "алтын"), sparkle(1.6), -12); ding(W(2, 10, "Шегі"), -12); dz(2, 10); [ding(W(2, 10, "Міне") + k * .12, -18, 2300 + 70 * k, .4) for k in range(12)]; add(S(2, 11), thud(48, 1.0), -9); ticks(W(2, 11, "Есіңде"), E(2, 11), -18)
# 3 dzing
dz(3, 1); amb(S(3, 1) + .5, W(3, 2, "Директор") - .2, rotor, -20); add(W(3, 2, "ұшып"), whoosh(.7), -9); add(W(3, 2, "Сөйтсе"), pop(180), -11); ding(W(3, 2, "дзынь"), -8, 1760)
[add(S(3, 3) - .4 + k * .11, bell(1900, .25), -18) for k in range(8)]; add(W(3, 5, "Бес"), pop(), -11); ding(W(3, 5, "алты"), -9); [add(S(3, 6) + k * .4, thud(100, .2), -14) for k in range(5)]; add(W(3, 6, "Футболда"), whistle(.4), -17)
[add(S(3, 8) + k * .45, thud(120, .2), -10) for k in range(5)]; amb(S(3, 8), W(3, 8, "Бәрі"), lambda d: np.interp(np.arange(int(d * SR)), [0, d * SR], [1, 1]) * band(noise(d), 3000, 6000) * (np.sin(2 * np.pi * 14 * tt(d)) > .8), -22); add(W(3, 8, "Бәрі"), claps(2.4, 120), -15); add(W(3, 8, "жалығып"), vanish(), -15); add(W(3, 9, "жирафың"), thud(), -9)
[dz(3, 10, k) for k in range(3)]; add(W(3, 10, "Жираф") + .1, thud(60, .4), -9); add(W(3, 10, "Футбол") + .1, crowd_(1.6), -17); add(W(3, 10, "Айдан"), whoosh(.9), -15); [add(W(3, 10, "жеп") + k * .3, crunch(), -13) for k in range(3)]; amb(S(3, 11) - .2, S(4, 1) - .3, crickets, -28); [add(S(3, 12) + k * .17, thud(120, .1), -15) for k in range(8)]; [add(W(3, 12, "Әңгіме") + .5 + k * .5, pop(500 - 60 * k), -11) for k in range(3)]
# 4 the last page
amb(S(4, 1) - .2, W(4, 1, "Үйде") - .1, crickets, -28); [add(W(4, 1, "Үйде") + .1 + k * .06, tick(1200), -20) for k in range(40)]; add(W(4, 1, "ешкім"), thud(50, .8), -11); amb(S(4, 2), W(4, 2, "«Жигули»") - .1, crickets, -28); cough2(W(4, 2, "«Жигули»"), -10); amb(W(4, 2, "«Жигули»"), W(4, 2, "Бұл") - .2, engine_, -22)
[add(S(4, 3) + k * .42, thud(130, .12), -13) for k in range(4)]; add(W(4, 3, "Дәліздің"), thud(48, 1.0), -7); [add(W(4, 4, "Жазып") + k * .12, tick(1700), -15) for k in range(8)]; add(W(4, 4, "екі"), thud(90), -8); ding(W(4, 5, "алтын"), -12); [add(W(4, 5, "Карта") + k * .7, buzzer(), -14) for k in range(3)]; add(W(4, 6, "сатылмайды"), thud(70, .4), -5)
[add(W(4, 7, "Сен") + k * .18, paper(), -13) for k in range(7)]; add(W(4, 7, "жазылмаған"), thud(), -9)
for w, k in (("Тікұшақ", 0), ("Футбол", 1), ("Айдағы", 2), ("Жираф", 3), ("Балмұздақ", 4)): add(W(4, 8, w) - .05, paper(.4), -12); add(W(4, 8, w) + .25, thud(80 - 6 * k, .3), -9)
add(S(4, 9), paper(.9), -14); add(W(4, 9, "нөл"), thud(45, 1.0), -3); [add(S(4, 10) + k * .08, paper(.12), -17) for k in range(12)]; add(W(4, 10, "Ең"), whoosh(.5), -13); [add(S(4, 10) + 4.5 + k * 1.1, heart_(), -13) for k in range(5)]; [add(S(4, 11) + k * 1.1, heart_(), -12) for k in range(3)]; ticks(W(4, 12, "Сізде"), E(4, 12) + .5, -11)
# 5 giving it back
hooves(S(5, 1), S(5, 1) + 1, .3, -17); amb(W(5, 1, "Тікұшақты"), W(5, 1, "Клубты") - .1, rotor, -19)
for w in ("Үш", "оңай"): ding(W(5, 1, w), -10)
ding(W(5, 1, "Клубты") + .5, -10); add(W(5, 1, "Айды"), whoosh(.8), -15); [add(W(5, 2, "Шырт", k), click(), -1) for k in range(3)]; [add(W(5, 2, "Шырт", k) + .5, bell(700, .5), -15) for k in range(3)]; amb(S(5, 3) - .2, S(5, 6) - .1, crickets, -28)
[add(W(5, 3, "чегін") + .3 + k * .24, crunch(), -9) for k in range(4)]; [add(W(5, 3, w) + .35, thud(100, .2), -11) for w in ("Тікұшақ", "көлік")]; add(W(5, 4, "Дәурен"), creak(.5), -16); ding(W(5, 4, "алма"), -13); add(W(5, 6, "байлайсың"), pop(), -12); add(W(5, 6, "ракета"), whoosh(1.0), -7); hooves(W(5, 6, "ракета"), S(5, 7), .18, -13)
hooves(S(5, 7), S(5, 9), .15, -17); q = W(5, 9, "Қызыл"); hooves(S(5, 9), q, .2, -17); add(q + .1, band(np.sin(2 * np.pi * (900 - 300 * tt(.6)) * tt(.6)), 300, 3000) * np.hanning(len(tt(.6))), -15); add(q, pop(700), -11); ding(S(5, 10) - .35, -13, 1480, .7)
[add(W(5, 11, "Ап", k), band(noise(.4), 400, 2500) * np.linspace(0, 1, len(tt(.4))), -17) for k in range(2)]; add(W(5, 11, "АПШУ") + .02, sneeze(), -3); add(W(5, 11, "АПШУ") + .3, band(noise(.1), 700, 4000) * np.exp(-tt(.1) / .02), -4); ding(W(5, 12, "қабылданды"), -9)
# 6 the door
ticks(S(6, 1), S(6, 3), -17); [add(W(6, 1, "ашылмайды") - .3 + k * .12, click(), -10) for k in range(5)]; add(W(6, 2, "Балмұздақ"), thud(), -8); ticks(S(6, 3), S(6, 4), -11, .5); add(W(6, 3, "Бос"), pop(180), -10); add(W(6, 3, "лақтырып"), whoosh(.6), -9); ding(W(6, 3, "лақтырып") + .8, -14, 2400, .6); add(W(6, 3, "түсінесің"), sparkle(1.5), -13)
t0 = S(6, 4)
while t0 < E(6, 7): add(t0, heart_(), -17); t0 += 1.15
add(S(6, 9) - .45, click(), -3); add(S(6, 9), creak(1.5), -13); add(W(6, 9, "Ар"), sparkle(1.6), -17); add(W(6, 9, "Кішкентай"), thud(55, .7), -12); add(S(6, 10) + .2, musicbox(W(6, 11, "Сағат") - S(6, 10) - .3), -24); [add(W(6, 11, "Сағат") + k * .55, bell(330, 2.5), -14) for k in range(3)]; ding(W(6, 11, "Дзынь"), -7, 1320, 2.6)
# 7 twelve minutes
amb(S(7, 1) - .1, W(7, 1, "Гараждан"), birds, -25); add(W(7, 1, "аунасаң"), whoosh(.6), -13); add(W(7, 1, "аунасаң") + .8, thud(75, .4), -6); amb(W(7, 1, "Гараждан"), S(7, 2) - .1, engine_, -21); cough2(W(7, 1, "жөтеліп"), -9); amb(S(7, 3), W(7, 3, "Қолың"), scrub, -21); amb(S(7, 3), W(7, 3, "Қолың"), pour, -27); [add(S(7, 3) + rng.uniform(0, 5), pop(rng.uniform(500, 900)), -18) for _ in range(12)]; ticks(W(7, 3, "Он"), W(7, 3, "Қолың"), -17, .25)
def radio_(d): return fade(band(musicbox(d, .7), 500, 2500) + band(noise(d), 1500, 5000) * .02, .3, .6)
amb(S(7, 4) - .2, S(7, 5) - .1, radio_, -19); add(W(7, 4, "Екі"), whoosh(.3), -14); ding(W(7, 4, "қызығырақ"), -12); amb(S(7, 5), S(7, 8) - .5, lambda d: musicbox(d, 1.1), -26); add(W(7, 7, "қағазда") - .2, paper(), -13); ding(W(7, 7, "Екіншісі"), -13, 990)
amb(S(7, 8) - .2, S(7, 9), crowd_, -27); add(S(7, 8), whistle(.6), -15); add(W(7, 8, "Соңғы"), pop(), -12); ticks(W(7, 8, "Соңғы"), W(7, 8, "тебесің"), -14, .5); add(W(7, 8, "тебесің"), thud(95, .3), -2); add(W(7, 8, "Үлкен"), whoosh(1.0), -11); add(W(7, 8, "Қақпашы"), thud(140, .2), -7); add(W(7, 8, "торда"), band(noise(.35), 900, 4000) * np.exp(-tt(.35) / .1), -8); add(W(7, 8, "торда") + .2, whistle(.7), -13)
add(S(7, 9) - .1, crowd_(W(7, 10, "Кешке") - S(7, 9)), -17); add(S(7, 9), claps(W(7, 10, "Кешке") - S(7, 9), 120), -20); amb(W(7, 10, "Кешке"), S(7, 11), crickets, -28); [add(W(7, 10, "қағады") + k * .22, bell(1500, .12) + 0, -7) for k in range(3)]; add(W(7, 10, "Жираф"), thud(60, .5), -9); add(W(7, 10, "қағаз"), paper(), -13); add(S(7, 11) - .1, thud(75, .4), -10)
add(S(7, 13) - .2, whoosh(.5), -15); add(W(7, 13, "екеуің"), pop(), -13); add(W(7, 13, "Комментке"), pop(), -13); ding(W(7, 13, "Арнаға"), -14); add(TL['total'] + .25, sparkle(1.0), -10); ding(TL['total'] + .25, -9); ding(TL['total'] + 1.7, -14, 1760)
# music (music.py) and effects step back while somebody speaks, and come forward in the pauses
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'bai-music.wav', '-af', 'equalizer=f=2200:t=q:w=0.8:g=-4', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True); q = np.frombuffer(r.stdout, np.float32).reshape(-1, 2); mus = np.zeros((N, 2), np.float32); mus[:min(N, len(q))] = q[:N]
H = SR // 100; act = np.sqrt(np.convolve(voice ** 2, np.ones(H * 5) / (H * 5), 'same')[::H]) > VR * .06; g = np.zeros(len(act)); y = 0.0; ahead = 12
for k in range(len(act)): up = act[k:k + ahead].any(); y += (float(up) - y) * (.25 if up else .02); g[k] = y            # 0 = nobody speaks, 1 = speech (fades in 40 ms, out 0.5 s, looks 0.12 s ahead)
duck = np.interp(np.arange(N), np.arange(len(g)) * H, g); mus *= (VR / .1 * 10 ** ((-10 - 8.5 * duck) / 20))[:, None].astype(np.float32); sfx *= (10 ** (-3.5 * duck / 20)).astype(np.float32)
pan = np.stack([voice + sfx] * 2, 1) + mus; pan *= .8 / np.abs(pan).max()
def loud(af, *o): return subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', af, *o], input=pan.astype(np.float32).tobytes(), capture_output=True, check=True).stderr.decode()
t = loud('loudnorm=print_format=json', '-f', 'null', '-'); I = float(json.loads(t[t.rindex('{'):])['input_i'])      # one fixed gain for the whole video (no pumping), then a peak limiter
loud(f'volume={-15 - I:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=disabled', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', OUT + 'bai-audio.m4a')
def sp(a, b, x): q = slice(int(a * SR), int(b * SR)); return round(float(20 * np.log10(np.sqrt(np.mean(voice[q] ** 2)) / (np.sqrt(np.mean(x[q] ** 2)) + 1e-9))), 1)
for n, x in (('effects', sfx), ('music', mus.mean(1)), ('both', sfx + mus.mean(1))): low = sorted((sp(l['start'], l['end'], x), k) for k, l in LN.items()); print(n, 'voice above by dB, lowest:', low[:6], 'median', low[len(low) // 2][0])
print('total', N / SR, 'gain', round(-15 - I, 1))
