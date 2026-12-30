"""Voice + sound effects for «Егер кез келген затқа айнала алсаң ше?». Every effect is synthesised here (no downloads, no credits). Writes out/artqa-audio.m4a."""
import os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/home/user/Qyallab-videos-/out/'; SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json'))); LN = {(l['scene'], l['idx']): l for l in TL['lines']}; SC = TL['scenes']
N = int((TL['total'] + 3.2) * SR); rng = np.random.default_rng(7)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'artqa-voice.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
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
def fade(x, a=0.02, b=0.1): n = len(x); e = np.ones(n); i, j = min(n, max(1, int(a * SR))), min(n, max(1, int(b * SR))); e[:i] = np.linspace(0, 1, i); e[-j:] *= np.linspace(1, 0, j); return x * e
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
def puff():
    """Aibek changes: a soft burst with a rising twinkle"""
    x = np.zeros(int(1.0 * SR)); t = tt(.35); a = band(noise(.35), 200, 2600) * np.exp(-t / .07); x[:len(a)] += a * 1.2; s = sparkle(.9); x[:len(s)] += s[:len(x)] * .5; p_ = pop(420); x[:len(p_)] += p_; return x
def boing(f=170, d=.6): t = tt(d); return fade(np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-t * 6)) + 40 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 5)) / SR) * np.exp(-t * 5), .005, .1)
def honk(): t = tt(.35); return fade(sum(np.sin(2 * np.pi * f * k * t) / k for f in (392, 494) for k in (1, 2, 3, 4)), .01, .06)
def squeak(): t = tt(.22); return fade(np.sin(2 * np.pi * np.cumsum(900 + 1500 * np.sin(np.pi * t / .22)) / SR), .01, .04)
def cash(): x = np.zeros(int(1.0 * SR)); a = bell(1980, .8); x[:len(a)] += a; b_ = band(noise(.2), 500, 5000) * np.exp(-tt(.2) / .05); x[int(.1 * SR):int(.1 * SR) + len(b_)] += b_ * 2; return x
def coinr(d): t = tt(d); return fade(np.sin(2 * np.pi * 2300 * t) * (.4 + .6 * np.sin(2 * np.pi * 9 * t) ** 2) + .5 * np.sin(2 * np.pi * 3470 * t) * np.sin(2 * np.pi * 9 * t) ** 2, .05, .2)
def lick(): t = tt(.35); return band(noise(.35), 300, 1800) * np.sin(np.pi * t / .35) * (.6 + .4 * np.sin(2 * np.pi * 34 * t))
def slam(): return bang()
P = puff
PR = {2: LN[(3, 6)]['end'] + .3, 3: LN[(4, 2)]['end'] + .2, 4: LN[(4, 6)]['end'] + .15, 5: W(4, 9, "басты", 0) + .05, 6: W(4, 9, "басты", 1) + .05, 7: W(4, 9, "басты", 2) + .05, 8: LN[(5, 4)]['end'] + .2, 9: TL['scenes'][9]['start'] - .75, 10: LN[(10, 3)]['end'] + .2, 11: LN[(10, 5)]['end'] + .15}
def snap():
    """the button: a dry snap with a small metal ring"""
    x = np.zeros(int(.7 * SR)); a = bang() * .5; x[:len(a)] += a[:len(x)]; b = tick(1300) * 1.6; x[:len(b)] += b; q = int(.09 * SR); c = tick(800); x[q:q + len(c)] += c; e = bell(2100, .6) * .35; x[:len(e)] += e; return x
def tape(d):
    """a cassette running backwards"""
    t = tt(d); u = t / d; f = 500 + 2600 * np.sin(np.pi * u) * (1 + .25 * np.sin(2 * np.pi * 9 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; return fade(np.sin(ph) * .5 * (.6 + .4 * np.sin(2 * np.pi * 23 * t)) + band(noise(d), 900, 5200) * .7 * (.5 + .5 * np.sin(2 * np.pi * 15 * t)), .04, .12)
def press(t, d=0, db=-4): add(t, snap(), db); d and add(t + .4, tape(d), -11)
def zing(): t = tt(1.0); return np.sin(2 * np.pi * 3100 * t) * np.exp(-t * 5) + band(noise(1.0), 3000, 9000) * np.exp(-t / .12)
def smash(t, db=-6): add(t, zing(), db); add(t + .03, bang(), db - 3); [add(t + .12 + k * .09, bell(2400 + 330 * (k * 3 % 5), .25), db - 10) for k in range(6)]
def gone(t, db=-11): add(t, sparkle(1.4), db); add(t + .1, vanish(), db - 5)
def knock(t, db=-4): add(t, thud(150, .22), db); add(t, band(noise(.12), 300, 2200) * np.exp(-tt(.12) / .02), db - 3)
def roost(d=1.0, k=1.0): t = tt(d); u = t / d; f = 520 * k * (1 + .5 * np.sin(np.pi * u ** .6) + .06 * np.sin(2 * np.pi * 30 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; return fade((np.sin(ph) + .6 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * (np.sin(np.pi * np.clip(u * 3, 0, 3)) ** 2 * .7 + .3), .03, .15)
# 1
smash(.55, -4); press(W(1, 1, "артқа") + .1, 0, -5); add(W(1, 1, "артқа") + .15, tape(.75), -8); add(W(1, 1, "алсаң"), P(), -8); press(W(1, 1, "бір") + .2, 0, -7); [gone(W(1, 1, "жоқ", k), -14) for k in range(3)]; add(E(1, 1) + .1, whoosh(.5), -12); [add(W(1, 2, "неше") + k * .1, tick(900), -14) for k in range(4)]; [add(S(1, 3) - .2 + k * .07, pop(300 + 40 * k), -12) for k in range(8)]; add(W(1, 3, "астына") - .1, whoosh(.5), -11); add(W(1, 3, "Тоғыз"), thud(60, .5), -5); amb(S(1, 4) - .1, S(1, 5) - .3, crowd_, -15); add(S(1, 5) - .2, tape(1.2), -9)
# 2
amb(S(2, 1) - .6, S(2, 2) - .3, birds, -26); add(S(2, 1) - .7, paper(.4), -10); add(W(2, 2, "печеньенің"), pop(400), -12); add(W(2, 2, "бар") + .1, zing()[: int(.3 * SR)] * .5, -16); add(W(2, 2, "жоқ") - .1, P(), -8); amb(W(2, 2, "Ішінде", 1), W(2, 2, "түймелер") + .4, lambda d: scrub(d) * .5, -19); [add(W(2, 2, w), pop(350), -13) for w in ("ине", "жіп", "түймелер")]; add(W(2, 3, "алданамын"), drip(.5), -22); ding(W(2, 4, "бөтен"), -13); add(W(2, 4, "Үлкен"), pop(200), -11); add(W(2, 4, "Қызыл"), sparkle(1.0), -13); [add(W(2, 4, "Қолға") + k * .75, heart_(), -10) for k in range(3)]; add(W(2, 4, "есептегіш"), click(), -8); ding(W(2, 4, "бір"), -10, 980); add(W(2, 5, "Кейін") - .1, thud(48, .8), -5)
# 3
amb(S(3, 1) - .2, S(3, 2) - .3, murmur, -27); add(E(3, 2) + .15, P(), -5); ticks(S(3, 3), W(3, 3, "Тіпті") - .1, -16, .6); add(W(3, 3, "көгершін"), flutter(.9), -14); add(W(3, 4, "мұртым"), boing(), -11); amb(S(3, 5) - .2, W(3, 5, "Мұндай") + .6, crowd_, -13); add(W(3, 5, "Ерлан") + .4, slam(), -7); add(W(3, 5, "армандайды"), whoosh(.7), -14); press(PR[2], S(3, 7) - .4 - PR[2] - .42); add(W(3, 8, "ағай") - .1, sparkle(.8), -13); add(W(3, 9, "Ерлан"), pop(420), -12); add(W(3, 10, "екі") - .1, click(), -9); amb(W(3, 10, "жылаған") - .6, W(3, 10, "Сен") + 1.6, lambda d: fade(np.sin(2 * np.pi * np.cumsum(430 + 60 * np.sin(2 * np.pi * 1.6 * tt(d))) / SR) * np.clip(np.sin(2 * np.pi * 1.6 * tt(d)), 0, 1) ** 2, .2, .3), -25); add(W(3, 10, "Сен") - .1, creak(.9), -13)
# 4
steps(W(4, 1, "Айбектің"), W(4, 1, "Келесі") - .2, .19, -13); add(W(4, 1, "Келесі"), scrub(.9), -14); add(S(4, 2) - .1, buzzer(), -13); press(PR[3], S(4, 3) - .1 - PR[3] - .4); add(S(4, 3), sparkle(.9), -12); add(S(4, 4) - .1, claps(1.0), -14); add(S(4, 5) - .2, whistle(), -14); steps(S(4, 5) + 1.0, W(4, 5, "тепті") - .1, .2, -12); add(W(4, 5, "тепті"), thud(95, .3), -4); add(W(4, 5, "тепті") + .1, whoosh(.9), -11); smash(E(4, 5) - .12, -3); press(PR[4], S(4, 7) + .1 - PR[4] - .4); steps(S(4, 8), W(4, 8, "тепті") - .1, .2, -13); add(W(4, 8, "тепті"), thud(95, .3), -5); add(W(4, 8, "Гол") - .05, crowd_(2.4), -8); ding(W(4, 8, "Терезе"), -13); amb(S(4, 9) - .2, S(4, 10) - .3, birds, -28); [add(W(4, 9, "бітті", k) - .5, lick(), -11) for k in (0, 1)]; [press(PR[k]) for k in (5, 6, 7)]; [add(PR[k] + .1, tape(.3), -12) for k in (5, 6, 7)]; [add(S(4, 10) + .3 + k * .16, pop(300 + 80 * k), -11) for k in range(4)]; add(W(4, 10, "төледім"), cash(), -10); add(S(4, 11) - .1, scrub(.4), -16); add(W(4, 11, "данышпан"), sparkle(1.1), -12); ticks(W(4, 11, "Тағы"), S(5, 1) - .5, -12, .25)
# 5
amb(S(5, 1) - .6, S(5, 4) - .3, birds, -27); add(W(5, 1, "Шашымды") - .1, whoosh(.3), -13); add(W(5, 1, "қидым") + .2, boing(), -10); amb(W(5, 2, "газон"), E(5, 2) + .3, lambda d: engine_(d), -17); add(W(5, 3, "жоқ") + .1, crunch(), -7); steps(W(5, 3, "үндемей"), S(5, 4) - .4, .5, -14); add(W(5, 4, "Түймені") - .1, whoosh(.3), -13); ding(W(5, 4, "секундты"), -13); press(PR[8], S(5, 5) - .15 - PR[8] - .4); add(S(5, 6) - .1, sparkle(.8), -13); ding(W(5, 7, "нағыз"), -12, 880); amb(S(5, 8) - .2, E(5, 8) + .3, crickets, -30); [add(W(5, 8, "неге") + k * .8, heart_(), -11) for k in range(2)]; add(W(5, 8, "Есептегіште"), click(), -9)
# 6
add(S(6, 1) - 1.2, P(), -9); add(S(6, 2) - .1, P(), -10); [add(S(6, 3) + .15 + k * .2, bell(1500 + 120 * k, .3), -14) for k in range(3)]; add(W(6, 4, "Сол") - .1, thud(60, .4), -7); add(W(6, 4, "өз"), whoosh(.6), -12); [add(S(6, 5) - .1 + k * .2, thud(110, .25), -8) for k in range(3)]; steps(S(6, 6) - .2, W(6, 6, "Тұтқаны") - .1, .55, -13); add(W(6, 6, "Тұтқаны") + .3, click(), -10); amb(W(6, 6, "Есіктің"), S(7, 1) - .4, lambda d: fade(band(noise(d), 1800, 6500) * np.abs(np.sin(2 * np.pi * 3.1 * tt(d))), .1, .1), -19); add(S(7, 1) - .6, creak(.6), -9)
# 7
add(S(7, 1) - .1, slam(), -5); [add(S(7, k) - .25, whoosh(.35), -12) for k in (2, 3, 4, 5, 6)]; [add(W(7, k, w), P(), -11) for k, w in ((2, "апа"), (3, "көп"), (4, "директор"))]; add(W(7, 6, "Ал"), thud(60, .4), -8); add(W(7, 7, "өшірмейді"), buzzer(), -17); add(W(7, 7, "артта"), whoosh(.6), -12); [add(W(7, 7, "Әр") + k * .3, snap(), -14) for k in range(7)]; [add(W(7, 8, "Мұнда") + k * .1, pop(300 + 40 * k), -14) for k in range(8)]; ding(W(7, 8, "Бәрі"), -12); add(S(7, 9) - .2, buzzer(), -14); add(W(7, 9, "есептегіште"), tape(.8), -12); ding(W(7, 9, "бір"), -11, 980); [add(W(7, 9, w), thud(80, .3), -9) for w in ("жеті", "артық")]; add(E(7, 9) + .3, whoosh(.9), -11); [add(S(7, 10) - .1 + k * .9, heart_(), -10) for k in range(4)]; add(S(7, 11) - .2, thud(45, .9), -6)
# 8
ding(W(8, 1, "көмекші"), -10); add(S(8, 2) - .1, paper(.4), -11); [add(W(8, 2, w) - .1, whoosh(.35), -13) for w in ("Екілік", "Мүлт", "Үш", "Ашушаң")]; ticks(S(8, 3) - .2, W(8, 3, "Дәптерде") - .1, -12, .2); [add(W(8, 3, "Дәптерде") + .3 + k * .16, scrub(.12), -15) for k in range(10)]; add(W(8, 3, "көп"), buzzer(), -15); add(W(8, 3, "Нан"), whoosh(.7), -12); smash(W(8, 3, "терезесіне") + .1, -6); [add(W(8, 3, "Ыдыс") + .2 + k * .45, squeak(), -17) for k in range(4)]; [add(W(8, 3, "Жалап") + k * .3, lick(), -10) for k in range(3)]; [knock(S(8, 4) - .5 + k * .16, -7) for k in range(2)]; ding(S(8, 5) - .1, -9, 1760, 1.0); ding(S(8, 5) + .3, -9, 1400, 1.2); add(W(8, 5, "тоңазытқышқа") - .1, slam(), -9); amb(W(8, 5, "Ол") - .3, S(8, 6) - .3, lambda d: hum(d) if False else fade(np.sin(2 * np.pi * 100 * tt(d)) + .5 * np.sin(2 * np.pi * 200 * tt(d)), .1, .2), -28); add(E(8, 7) + .2, P(), -8)
# 9
add(S(9, 1) - .2, whoosh(.4), -12); ding(W(9, 2, "апам"), -13, 880); [add(S(9, 4) + k * .85, heart_(), -13) for k in range(4)]; amb(S(9, 5), S(9, 6) - .2, murmur, -24); add(W(9, 7, "жеті"), P(), -8); ticks(S(9, 8), W(9, 8, "Табылғаны") - .1, -13, .5); steps(W(9, 8, "Табылғаны"), S(9, 9) - .4, .11, -9); amb(W(9, 8, "Айбек"), S(9, 9) - .3, crowd_, -14); add(E(9, 8) + .9, meow(.4), -13); add(S(9, 9) - .1, whoosh(1.4), -10); add(W(9, 9, "Шамнан") + .3, pot(), -8); add(W(9, 9, "Шамнан") + .4, boing(), -11); add(W(9, 9, "Мысықтың") + .25, meow(.7), -6); add(W(9, 9, "Енді"), whoosh(1.8), -13); [add(W(9, 9, "Ал") + k * .7, heart_(), -7) for k in range(5)]; add(E(9, 9) - .1, thud(70, .4), -5); press(PR[9])
# 10
add(PR[9] + .35, whoosh(.7), -9); amb(S(10, 1), E(10, 1), birds, -27); add(S(10, 3) - .2, whoosh(.3), -11); press(PR[10]); add(PR[10] + .4, whoosh(.6), -9); add(S(10, 5) - .15, whoosh(.3), -11); press(PR[11]); add(PR[11] + .35, whoosh(.5), -9); [add(W(10, 7, w, k), thud(85, .3), -7) for w, k in (("Сейсенбі", 0), ("сейсенбі", 1), ("сейсенбі", 2))]; ticks(W(10, 7, "Және"), W(10, 7, "сейсенбі", 2) - .1, -13, .3); [add(W(10, 7, "Күн") + k * .92, whoosh(.8), -13) for k in range(4)]; add(W(10, 7, "Әтеш") + .2, roost(1.1), -12); add(W(10, 7, "қарлығып") + .3, cough(), -9); add(W(10, 7, "қарлығып") + .75, cough(), -11); add(S(10, 8) + .1, sparkle(.8), -15); [add(W(10, 8, w), P(), -7) for w in ("Отыз", "Елу", "Жетпіс")]; amb(W(10, 8, "Отыз"), W(10, 8, "Аялдамада"), crowd_, -18); amb(W(10, 8, "Автобуста") - .1, S(10, 9) - .3, engine_, -20); add(W(10, 8, "үстінде"), honk(), -12); amb(S(10, 9), S(10, 12) - .4, lambda d: engine_(d), -29); [add(S(10, 11) + .15 + k * .32, pop(260 + 30 * (k % 8)), -14) for k in range(14)]; add(W(10, 11, "ең"), boing(), -11); amb(S(10, 12) - .3, S(10, 13), murmur, -26); amb(S(10, 13), S(10, 14) - .3, crowd_, -17); add(E(10, 14) + .05, P(), -8); amb(S(10, 15), S(10, 16) - .1, lambda d: buzz(d) * np.linspace(.3, 1, int(d * SR))[:len(buzz(d))], -21); [add(W(10, 15, "тоқсан") - 1.6 + k * .4, click(), -11) for k in range(4)]; add(W(10, 15, "тоқсан"), thud(50, .7), -4); add(S(10, 16) - .15, bang(), -6); [add(S(10, 17) + k * .95, heart_(), -8) for k in range(8)]
# 11
add(S(11, 1) - .5, creak(.7), -9); amb(S(11, 1) - .3, S(11, 2) - .3, murmur, -30); [add(S(11, 2) + k * .8, heart_(), -10) for k in range(10)]; add(S(11, 3) - .1, thud(45, .7), -6); add(E(11, 3) + .15, thud(40, 1.2), -3); ticks(S(11, 4) - .2, W(11, 5, "Сосын") - .3, -19, 1.0); add(W(11, 5, "жапты") - 1.1, creak(1.2), -17); add(W(11, 5, "жапты") + .35, click(), -10); [add(W(11, 6, "алақанында") + k * 1.0, heart_(), -11) for k in range(6)]
# 12
add(S(12, 1) - .3, whoosh(.3), -11); add(S(12, 1) - .05, thud(80, .3), -5); [add(W(12, 3, "Дәл", 1) + .2 + k * .045, tick(1100 + 8 * k), -19) for k in range(52)]; add(W(12, 3, "Жүзінші"), thud(45, 1.0), -4); add(S(12, 5) - .2, whoosh(.6), -13); add(W(12, 5, "Содан") + 1.1, buzzer(), -20); [add(S(12, 7) + k * .14, crunch(), -18) for k in range(11)]; steps(W(12, 7, "Бір", 0), W(12, 7, "Бір", 1) - .2, .32, -15); add(W(12, 7, "Бір", 1) + .4, whoosh(1.0), -13); add(W(12, 7, "Бір", 1) + 1.45, pour(.6), -9); ticks(W(12, 7, "Бір", 2), W(12, 7, "Бәрібір") - .2, -13, .25); add(W(12, 7, "Бәрібір") - .1, whoosh(.5), -12); amb(W(12, 8, "апасы"), W(12, 8, "қуйған" if False else "құйған") + .3, pour, -18); amb(S(12, 10), S(13, 1) - .3, lambda d: fade(band(noise(d), 80, 350), .3, .4), -30); add(W(12, 10, "Сондықтан"), creak(1.0), -16)
# 13
amb(S(13, 1), S(13, 3) - .4, lambda d: pour(d) * (.35 + .65 * (np.sin(2 * np.pi * .45 * tt(d)) > -.2)), -25); add(W(13, 1, "Жоқ") - .05, P(), -10); [add(W(13, 1, "Жүз") + k * .06, bell(1500 + 90 * (k * 5 % 9), .4), -20) for k in range(16)]; [add(S(13, 2) - .1 + k * .12, bell(1700 + 60 * (k % 4), .35), -16) for k in range(12)]; [add(W(13, 2, w), pot() if k == 1 else pop(330 + 60 * k), -13) for k, w in enumerate(("банка", "кәстрөл", "гүл", "сабын"))]; [add(W(13, 2, "Әрқайсысына") + .75 + k * .4, drip(.12) + 0, -10) for k in range(2)]; [add(W(13, 2, "Әрқайсысына") + .75 + k * .4, bell(2300, .3), -14) for k in range(2)]; [add(S(13, 5) - .3 + k * 1.05, heart_(), -11) for k in range(4)]; add(W(13, 5, "Басқаннан") - .4, thud(130, .2), -8); ticks(S(13, 8) - .2, S(13, 9) - .5, -16, .25); ding(W(13, 8, "керек"), -14, 880); add(S(13, 9) - .7, lick(), -14); add(S(13, 11) + 1.2, sparkle(1.4), -11); add(S(13, 11) + 2.2, sparkle(1.4), -13)
# 14
ding(S(14, 1) - .05, -9); add(W(14, 1, "мойындасаң"), sparkle(.9), -14); amb(W(14, 2, "Алдымен"), S(14, 3) - .3, drip, -25); steps(S(14, 3) - .1, S(14, 4) - .4, .17, -13); amb(S(14, 4), S(14, 7) - .4, crickets, -32); add(W(14, 5, "Оны") - .1, whoosh(.3), -12); amb(W(14, 5, "газон"), E(14, 5) + .5, engine_, -17); amb(S(14, 6), W(14, 6, "Күлді"), crowd_, -20); gone(W(14, 6, "болып")); [add(W(14, 6, "Онымен") + .3 + k * .1, pop(300 + 50 * (k * 3 % 11)), -14) for k in range(20)]; ticks(S(14, 7), W(14, 7, "Күн") - .2, -18, .8); add(W(14, 7, "Ол"), whoosh(1.0), -14); amb(W(14, 7, "Күн"), S(14, 9) - .3, birds, -25); add(W(14, 8, "бүгін"), paper(.5), -8); add(S(14, 9) - .1, claps(2.0), -13); add(W(14, 10, "төледі") - .5, cash(), -11); [gone(W(14, 10, "Үш") + k * .25, -14) for k in range(3)]; steps(W(14, 10, "Сосын"), S(14, 11) - .4, .32, -15); add(S(14, 12) - .2, P(), -10); add(W(14, 14, "соғылып"), slam(), -5); add(W(14, 14, "соғылып") + .1, boing(), -11); gone(W(14, 14, "соғылып") + .6); ticks(E(14, 16), S(14, 17) - .1, -13, .2); add(S(14, 17) - .25, P(), -12); ding(S(14, 18) - .1, -10); gone(S(14, 19) + .5); add(W(14, 19, "Терең"), whoosh(1.0), -14); [add(W(14, 19, "Айбек") + k * .8, heart_(), -11) for k in range(5)]; add(W(14, 21, "Көгершін"), flutter(.8), -13); add(W(14, 22, "әже"), boing(), -11); amb(S(14, 23) - .1, W(14, 23, "Ұялшақ"), crowd_, -15); add(W(14, 23, "партадан") + .4, slam(), -7); gone(W(14, 23, "ақырын"), -10)
# 15
amb(W(15, 1, "есептегіш"), W(15, 1, "Тоқсан"), lambda d: scrub(d) * .5, -19); [add(W(15, 1, w), click(), -7) for w in ("Тоқсан", "Елу", "Он", "Үш", "Екі", "Бір")]; add(W(15, 1, "Бір") + .35, thud(50, .8), -5); add(S(15, 3) - .2, tape(.9), -11); add(W(15, 3, "біреу"), thud(45, .8), -6); add(W(15, 6, "Сен"), thud(45, .9), -8); [knock(LN[(15, 7)]['end'] + .45 + k * .45, -1) for k in range(3)]; [add(S(15, 8) - .3 + k * .11, bell(2500 + 200 * (k % 2), .12), -15) for k in range(22)]; add(W(15, 8, "артта"), whoosh(.9), -12); add(S(15, 9) - .6, creak(.8), -13); [add(S(15, 9) + k * .9, heart_(), -14) for k in range(6)]; [knock(E(15, 9) + .4 + k * .2, -6) for k in range(2)]; add(W(15, 10, "Екінші") - .15, whoosh(.4), -12); [add(W(15, 10, "есік") + k * .07, tick(1500), -14) for k in range(7)]; add(W(15, 10, "Ал") - .1, whoosh(.4), -13); ding(W(15, 10, "Арнаға"), -11); add(TL['total'] + .25, sparkle(1.0), -10)
# music (music.py) and effects step back while somebody speaks, and come forward in the pauses
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'artqa-music.wav', '-af', 'equalizer=f=2200:t=q:w=0.8:g=-4', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True); q = np.frombuffer(r.stdout, np.float32).reshape(-1, 2); mus = np.zeros((N, 2), np.float32); mus[:min(N, len(q))] = q[:N]
H = SR // 100; act = np.sqrt(np.convolve(voice ** 2, np.ones(H * 5) / (H * 5), 'same')[::H]) > VR * .06; g = np.zeros(len(act)); y = 0.0; ahead = 12
for k in range(len(act)): up = act[k:k + ahead].any(); y += (float(up) - y) * (.25 if up else .02); g[k] = y            # 0 = nobody speaks, 1 = speech (fades in 40 ms, out 0.5 s, looks 0.12 s ahead)
duck = np.interp(np.arange(N), np.arange(len(g)) * H, g); mus *= (VR / .1 * 10 ** ((-10 - 8.5 * duck) / 20))[:, None].astype(np.float32); sfx *= (10 ** (-3.5 * duck / 20)).astype(np.float32)
pan = np.stack([voice + sfx] * 2, 1) + mus; pan *= .8 / np.abs(pan).max()
def loud(af, *o): return subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', af, *o], input=pan.astype(np.float32).tobytes(), capture_output=True, check=True).stderr.decode()
t = loud('loudnorm=print_format=json', '-f', 'null', '-'); I = float(json.loads(t[t.rindex('{'):])['input_i'])      # one fixed gain for the whole video (no pumping), then a peak limiter
loud(f'volume={-15 - I:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=disabled', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', OUT + 'artqa-audio.m4a')
def sp(a, b, x): q = slice(int(a * SR), int(b * SR)); return round(float(20 * np.log10(np.sqrt(np.mean(voice[q] ** 2)) / (np.sqrt(np.mean(x[q] ** 2)) + 1e-9))), 1)
for n, x in (('effects', sfx), ('music', mus.mean(1)), ('both', sfx + mus.mean(1))): low = sorted((sp(l['start'], l['end'], x), k) for k, l in LN.items()); print(n, 'voice above by dB, lowest:', low[:6], 'median', low[len(low) // 2][0])
print('total', N / SR, 'gain', round(-15 - I, 1))
