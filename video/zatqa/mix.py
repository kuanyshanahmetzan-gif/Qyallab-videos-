"""Voice + sound effects for «Егер кез келген затқа айнала алсаң ше?». Every effect is synthesised here (no downloads, no credits). Writes out/zatqa-audio.m4a."""
import os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/home/user/Qyallab-videos-/out/'; SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json'))); LN = {(l['scene'], l['idx']): l for l in TL['lines']}; SC = TL['scenes']
N = int((TL['total'] + 3.2) * SR); rng = np.random.default_rng(7)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'zatqa-voice.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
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
# 1
add(0, whoosh(.5), -14); [add(W(1, 0, w) - .05, P(), -9) for w in ("кез", "затқа", "айнала", "ше")]; add(E(1, 0) + .1, P(), -8); add(S(1, 1) - .2, whoosh(.4), -13); add(W(1, 1, "Дәл") - .15, whoosh(.35), -13); [add(W(1, 1, w), thud(90, .3), -9) for w in ("Үш", "екі", "бір")]; add(E(1, 1) - 2.95, pop(500), -15); add(E(1, 1) + .25, sneeze(), -4); add(S(1, 2) - .15, whoosh(.4), -11); steps(W(1, 2, "Жаман"), W(1, 2, "отырғалы") - .3, .33, -14, 90); add(W(1, 2, "отырғалы") - .3, whoosh(1.2)[::-1], -13); add(W(1, 2, "Одан") - .1, thud(55, .5), -10); add(W(1, 2, "кім"), vanish(), -13); add(S(1, 3) - .2, boing(), -9); ticks(S(1, 4) - .1, S(2, 1) - .2, -14, .25); add(S(1, 4) - .3, whoosh(.7), -12)
# 2
amb(S(2, 1), E(2, 2), birds, -27); add(S(2, 1) + .7, snore(1.3), -20); add(W(2, 2, "жастық"), pop(420), -13); add(E(2, 2) + .22, P(), -7); [add(W(2, 3, w), pop(300 + 70 * k), -11) for k, w in enumerate(("қолы", "аяғы", "бүгінгі"))]; add(W(2, 3, "бүгінгі") + .1, sparkle(.9), -14); ticks(W(2, 3, "Тура"), S(2, 4) - .3, -12, .16)
[add(E(2, 3) + .25 + k * .605, thud(130, .25), -6) for k in range(4)]; [add(E(2, 3) + .25 + k * .605, band(noise(.2), 300, 1800) * np.exp(-tt(.2) / .05), -10) for k in range(4)]; add(E(2, 5) + .1, P(), -7); add(S(2, 6) + .3, tinkle(2), -13); ding(W(2, 6, "атыңды"), -13); add(W(2, 6, "Өз", 1), creak(.9), -20)
# 3
amb(S(3, 1), W(3, 1, "Айбек") - .1, lambda d: fade(np.sin(2 * np.pi * 1900 * tt(d)) * (np.sin(2 * np.pi * 22 * tt(d)) > 0) + .3 * noise(d), .02, .2), -21); steps(S(3, 1), W(3, 1, "Айбек") - .1, .18, -14); amb(W(3, 1, "Айбек"), S(3, 2) - .2, murmur, -30); add(W(3, 1, "Алдында"), paper(.4), -13); [add(W(3, 1, "жауап") + k * .05, pop(400 + 30 * k), -18) for k in range(10)]; add(W(3, 2, "бес"), sparkle(.8), -13); add(E(3, 2) + .1, P(), -7); add(E(3, 2) + .7, tick(700), -10)
add(W(3, 3, "алды") - .2, whoosh(.35), -13); [add(W(3, 3, "Айбек", 1) + k * .13, scrub(.12), -15) for k in range(16)]; amb(W(3, 3, "қол") - .2, S(3, 4) - .3, lambda d: scrub(d) * .8, -14); add(S(3, 4) - .25, buzzer(), -14); add(W(3, 6, "ұшын"), whoosh(.8), -14); add(S(3, 7) - .25, crunch(), -2); add(S(3, 7) + .5, crunch(), -5); add(E(3, 7) + .08, P(), -6); add(E(3, 7) + .4, crowd_(.9), -20); [ding(S(3, 9) + .9, -12, 880, .5)]; add(S(3, 10) - .2, crowd_(1.6), -13); add(W(3, 10, "Ол") + .1, vanish(), -13)
# 4
[add(S(4, 1) + .1 + k * .2, pop(260 + 60 * k), -12) for k in range(6)]; amb(W(4, 1, "Сабақтан"), S(5, 1) - 4.8, lambda d: crowd_(d), -29); add(W(4, 1, "Матч"), whistle(.5), -12); ticks(W(4, 1, "Матч"), S(4, 2) - .3, -12, .25); add(E(4, 3) + .1, P(), -7); add(W(4, 4, "тепті"), thud(110, .3), -3); add(W(4, 4, "тепті") + .05, whoosh(.6), -9); add(W(4, 4, "бұрылып"), whoosh(.7), -9)
[(add(t, crowd_(1.7), -11), add(t - .05, band(noise(.3), 600, 4000) * np.exp(-tt(.3) / .08), -10)) for t in (W(4, 4, "Гол"), W(4, 4, "Гол", 1), W(4, 5, "Гол"))]; add(W(4, 4, "соққы"), thud(110, .3), -4); add(W(4, 4, "айналып") - .2, whoosh(.9), -9); add(S(4, 6), crowd_(2.2), -12); add(S(4, 6), whistle(.8), -14); add(W(4, 6, "аспанға"), thud(75, .5), 0); add(W(4, 6, "аспанға") + .05, whoosh(1.0), -7); amb(E(4, 6), E(4, 7), lambda d: fade(band(noise(d), 300, 1500), .1, .2), -17); add(E(4, 6) + .6, flutter(1.0), -15); add(E(4, 7) + .12, P(), -6); add(E(4, 7) + .85, band(noise(.7), 800, 5000) * np.exp(-tt(.7) / .18), -5); add(E(4, 7) + .85, thud(80, .3), -8); amb(S(4, 8), S(5, 1) - .2, birds, -26); add(W(4, 9, "Ал"), pop(200), -13)
# 5
[add(S(5, 1) + .3 + k * .62, tick(1100), -13) for k in range(4)]; steps(S(5, 1), W(5, 1, "Бұл") - .1, .22, -17); H0 = E(5, 1) + .1; HD = (S(5, 2) - .25 - H0) / 3; [add(H0 + k * HD, P(), -6) for k in range(3)]; ding(W(5, 2, "Жеңдің"), -13); add(S(5, 3), crowd_(1.2), -16); add(S(5, 3) + .1, sparkle(.9), -13); add(W(5, 3, "емес") - .15, whoosh(.5), -10); add(W(5, 3, "емес") + .35, thud(95, .4), -4); add(W(5, 3, "емес") + .4, buzz(.8), -22); add(W(5, 4, "Мынау"), boing(210), -10); add(E(5, 4) + .5, P(), -6); add(W(5, 5, "кенет"), vanish(), -13); amb(S(5, 6) - .3, S(5, 7) - .2, crickets, -26); add(W(5, 8, "Ол") + .3, vanish(), -12)
# 6
amb(S(6, 1), W(6, 1, "Айбек") - .1, engine_, -25); ding(W(6, 1, "тоқтар"), -11, 990); amb(W(6, 1, "Айбек"), S(6, 2) - .1, birds, -27); ding(W(6, 2, "Бірақ"), -9, 1760); add(E(6, 2) + .2, P(), -7); steps(W(6, 3, "Бір"), W(6, 3, "Оны"), .28, -10, 85); add(W(6, 3, "Оны") + .7, whoosh(.5), -9); add(S(6, 4), paper(.4), -13); add(W(6, 5, "түсті") - .3, paper(.3), -13); add(W(6, 5, "Тарс"), slam(), 0); add(W(6, 5, "Тарс"), cash(), -5); [add(W(6, 5, "Қараңғы") + .4 + k * 1.1, drip(.15), -22) for k in range(3)]; add(W(6, 6, "банкке"), thud(60, .4), -10); add(E(6, 6) + .15, P(), -7); [add(E(6, 6) + .3 + k * .6, bell(2600, .5), -10) for k in range(2)]
amb(S(6, 7), W(6, 7, "Тура"), coinr, -19); add(W(6, 7, "Еңіспен"), whoosh(.9), -10); amb(W(6, 7, "Тура"), S(6, 8) - .1, coinr, -16); add(W(6, 7, "Тура"), thud(60, .5), -9); amb(E(6, 7) + .1, E(6, 8), lambda d: fade(band(noise(d), 150, 700), .1, .1), -20); add(E(6, 8) + .08, P(), -6); add(E(6, 8) + .5, pot(), -8)
# 7
add(W(7, 1, "қарны"), snore(.7), -9); add(W(7, 1, "ет"), sparkle(.8), -15); amb(W(7, 1, "Той"), S(7, 2) - .3, murmur, -22); add(E(7, 2) + .2, P(), -7); amb(S(7, 3) - .2, S(7, 4), murmur, -26); [add(W(7, 3, "үш") + k * .25, pluck([146.8, 196, 220][k], .6), -9) for k in range(3)]; add(W(7, 3, "алды") - .3, whoosh(.3), -14); add(W(7, 3, "Ол"), pop(200), -12); [add(E(7, 4) + k * .12, pluck([146.8, 220, 196, 174.6][k % 4], .4), -11) for k in range(5)]
[add(W(7, 6, "Домбыра", k), pluck(f, .8), -5) for k, f in enumerate((220, 330, 262))]; amb(W(7, 6, "Зал") - .1, S(7, 7) + .4, claps, -12); add(S(7, 7), crowd_(1.6), -17); add(E(7, 8) + .15, P(), -5); amb(E(7, 8) + .5, S(8, 1) - .3, lambda d: np.zeros(int(d * SR)) + crickets(d), -25); add(E(7, 9) + .1, thud(120, .2), -12)
# 8
add(S(8, 1) - .1, whoosh(.5), -9); add(S(8, 1) + .5, thud(80, .4), -4); [steps(W(8, 1, w), W(8, 1, "Тоқтады", k) - .05, .24, -13) for k, w in enumerate(("Оңға", "Солға"))]; [add(W(8, 1, "Тоқтады", k), pop(220), -12) for k in range(2)]; amb(S(8, 2) - .4, W(8, 3, "Соның") - .1, crickets, -28); [add(W(8, 3, w, k), pop(260 + 50 * j), -14) for j, (w, k) in enumerate((("жүз", 0), ("Жүз", 1), ("Мың", 0)))]; amb(W(8, 3, "Соның"), W(8, 3, "Бірақ") - .1, pour, -24); amb(W(8, 3, "Бірақ"), E(8, 3) + .4, crickets, -26); add(W(8, 3, "Бұл") + .4, snore(1.5), -17); add(W(8, 3, "Жай") + .7, snore(1.5), -17); amb(E(8, 3) + .5, S(8, 4) + 1.5, birds, -24)
[(add(W(8, 4, w), whoosh(.3), -11), add(W(8, 4, w) + .35, thud(120 - 8 * k, .25), -10), add(W(8, 4, w) + 1.0, vanish(), -14)) for k, w in enumerate(("Жастық", "Қалам", "Доп", "Жәшік", "Ақша", "Домбыра"))]; add(W(8, 4, "Күш"), thud(45, .8), -4); add(W(8, 4, "Әр"), bell(300, 2.0), -12); amb(S(8, 5) + .1, W(8, 5, "Бұл") - .1, scrub, -17); add(W(8, 5, "екі"), whoosh(1.2), -6); add(W(8, 5, "екі") + .1, flutter(1.4), -11)
# 9
add(S(9, 1), flutter(1.6), -14); steps(W(9, 1, "Артынан"), E(9, 2), .16, -13); [add(t, bark(), -6) for t in (W(9, 1, "ит") - .3, E(9, 1) + .15, E(9, 1) + .42, S(9, 2) + 1.3, S(9, 2) + 1.6)]; add(E(9, 2) + .15, P(), -7); [add(E(9, 2) + .8 + k * .7, lick(), -10) for k in range(4)]; steps(S(9, 4) - .2, W(9, 4, "Бірақ"), .16, -14); add(W(9, 4, "отыз"), sparkle(1.0), -12); add(W(9, 4, "отыз"), whoosh(.9)[::-1], -14); [add(t, pop(900), -9) for t in np.arange(W(9, 4, "Ал"), E(9, 6), 1.11)]; add(S(9, 7), buzzer(), -14); add(E(9, 8) + .15, P(), -6); amb(E(9, 8) + .3, S(9, 9) + .2, engine_, -17); add(S(9, 9) - .3, honk(), -12); add(E(9, 9) + .2, whoosh(.35), -9); add(E(9, 9) + .85, slam(), -1)
# 10
ding(S(10, 1) - .1, -9, 1760, 1.2); add(W(10, 1, "бағасы"), cash(), -8); add(E(10, 2) + .5, slam(), -8); amb(S(10, 4), S(10, 5) - .3, murmur, -26); add(W(10, 4, "тартады"), creak(.5), -10); add(W(10, 4, "Біреуі"), boing(140), -11); [add(W(10, 4, "ішін") + k * .785, squeak(), -9) for k in range(3)]; ticks(W(10, 4, "он"), W(10, 4, "ақыры"), -14, .22); add(W(10, 4, "динозавр"), band(np.sign(np.sin(2 * np.pi * np.cumsum(150 - 60 * tt(.6)) / SR)) + .3 * noise(.6), 100, 1400) * np.exp(-tt(.6) / .25), -12); add(E(10, 4) + .1, cash(), -9); amb(S(10, 6), S(11, 1) - .2, crickets, -31); [add(W(10, 6, w), bell(330, 1.4), -12) for w in ("Үш",)]; add(W(10, 6, "қойды"), vanish(), -13)
# 11
amb(S(11, 1), S(11, 9) - .3, lambda d: fade(band(noise(d), 120, 500) * (.6 + .4 * np.sin(2 * np.pi * .2 * tt(d))), .8, .5), -27); ticks(S(11, 1), S(11, 2) - .2, -18); add(W(11, 1, "сыбырлады"), creak(.8), -18); add(S(11, 6) - .3, bell(220, 1.2), -22); add(W(11, 4, "үйімді") + .5, vanish(), -16); add(W(11, 4, "жүзін"), vanish(), -16); add(W(11, 4, "атымды"), vanish(), -14); [add(W(11, 7, "шым") + k * 1.0, heart_(), -11) for k in range(2)]; add(W(11, 7, "Жылы") - .1, sparkle(1.0), -15); amb(W(11, 7, "Шайдың"), W(11, 7, "Таныс"), pour, -20); add(W(11, 7, "Бірақ") + .3, whoosh(1.4), -14); add(E(11, 8) + .1, creak(1.4), -4); amb(W(11, 9, "Ал"), S(12, 1) - .2, birds, -24); add(W(11, 9, "бос"), thud(55, .6), -9)
# 12
steps(S(12, 1), S(12, 2) - .3, .42, -17); amb(S(12, 1), S(12, 2) - .3, engine_, -29); add(W(12, 1, "үш"), pop(240), -13); steps(S(12, 5), S(12, 6) - .3, .22, -15); amb(S(12, 5), E(12, 6), birds, -26); add(W(12, 6, "Дәптер"), paper(.5), -11); add(W(12, 7, "еріген"), pop(700), -11); add(W(12, 7, "Ал"), scrub(.7), -14); steps(W(12, 7, "Із", 2), W(12, 7, "Із", 2) + 1.3, .2, -14); ding(E(12, 7) + .2, -9, 1760, 1.2); steps(S(12, 8) - .3, S(12, 8) + .4, .14, -12)
# 13
steps(S(13, 1) - .2, S(13, 1) + .4, .15, -11); add(S(13, 1) - .15, creak(.4), -13); [add(S(13, 3) + k * .22, whoosh(.3), -13) for k in range(6)]; [add(W(13, 3, "Бәрінің") + k * .45, thud(140, .12), -16) for k in range(5)]; [add(W(13, 3, "Қайсысы") + .08 * k, pop(260 + 60 * k), -13) for k in range(5)]; add(W(13, 3, "қорапқа") + .2, thud(110, .3), -9); add(W(13, 3, "қорапқа"), paper(.5), -13); add(W(13, 5, "күлкісін"), sparkle(1.0), -14); [add(E(13, 6) + .3 + k * 1.05, heart_(), -10) for k in range(5)]; add(E(13, 7) + .3, P(), -3); add(E(13, 7) + .35, sparkle(1.6), -9); add(E(13, 8) + .2, crowd_(1.0), -18); add(S(13, 9), pop(260), -13)
# 14
amb(S(14, 1), S(14, 1) + 2.5, pour, -24); add(W(14, 1, "төрт"), cash(), -13); add(W(14, 1, "Ал"), scrub(.3), -12); add(W(14, 1, "Ал") + 1.6, sparkle(1.0), -14); add(S(14, 3) + .3, pop(320), -14); add(S(14, 5) + .1, pop(200), -13); add(S(14, 6) - .1, creak(.7), -20); amb(S(14, 7), S(14, 8) - .2, crickets, -26); amb(E(14, 8) + .1, S(14, 9) - .1, lambda d: fade(band(noise(d), 2500, 7000), .1, .05), -16); add(S(14, 9) - .15, boing(260), -5); add(E(14, 9) + .12, thud(60, .7), -5)
# 15
amb(S(15, 1) - .2, E(15, 1) + .4, lambda d: fade(band(noise(d), 80, 400), .1, .2), -18); add(S(15, 1) - .15, creak(.9), -11); add(E(15, 1) + .35, slam(), -5); add(S(15, 2) - .2, whoosh(.5), -12); add(W(15, 2, "Қай"), pop(300), -12); ding(W(15, 2, "пікірге"), -12); add(W(15, 2, "Екінші") - .1, whoosh(.4), -13); [add(W(15, 2, "«жалғасы»") + k * .07, tick(1500), -14) for k in range(8)]; ding(W(15, 2, "Арнаға"), -11); add(TL['total'] + .25, sparkle(1.0), -10); ding(TL['total'] + .25, -9); ding(TL['total'] + 1.7, -14, 1760)
# music (music.py) and effects step back while somebody speaks, and come forward in the pauses
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'zatqa-music.wav', '-af', 'equalizer=f=2200:t=q:w=0.8:g=-4', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True); q = np.frombuffer(r.stdout, np.float32).reshape(-1, 2); mus = np.zeros((N, 2), np.float32); mus[:min(N, len(q))] = q[:N]
H = SR // 100; act = np.sqrt(np.convolve(voice ** 2, np.ones(H * 5) / (H * 5), 'same')[::H]) > VR * .06; g = np.zeros(len(act)); y = 0.0; ahead = 12
for k in range(len(act)): up = act[k:k + ahead].any(); y += (float(up) - y) * (.25 if up else .02); g[k] = y            # 0 = nobody speaks, 1 = speech (fades in 40 ms, out 0.5 s, looks 0.12 s ahead)
duck = np.interp(np.arange(N), np.arange(len(g)) * H, g); mus *= (VR / .1 * 10 ** ((-10 - 8.5 * duck) / 20))[:, None].astype(np.float32); sfx *= (10 ** (-3.5 * duck / 20)).astype(np.float32)
pan = np.stack([voice + sfx] * 2, 1) + mus; pan *= .8 / np.abs(pan).max()
def loud(af, *o): return subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', af, *o], input=pan.astype(np.float32).tobytes(), capture_output=True, check=True).stderr.decode()
t = loud('loudnorm=print_format=json', '-f', 'null', '-'); I = float(json.loads(t[t.rindex('{'):])['input_i'])      # one fixed gain for the whole video (no pumping), then a peak limiter
loud(f'volume={-15 - I:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=disabled', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', OUT + 'zatqa-audio.m4a')
def sp(a, b, x): q = slice(int(a * SR), int(b * SR)); return round(float(20 * np.log10(np.sqrt(np.mean(voice[q] ** 2)) / (np.sqrt(np.mean(x[q] ** 2)) + 1e-9))), 1)
for n, x in (('effects', sfx), ('music', mus.mean(1)), ('both', sfx + mus.mean(1))): low = sorted((sp(l['start'], l['end'], x), k) for k, l in LN.items()); print(n, 'voice above by dB, lowest:', low[:6], 'median', low[len(low) // 2][0])
print('total', N / SR, 'gain', round(-15 - I, 1))
