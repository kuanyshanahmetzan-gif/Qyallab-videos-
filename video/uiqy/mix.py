"""Voice + sound effects for «Егер сен ешқашан ұйықтамасаң ше?». Every effect is synthesised here (no downloads, no credits). Writes out/uiqy-audio.m4a."""
import os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/home/user/Qyallab-videos-/out/'; SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json'))); LN = {(l['scene'], l['idx']): l for l in TL['lines']}; SC = TL['scenes']
N = int((TL['total'] + 3.2) * SR); rng = np.random.default_rng(7)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'uiqy-voice.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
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
def meow(d=.5, f=620): t = tt(d); u = t / d; ph = 2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * u ** .8)) * (1 - .25 * u)) / SR; x = sum(np.sin(k * ph) / k ** (1.1 + .5 * abs(2 * u - 1)) for k in range(1, 9)); return fade(band(x, 500, 3200), .05, .18)
def tinkle(n=3): x = np.zeros(int(1.6 * SR)); [x.__setitem__(slice(int(k * .13 * SR), int(k * .13 * SR) + int(.9 * SR)), x[int(k * .13 * SR):int(k * .13 * SR) + int(.9 * SR)] + bell(2350 + 130 * (k % 2), .9) * (1 - .15 * k)) for k in range(n)]; return x
def steps(a, b, step=.3, db=-15, f=130):
    k = 0
    while a + k * step < b: add(a + k * step, thud(f + 12 * (k % 2), .12), db); k += 1
def snore(d=1.6): t = tt(d); return fade(band(noise(d), 90, 700) * (.35 + .65 * np.abs(np.sin(2 * np.pi * 17 * t))) * np.sin(np.pi * t / d), .15, .4)
def drip(d): return fade(band(noise(d), 1500, 6000), .2, .4)
def pot(): return bell(520, .7) + .8 * bell(830, .7)
def pluck(f, d=.5): t = tt(d); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (4 + 3 * k)) / k for k in range(1, 7))
def fire(d): x = band(noise(d), 100, 900) * .4; [x.__setitem__(slice(a, a + 500), x[a:a + 500] + band(rng.standard_normal(500), 900, 5000) * np.exp(-np.arange(500) / 90) * rng.uniform(.5, 2)) for a in rng.integers(0, max(1, len(x) - 600), int(d * 9))]; return fade(x, .3, .4)
def sheep(): t = tt(.7); ph = 2 * np.pi * np.cumsum(330 + 22 * np.sign(np.sin(2 * np.pi * 8 * t))) / SR; return fade(band(sum(np.sin(k * ph) / k for k in range(1, 10)) * (.6 + .4 * np.sin(2 * np.pi * 8 * t)), 500, 2600), .05, .2)
def lap(a, b, f, db): amb(a, b, f, db)
# 0 hook
add(0, whoosh(.5), -14); steps(0, 1.3, .13, -15); add(.7, tinkle(3), -15); amb(S(0, 2) - .1, S(0, 5) - .2, crickets, -30); steps(W(0, 2, "Ал"), E(0, 2) + .3, .2, -14); add(W(0, 2, "мысық"), tinkle(4), -14); add(W(0, 3, "мысықты"), meow(), -14); add(W(0, 3, "анаң") + .2, snore(), -17); add(S(0, 4) - .1, whoosh(.6), -12); add(W(0, 4, "Тоқташы"), tinkle(3), -13); ticks(S(0, 5), E(0, 5), -13, .14); add(S(0, 5) - .1, whoosh(1.0)[::-1], -12)
# 1 the deal
amb(S(1, 1), W(1, 1, "Ойынның") - .1, crickets, -28); [ding(W(1, 1, "Ойынның") + .1 + k * .22, -17, 1760 + 220 * (k % 3), .3) for k in range(8)]; add(S(1, 2) - .4, creak(.8), -17); [add(S(1, 4) + .4 + k * .65, pop(300 + 60 * k), -12) for k in range(3)]; ding(W(1, 4, "Сосын"), -12, 1480, .7); add(W(1, 4, "Жетпіс"), vanish(), -15); [add(W(1, 5, "Сонша") + k * .35, pop(420 + 80 * k), -12) for k in range(3)]
amb(S(1, 6) - .2, S(1, 12) + .3, crickets, -29); add(W(1, 6, "дауыс"), creak(1.2), -17); [add(S(1, 7) + k * .55, thud(110, .2), -15) for k in range(4)]; add(S(1, 7) + .2, creak(1.6), -18); add(W(1, 10, "Арбасынан") + .2, tinkle(3), -11); add(W(1, 10, "саған"), whoosh(.7), -12); add(W(1, 11, "Бірақ"), thud(55, .7), -10); add(W(1, 12, "қағып"), tinkle(4), -8); amb(W(1, 12, "Төмен"), S(2, 1) - .2, lambda d: band(noise(d), 200, 900) * (.6 + .4 * np.sin(2 * np.pi * .5 * tt(d))), -26)
# 2 first night
ticks(S(2, 1), W(2, 1, "Қой") - .1, -19); [add(W(2, 1, "Қой") + .2 + k * .75, sheep(), -17) for k in range(3)]; [add(W(2, 1, "Қой") + .1 + k * .3, pop(500), -18) for k in range(8)]; add(W(2, 1, "шаршап"), snore(1.4), -17); add(W(2, 2, "Денең"), sparkle(1.4), -14); add(W(2, 3, "Ура"), sparkle(1.0), -13); add(S(2, 4), creak(1.4), -10); steps(W(2, 5, "Анаң"), W(2, 5, "Анаң") + 1.1, .4, -18, 100); add(W(2, 5, "жауып"), paper(.5), -17); ticks(W(2, 5, "Сағат"), W(2, 5, "Ол"), -14); steps(W(2, 5, "Ол"), W(2, 5, "Сен") - .1, .5, -18, 95)
ding(W(2, 6, "бітірдің"), -11); [ding(W(2, 6, "Ойынның") + k * .24, -17, 1760 + 220 * (k % 3), .3) for k in range(8)]; [add(W(2, 6, "Тоңазытқышқа") + k * .4, thud(120, .2), -13) for k in range(6)]; amb(W(2, 6, "Оның"), S(2, 7) - .2, lambda d: np.sin(2 * np.pi * 100 * tt(d)) + .4 * np.sin(2 * np.pi * 200 * tt(d)), -27); amb(S(2, 7) - .1, S(3, 1) - .4, birds, -28); add(W(2, 9, "ашып") - .2, creak(.7), -14); ding(W(2, 9, "Қызуың"), -12)
# 3 king of the night
steps(W(3, 1, "Кезек"), E(3, 1), .45, -17); [add(W(3, 1, w), pop(300 + 80 * k), -12) for k, w in enumerate(("Кезек", "кептеліс", "«болмайды»"))]; amb(S(3, 2) - .2, S(3, 4) - .1, crickets, -30); [(add(W(3, 2, "Қақпада") + k, thud(95, .3), -8), add(W(3, 2, "Қақпада") + k + .45, thud(150, .2), -11)) for k in range(int(W(3, 2, "Есеп") - W(3, 2, "Қақпада") + .3))]; add(W(3, 2, "мысығы") + .3, meow(.45, 700), -15); add(W(3, 2, "Есеп"), whistle(.5), -16); add(S(3, 3) + .5, meow(.7, 520), -16); add(W(3, 3, "тағып"), tinkle(2), -10); add(W(3, 3, "Дың") + .1, tinkle(4), -6); add(W(3, 3, "Осы"), tinkle(3), -9)
steps(S(3, 4), W(3, 4, "Наубайшы") - .1, .45, -17); amb(W(3, 4, "Наубайшы"), S(3, 8) - .1, fire, -24); add(W(3, 4, "Наубайшы") + .3, thud(140, .2), -13); ding(W(3, 4, "пісіреді"), -13, 990); amb(S(3, 8), W(3, 8, "Такси") - .1, drip, -24); amb(W(3, 8, "Такси"), W(3, 8, "Сен") - .1, engine_, -25); amb(W(3, 8, "Сен"), S(3, 9) - .3, birds, -26); steps(S(3, 9), S(3, 9) + 1.3, .4, -17); amb(S(3, 9), S(4, 1) - .3, crickets, -30); add(S(3, 9) + .8, snore(1.5), -22)
# 4 something is wrong
[add(S(4, 1) + .9 + k * .2, pop(400 + 20 * k), -17) for k in range(12)]; ding(W(4, 1, "бес"), -12); amb(W(4, 1, "Таңертең"), S(4, 4) - .2, birds, -28); [add(S(4, 3) + .4 + k * .5, pop(240), -14) for k in range(3)]; add(W(4, 4, "Бәрі"), vanish(), -12); [add(W(4, 4, "Себебі") + k * .35, thud(170, .1), -15) for k in range(8)]; [add(W(4, 4, "Сен") + k * .37, thud(110, .2), -12) for k in range(6)]; add(W(4, 4, "баспадың") + .02, click(), -4); add(W(4, 4, "баспадың") + .15, buzzer(), -17)
add(W(4, 5, "Дәурен") + .3, pop(), -12); add(W(4, 5, "миллиметр"), thud(60, .4), -10); add(W(4, 5, "Өсу"), sparkle(1.2), -15); [add(W(4, 6, w), pop(260 + 60 * k), -11) for k, w in enumerate(("«мама»", "«апай»", "«рахмет»"))]; amb(S(4, 6), W(4, 6, "Мамаңа") - .1, murmur, -28); add(S(4, 9) - .3, paper(.8), -12); add(W(4, 9, "есі"), vanish(), -14); add(W(4, 9, "Мұны"), buzzer(), -14); ticks(S(4, 10), W(4, 10, "Кеше"), -14, .25); add(S(4, 10) + .8, snore(1.5), -21); add(W(4, 10, "Кеше"), pop(200), -13)
add(W(4, 11, "Дәурен") + .2, whoosh(.9), -13); add(W(4, 11, "Дәурен") + 1.6, whoosh(.9), -14); add(W(4, 11, "Бүкіл"), crowd_(2.0), -20); add(W(4, 13, "түс"), thud(50, .6), -11); amb(W(4, 13, "Түн", 1), S(5, 1) - .3, crickets, -28)
# 5 the quiet morning
ticks(S(5, 1), S(5, 2) - .3, -13); add(W(5, 1, "Жеті", 1), pop(300), -14); add(W(5, 1, "жарым"), pop(200), -13); add(S(5, 3) - .5, creak(1.2), -13); add(S(5, 4) + .4, snore(1.6), -20); [add(W(5, 4, "Кастрөлді") + .15 + k * .35, pot(), -8) for k in range(5)]; [add(W(5, 4, "Дәурен") + k * .19, pluck([146.8, 220, 196, 174.6, 220, 261.6, 220, 196][k % 8], .5), -12) for k in range(int((W(5, 4, "Анаң") - W(5, 4, "Дәурен")) / .19))]; add(W(5, 4, "Анаң") + .8, snore(1.6), -14); [add(S(5, 5) + .2 + k * .55, pluck([146.8, 196, 174.6][k % 3], .6), -20) for k in range(5)]
ticks(S(5, 6), W(5, 6, "Сен") - .1, -14, .3); add(W(5, 6, "дәптер"), paper(.4), -13); [add(t, paper(.35), -14) for t in (S(5, 7) - .3, W(5, 7, "Он", 1) - .1, W(5, 7, "Екі", 1) - .1)]; [add(t, tick(900), -22) for a, b in ((S(5, 7), W(5, 7, "Он", 1) - .4), (W(5, 7, "Он", 1), W(5, 7, "Екі", 1) - .4)) for t in np.arange(a, b, .17)]; [add(W(5, 8, "Сондықтан") + k * 1.1, heart_(), -14) for k in range(4)]; [add(S(5, 9) + k * 1.1, heart_(), -13) for k in range(3)]
# 6 the bell
[add(W(6, 1, "Қалтада") + k * .13, thud(180, .1), -12) for k in range(7)]; [add(W(6, 1, "Үстелде") + k * .16, tick(700), -13) for k in range(7)]; add(W(6, 1, "сыңғырлайды"), tinkle(4), -9); steps(S(6, 3), W(6, 3, "Бірақ"), .2, -14); add(W(6, 3, "секіреді"), whoosh(.5), -11); add(W(6, 3, "секіреді") + .3, tinkle(3), -13); add(W(6, 3, "емессің"), vanish(), -10); add(S(6, 4) - .1, whoosh(1.2), -13); add(S(6, 4) + .5, paper(.6), -14); add(W(6, 4, "жапырақ") + .3, band(noise(.7), 800, 5000) * np.exp(-tt(.7) / .18), -6); add(W(6, 4, "жапырақ") + .3, thud(70, .4), -9)
amb(S(6, 6), S(6, 7) - .1, fire, -25); add(W(6, 6, "таксиге"), tinkle(3), -11); steps(W(6, 6, "алып"), E(6, 6) + .2, .12, -15); amb(S(6, 7) - .1, S(6, 8) - .1, engine_, -25); add(S(6, 7) + .9, meow(.5, 600), -14); add(E(6, 7) - .3, meow(.4, 720), -15); amb(S(6, 8) - .1, W(6, 8, "Аспанның") - .1, engine_, -21); steps(S(6, 8), W(6, 8, "Аспанның"), .16, -15); [ding(S(6, 8) + .5 + k * .16, -13, 1980, .4) for k in range(2)]; amb(W(6, 8, "Аспанның"), W(6, 8, "Сен"), birds, -24); add(W(6, 8, "жерге") + .1, thud(120, .15), -15); add(W(6, 8, "қақпашыдай") + .6, tinkle(2), -14)
add(S(6, 9), whoosh(.6), -9); add(W(6, 9, "Сен"), whoosh(.7), -8); add(W(6, 9, "Есеп") - .1, thud(80, .4), -8); add(W(6, 9, "Есеп") + .2, meow(.4, 560), -15); add(E(6, 9) - .1, bell(1320, 3.0), -5); add(E(6, 9) + .05, bell(1980, 2.2), -13)
# 7 the collector
[add(S(7, 1) - .3 + k * .5, creak(.45), -20) for k in range(2)]; amb(S(7, 1), S(8, 1) - .4, lambda d: fade(band(noise(d), 150, 700) * (.6 + .4 * np.sin(2 * np.pi * .22 * tt(d))), 1, 1), -31); ding(W(7, 3, "Бұл"), -16, 990); ding(W(7, 4, "оянады"), -12); ticks(W(7, 4, "Бірақ"), S(7, 5) - .1, -15); add(W(7, 7, "Ыдысты"), pop(), -13); add(W(7, 7, "Сөмкемді"), pop(320), -13); add(W(7, 8, "Арбасынан") + .3, sparkle(1.8), -12); add(W(7, 8, "Арбасынан") + .1, bell(1100, 1.0) * .8, -15); [add(W(7, 8, "Жып") + k * 1.0, heart_(), -14) for k in range(2)]
# 8 morning
amb(S(8, 1), S(8, 3) - 1.4, birds, -28); steps(S(8, 1), S(8, 1) + 1.2, .4, -17, 100); add(W(8, 1, "жауып") - .2, paper(.6), -16); FALL = E(8, 2) + .15; add(FALL + .45, thud(75, .4), -9); add(FALL + .5, pop(700), -12); add(FALL + 1.2, sparkle(1.4), -12); add(S(8, 5), sparkle(1.0), -14); amb(S(8, 4), S(8, 7) - .2, birds, -28); add(W(8, 6, "Ал"), sparkle(.9), -15); ticks(S(8, 7), W(8, 7, "Бірақ") - .1, -17); amb(W(8, 7, "Бірақ"), W(8, 7, "сөмкеңді") - .1, drip, -26); add(W(8, 7, "сөмкеңді") + .4, band(np.sign(np.sin(2 * np.pi * 90 * tt(.5))) * noise(.5), 1200, 5000), -17); ding(W(8, 7, "сөмкеңді") + .6, -14); add(W(8, 7, "Ал", 1) + .5, snore(1.6), -20)
add(W(8, 8, "тоғыз"), pop(), -11); [add(W(8, 8, w), pop(320 + 80 * k), -12) for k, w in enumerate(("өсесің", "есте", "түс"))]; amb(W(8, 8, "Ал"), S(8, 11), crickets, -29); add(S(8, 9), creak(1.5), -18); add(S(8, 9) + 1.0, tinkle(2), -14); add(S(8, 11) - .1, whoosh(.4), -10); add(W(8, 11, "ЖО"), thud(55, .6), -9); add(W(8, 12, "Комментке"), pop(), -13); ding(W(8, 12, "Арнаға"), -14); add(TL['total'] + .25, sparkle(1.0), -10); ding(TL['total'] + .25, -9); ding(TL['total'] + 1.7, -14, 1760)
# music (music.py) and effects step back while somebody speaks, and come forward in the pauses
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'uiqy-music.wav', '-af', 'equalizer=f=2200:t=q:w=0.8:g=-4', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True); q = np.frombuffer(r.stdout, np.float32).reshape(-1, 2); mus = np.zeros((N, 2), np.float32); mus[:min(N, len(q))] = q[:N]
H = SR // 100; act = np.sqrt(np.convolve(voice ** 2, np.ones(H * 5) / (H * 5), 'same')[::H]) > VR * .06; g = np.zeros(len(act)); y = 0.0; ahead = 12
for k in range(len(act)): up = act[k:k + ahead].any(); y += (float(up) - y) * (.25 if up else .02); g[k] = y            # 0 = nobody speaks, 1 = speech (fades in 40 ms, out 0.5 s, looks 0.12 s ahead)
duck = np.interp(np.arange(N), np.arange(len(g)) * H, g); mus *= (VR / .1 * 10 ** ((-10 - 8.5 * duck) / 20))[:, None].astype(np.float32); sfx *= (10 ** (-3.5 * duck / 20)).astype(np.float32)
pan = np.stack([voice + sfx] * 2, 1) + mus; pan *= .8 / np.abs(pan).max()
def loud(af, *o): return subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', af, *o], input=pan.astype(np.float32).tobytes(), capture_output=True, check=True).stderr.decode()
t = loud('loudnorm=print_format=json', '-f', 'null', '-'); I = float(json.loads(t[t.rindex('{'):])['input_i'])      # one fixed gain for the whole video (no pumping), then a peak limiter
loud(f'volume={-15 - I:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=disabled', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', OUT + 'uiqy-audio.m4a')
def sp(a, b, x): q = slice(int(a * SR), int(b * SR)); return round(float(20 * np.log10(np.sqrt(np.mean(voice[q] ** 2)) / (np.sqrt(np.mean(x[q] ** 2)) + 1e-9))), 1)
for n, x in (('effects', sfx), ('music', mus.mean(1)), ('both', sfx + mus.mean(1))): low = sorted((sp(l['start'], l['end'], x), k) for k, l in LN.items()); print(n, 'voice above by dB, lowest:', low[:6], 'median', low[len(low) // 2][0])
print('total', N / SR, 'gain', round(-15 - I, 1))
