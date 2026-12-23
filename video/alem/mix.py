"""Voice + sound effects for «Егер бүкіл әлем сені ұмытса ше?». Every effect is synthesised here (no downloads, no credits). Writes out/alem-audio.m4a."""
import os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/home/user/Qyallab-videos-/out/'; SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json'))); LN = {(l['scene'], l['idx']): l for l in TL['lines']}; SC = TL['scenes']
N = int((TL['total'] + 3.2) * SR); rng = np.random.default_rng(7)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'alem-voice.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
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

# 0 hook
add(0.0, whoosh(.5), -14); [add(W(0, 1, "әлем") + k * .12, pop(), -14) for k in range(4)]; add(W(0, 2, "Мұғалімің") - .2, whoosh(), -16); add(W(0, 2, "Тіпті") - .2, whoosh(), -16)
amb(S(0, 3) - .3, S(0, 4), crickets, -28); ticks(S(0, 4), E(0, 4)); add(W(0, 4, "ешқашан"), thud(), -7); amb(S(0, 5) - .2, W(0, 6, "Бұған"), crickets, -28)
add(W(0, 6, "Бұған") - .2, whoosh(1.2)[::-1], -12); ticks(W(0, 6, "қалай"), E(0, 6), -14, .14); ding(W(0, 6, "Кешегі"), -14, 990)
# 1 the wish
amb(S(1, 1) - .3, S(1, 6) - 3.5, birds, -24); add(W(1, 1, "балконынан"), pop(400), -12); add(S(1, 2) - .12, thud(90), -12)
add(W(1, 3, "Көгершіндер"), flutter(1.2), -13); [add(W(1, 3, "Ерлан") + .5 + k * .28, thud(110, .2), -15) for k in range(5)]
add(W(1, 5, "Котлет"), pop(), -10); add(W(1, 5, "емес"), thud(120, .2), -12); add(W(1, 6, "ұмытып"), sparkle(), -14)
add(W(1, 7, "құйып") - .3, pour(1.3), -17); add(W(1, 7, "алдыңа"), band(noise(.7), 700, 2500) * np.sin(np.pi * tt(.7) / .7), -20); add(W(1, 7, "жабасың") + .3, thud(65, .5), -5)
amb(S(1, 8) + .8, E(1, 8), hum, -21); add(E(1, 8) + .1, hum(S(1, 9) - E(1, 8) - .2), -6); add(W(1, 9, "жастықпен"), whoosh(.3), -18)
add(W(1, 9, "Ал"), whoosh(1.3), -17); add(W(1, 9, "Ал") + .4, sparkle(2.0), -17); add(E(1, 9) - .1, bell(660, 2.0), -9)
# 2 morning
ding(S(2, 1) - .3, -14, 1050); add(S(2, 3), band(noise(.35), 600, 4000) * np.exp(-tt(.35) / .1), -9); add(W(2, 3, "Қарындасың") + .3, whoosh(.3), -14); add(W(2, 3, "ожау"), bell(2300, .5), -14)
add(W(2, 7, "Ортасында"), vanish(), -12); add(S(2, 8) - .2, thud(60, .5), -8); add(W(2, 8, "терезеден"), whoosh(.8), -12); add(W(2, 8, "терезеден") + .9, thud(100), -9)
add(W(2, 10, "жүгіріп"), bark(), -8); add(W(2, 10, "жүгіріп") + .35, bark(), -8); add(W(2, 10, "нөл"), vanish(), -14); ding(W(2, 10, "бір"), -10); add(E(2, 10) + .02, bark(), -9)
for w in ("Түн", "Сенің", "Үлгермесең"): add(W(2, 11, w), pop(), -11)
[add(S(2, 12) + .3 + k * .17, tick(1500 + k * 60), -12) for k in range(12)]
# 3 school
[add(S(3, 1) - .5 + k * .11, bell(1900, .3), -15) for k in range(12)]; amb(S(3, 1) + 1, S(3, 3), murmur, -27); add(W(3, 3, "бірінші"), pop(), -12)
add(W(3, 4, "атың"), vanish(), -13); [add(W(3, 4, "екілерің") + k * .15, pop(300 + 60 * k), -13) for k in range(5)]; add(W(3, 4, "қуаныштан") - .4, claps(3, 50), -20); add(W(3, 4, "қуаныштан") - .4, sparkle(), -15); add(S(3, 6) - .1, thud(), -8)
amb(S(3, 7), S(3, 12), murmur, -28); ding(W(3, 9, "сендім"), -12); add(W(3, 10, "бұрылып"), vanish(), -14); add(W(3, 12, "қайтадан"), vanish(), -12); ding(W(3, 14, "Оны"), -14)
for w, o in (("Екінші", 0), ("Бесінші", 0), ("Он", 0)): add(W(3, 15, w, o), pop(), -10)
[add(W(3, 15, "алма") + k * .16, band(noise(.09), 900, 5000) * np.exp(-tt(.09) / .02), -13) for k in range(7)]
for w, f in (("Жұдырық", 110), ("Шынтақ", 85)): add(W(3, 16, w), thud(f), -4)
for w in ("Екі", "шапалақ"): add(W(3, 16, w) + .12, band(noise(.12), 700, 5000) * np.exp(-tt(.12) / .02), -2)
add(W(3, 16, "сырт"), tick(2600), 0); add(W(3, 16, "сырт") + .02, band(noise(.06), 1500, 6000) * np.exp(-tt(.06) / .008), -4)
ding(W(3, 17, "құпия"), -15); add(W(3, 19, "Ұмытты"), vanish(), -11); ding(W(3, 20, "Қолы"), -11)
# 4 a million people
mark = lambda t, db=-8: add(t, vanish(), db)
mark(W(4, 1, "өшеді")); add(W(4, 2, "Бор"), band(noise(1.0), 1500, 6000) * np.exp(-tt(1.0) / .4), -17); [add(W(4, 2, "саусағыңнан") + k * .3, pop(700), -14) for k in range(4)]; add(W(4, 2, "торттың") + .2, vanish(), -13)
ding(S(4, 3) + 1.2, -16, 1900); [ding(t, -13, 2300, .5) for t in (W(4, 3, "бересің"), S(4, 7) + .5)]; add(W(4, 9, "Мың"), thud(), -9); add(W(4, 9, "еріп"), pour(.8), -20)
amb(S(4, 9), S(4, 10), murmur, -28); mark(W(4, 10, "Жеті")); amb(W(4, 10, "Алаңда"), S(4, 14), murmur, -26); ding(W(4, 10, "Миың"), -10, 1700); add(S(4, 11), whoosh(.6), -13)
[add(W(4, 13, w), sparkle(.8), -14) for w in ("Жүз", "Он")]; ding(W(4, 13, "Миллион"), -7); add(W(4, 13, "Миллион"), claps(W(4, 15, "Экранда") - 1.6 - W(4, 13, "Миллион"), 160), -17)
add(S(4, 14) - .15, whoosh(.35), -10); add(W(4, 15, "нөл"), vanish(), -7); add(W(4, 15, "нөл") + .1, thud(55, .6), -7)
# 5 evening
amb(S(5, 1), S(5, 5) - .4, birds, -28); mark(W(5, 1, "Бес")); [add(W(5, 1, w), band(noise(.8), 1200, 4500) * (np.sin(2 * np.pi * 5 * tt(.8)) > -.2) * np.hanning(int(.8 * SR)), -22) for w in ("Әкесі", "Анасы", "Өзі", "Төртінші", "Басына")]
add(W(5, 4, "көбелек"), flutter(1.0), -22); add(W(5, 4, "Ұмытты"), vanish(), -11); amb(S(5, 5) - .3, S(6, 1) - .2, crickets, -27); mark(W(5, 5, "Үш"), -10)
[add(S(5, 5) + 1 + k * 2.1, band(np.sin(2 * np.pi * (520 + 160 * tt(.5)) * tt(.5)) * np.hanning(int(.5 * SR)), 300, 2000), -27) for k in range(2)]
add(W(5, 6, "Кешегі"), pop(), -13); add(S(5, 7), band(noise(.5), 1500, 7000) * np.hanning(int(.5 * SR)), -20); add(W(5, 8, "Ақтөске") + .4, bark(), -13); add(W(5, 9, "бұл"), heart_(), -10); add(S(5, 10) + .3, bark(), -14)
# 6 the window
amb(S(6, 1) - .2, W(6, 1, "Соңғы"), crickets, -27); mark(W(6, 1, "Соңғы"), -10); [add(W(6, 2, w), pour(.8), -19) for w in ("Әкеңе", "Айшаға", "Өзіне", "Оған")]; ticks(S(6, 3) - .3, S(6, 7), -23)
ticks(S(6, 7), W(6, 12, "Бес") - .3, -17); add(W(6, 7, "сындырғансың"), bell(3100, .5), -13); add(S(6, 8), vanish(), -13); t0 = S(6, 8)
while t0 < E(6, 12): add(t0, heart_(), -15 + 7 * (t0 - S(6, 8)) / (E(6, 12) - S(6, 8))); t0 += 1.15 if t0 < S(6, 11) else .85
amb(W(6, 9, "ыңылдай"), S(6, 10) - .05, hum, -19); amb(S(6, 11), E(6, 11), hum, -24); [add(W(6, 12, w) - .12, thud(60, .3), -11) for w in ("Бес", "Төрт", "Үш")]
z0, z1 = E(6, 13) + .25, W(6, 14, "Дзынь")            # two seconds of silence: only the very last heartbeat
add(z0 + .2, heart_(), -16); ding(z1, -6, 1320, 2.6); add(z1 + .05, sparkle(2.0), -11); ding(W(6, 14, "бір"), -9, 1760)
[add(S(6, 16) + k * .33, tick(900), -7) for k in range(14)]; add(W(6, 16, "Көгершіндер"), flutter(2.0), -13); add(S(6, 16) + .4, bark(), -14); add(S(6, 17), thud(75, .4), -7)
add(W(6, 17, "құшақтайды") - .2, musicbox(E(6, 20) + 1.6 - W(6, 17, "құшақтайды")), -21); [add(W(6, 17, "Жақтаудағы") + 2.6 * k / 13, bell(520 + k * 60, .5), -15) for k in range(1, 13)]
# 7 the end
[ding(W(7, 1, "Дәуреннен") + k * .2, -15, 1500, .5) for k in range(11)]; add(W(7, 2, "Есімдерді"), pop(), -12); add(W(7, 2, "қолдың"), pop(), -12); add(W(7, 2, "ұмытқанды"), thud(120, .2), -12); ding(W(7, 2, "қолың"), -13)
amb(S(7, 3) - .3, S(7, 12) - .3, birds, -25); add(S(7, 4) - .12, thud(90), -12); add(S(7, 6) - .1, thud(90), -12); add(W(7, 6, "САЛШЫ"), flutter(1.2), -16); add(W(7, 7, "ұсынасың"), pop(), -14); add(S(7, 9) - .3, whoosh(.5), -13); ding(W(7, 10, "екі"), -13, 2300, .5); add(S(7, 11) - .05, thud(), -12)
[add(W(7, 12, "атыңды") + .3 + k * .3, pop(260 + 40 * k), -15) for k in range(5)]; add(TL['total'] + .25, sparkle(1.0), -10); ding(TL['total'] + .25, -9); ding(TL['total'] + 1.7, -14, 1760)
mix = voice + sfx; mix = np.tanh(mix * .9 / max(.9, np.abs(mix).max()) * 1.05)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', OUT + 'alem-audio.m4a'], input=mix.astype(np.float32).tobytes(), check=True)
def sp(a, b): q = slice(int(a * SR), int(b * SR)); return round(20 * np.log10(np.sqrt(np.mean(voice[q] ** 2)) / (np.sqrt(np.mean(sfx[q] ** 2)) + 1e-9)), 1)
low = sorted((sp(l['start'], l['end']), k) for k, l in LN.items()); print('total', N / SR, 'lowest voice-over-effects dB:', low[:8])
