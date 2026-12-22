"""Voice + natural sound effects + a synthesized sybyzgy (in the story, not music). Writes out/aua-audio.m4a.
SFX files are earlier ElevenLabs downloads kept outside git (SND); the sybyzgy, beeps, pop and wind are made here for free."""
import sys, os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
SND = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/396919907219/scratchpad/snd/files'
OUT = '/home/user/Qyallab-videos-/out/'
SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json')))
LN = {(l['scene'], l['idx']): l for l in TL['lines']}
SCS = TL['scenes']
TOTAL = TL['total'] + 3.5; N = int(TOTAL * SR)
rng = np.random.default_rng(7)
def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.nan_to_num(np.frombuffer(r.stdout, np.float32).copy())
def rms(x):
    x = x[np.abs(x) > 1e-3]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-6
voice = np.zeros(N, np.float32); v = load(OUT + 'aua-voice.wav'); voice[:len(v)] = v[:N]
VR = rms(voice)
sfx = np.zeros(N, np.float32); cache = {}
def add(t, x, gain):
    a = int(t * SR)
    if a < 0: x = x[-a:]; a = 0
    b = min(N, a + len(x)); sfx[a:b] += x[:b - a] * gain * VR
def put(t, name, gain=0.3, dur=None, off=0.0, fade=0.3):
    if name not in cache:
        x = load(os.path.join(SND, f's_{name}.mp3')); cache[name] = x / (rms(x) + 1e-9)
    x = cache[name][int(off * SR):]
    if dur: x = x[:int(dur * SR)]
    x = x.copy(); f = min(len(x) // 2, int(fade * SR))
    if f > 0: x[-f:] *= np.linspace(1, 0, f); x[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    add(t, x, gain)

# ---------------------------------------------------------------- free synths
def env(n, a=0.01, r=0.05):
    e = np.ones(n, np.float32); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e
def beep(f=1000, d=0.15):
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * f * t) * env(len(t), 0.005, 0.02)).astype(np.float32) * 1.4
def pop():
    n = int(0.12 * SR); x = rng.standard_normal(n).astype(np.float32)
    x = np.convolve(x, np.ones(30) / 30, 'same') * np.exp(-np.arange(n) / (0.02 * SR))
    t = np.arange(n) / SR
    return (x * 6 + np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.03)).astype(np.float32)
def windnoise(d, rise=0.4):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32)
    for k in (60, 40): x = np.convolve(x, np.ones(k) / k, 'same')
    g = np.sin(np.linspace(0, np.pi * 3, n)) * 0.3 + 0.7
    return (x * 8 * g * env(n, rise, 1.2)).astype(np.float32)
def sybyzgy(notes, tempo=1.0):
    """end-blown Kazakh flute: breathy tone with vibrato + the player's hummed drone."""
    out = []
    for f, d in notes:
        d *= tempo; n = int(d * SR); t = np.arange(n) / SR
        vib = 1 + 0.006 * np.sin(2 * np.pi * 5.3 * t) * np.clip(t / 0.25, 0, 1)
        ph = 2 * np.cumsum(np.pi * f * vib) / SR
        tone = np.sin(ph) + 0.32 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
        br = rng.standard_normal(n).astype(np.float32); br = np.convolve(br, np.ones(6) / 6, 'same') * 0.18
        out.append(((tone + br) * env(n, 0.06, min(0.12, d * 0.3))).astype(np.float32))
    x = np.concatenate(out); t = np.arange(len(x)) / SR
    drone = 0.28 * np.sin(2 * np.pi * 146.8 * t) + 0.08 * np.sin(2 * np.pi * 293.6 * t)   # hummed D3
    return ((x + drone * env(len(x), 0.4, 0.6)) / 1.6).astype(np.float32)
D4, E4, F4, G4, A4, C5, D5, E5 = 293.7, 329.6, 349.2, 392.0, 440.0, 523.3, 587.3, 659.3
TUNE = [(A4, 0.9), (D5, 0.5), (C5, 0.35), (A4, 0.35), (G4, 0.7), (A4, 1.1), (F4, 0.45), (G4, 0.45), (A4, 0.45), (C5, 0.6),
        (A4, 0.4), (G4, 0.4), (F4, 0.4), (E4, 0.6), (D4, 1.3), (A4, 0.5), (C5, 0.5), (D5, 0.9), (E5, 0.45), (D5, 0.45),
        (C5, 0.45), (A4, 0.8), (G4, 0.5), (A4, 0.5), (F4, 0.5), (E4, 0.5), (D4, 1.6)]
def tune(d):
    seq = []; acc = 0.0; k = 0
    while acc < d:
        f, dd = TUNE[k % len(TUNE)]; seq.append((f, dd)); acc += dd; k += 1
    return sybyzgy(seq)[:int(d * SR)]

# voice envelope for ducking the flute under the narrator
hop = 1024; ve = np.array([np.sqrt(np.mean(voice[i:i + hop] ** 2)) for i in range(0, N, hop)])
ve = np.convolve(ve, np.ones(12) / 12, 'same'); ve = np.clip(ve / (np.percentile(ve, 90) + 1e-9), 0, 1)
def duck(a, b):
    i0, i1 = int(a * SR) // hop, int(b * SR) // hop + 1
    g = 1 - 0.7 * ve[i0:i1]
    return np.repeat(g, hop)[:int((b - a) * SR)]

def S(sc, i): return LN[(sc, i)]['start']
def E(sc, i): return LN[(sc, i)]['end']
def WF(sc, i, word, occ=0):
    ws = LN[(sc, i)]['text'].split(); n = 0
    for k, x in enumerate(ws):
        if x.strip('«»!?.,:;—…').lower().startswith(word.lower()):
            if n == occ: return LN[(sc, i)]['words'][k][0]
            n += 1
    raise KeyError((sc, i, word))
def ding(t, g=0.28): put(t, 'ping', g, 0.7)

# ---------------------------------------------------------------- 0 hook
put(S(0, 1) - 0.3, 'sparkle', 0.3, 1.5)
for w in ("Есінеу", "Күлкі", "Айқай"): ding(WF(0, 2, w), 0.22)
add(WF(0, 2, "қатып"), beep(700, 0.6), 0.25)
put(S(0, 4) - 0.6, 'cheer', 0.08, 3.0)                       # a murmuring hall
ding(WF(0, 5, "жібересің"), 0.25)
a6 = (E(0, 5) + S(0, 6)) / 2
add(a6 + 0.9, beep(700, 1.0), 0.3)                           # frozen
put(S(0, 7) - 0.2, 'rumble', 0.25, 2.5)                      # rewind
# ---------------------------------------------------------------- 1 morning
ding(WF(1, 2, "Дзынь"), 0.35)
ding(WF(1, 8, "Минус")); ding(S(1, 13) + 0.1)
put(S(1, 16) - 0.5, 'door', 0.25, 1.5)
# ---------------------------------------------------------------- 2 bus
put(S(2, 1) - 0.6, 'van', 0.18, 4.0); ding(WF(2, 1, "Минус"))
ding(WF(2, 3, "Ық", 1), 0.2); ding(WF(2, 3, "Ық", 2), 0.2)
ding(WF(2, 8, "Минус"))
# ---------------------------------------------------------------- 3 school
put(S(3, 1) - 0.7, 'bell', 0.25, 2.0)
put(S(3, 8) + 0.1, 'cheer', 0.14, 2.0)
ding(WF(3, 8, "минус"), 0.2)
# ---------------------------------------------------------------- 4 money
a0, a1 = WF(4, 2, "Он"), S(4, 3)
for k in range(10): ding(a0 + (a1 - a0) * k / 10, 0.12)
put(S(4, 5) - 0.3, 'street', 0.12, 8.0)
ding(WF(4, 7, "Минус"), 0.2)
put(WF(4, 9, "Плюс"), 'sparkle', 0.3, 1.8)
add(WF(4, 11, "Бииииип") + 1.0, beep(700, 0.6), 0.2)
ding(WF(4, 14, "Дзынь"), 0.35)
add(WF(4, 14, "Дзынь") + 0.6, windnoise(1.6, 0.05), 0.12)    # the horse balloon farts away
# ---------------------------------------------------------------- 5 VIP
ding(WF(5, 9, "Балансыңда"), 0.3)
ding(S(5, 11), 0.35)
# ---------------------------------------------------------------- 6 temptation
ding(WF(6, 1, "Минус")); ding(WF(6, 5, "Минус"), 0.2)
# ---------------------------------------------------------------- 7 concert
put(S(7, 5) - 0.3, 'cheer', 0.1, 2.5)
ding(WF(7, 6, "бәрін"), 0.3)
f0 = E(7, 8) + 0.15; f1 = WF(7, 10, "Дыбыс")              # first try: fades as the money runs out
x = tune(f1 - f0) * duck(f0, f1)
fall = np.ones(len(x), np.float32); m0 = int((WF(7, 10, "Мың") - f0) * SR)
fall[m0:] = np.linspace(1, 0.35, len(x) - m0); x *= fall; x[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))
add(f0, x, 0.55)
add(WF(7, 13, "Бұлп"), pop(), 0.6)
add(WF(7, 13, "Бұлп") + 0.1, windnoise(4.0), 0.22)
for k in range(5): ding(WF(7, 13, "Телефондар") + k * 0.3, 0.18)
for k in range(4): ding(WF(7, 21, "Дзынь", k), 0.3)
for k in range(6): ding(WF(7, 21, "Дзынь-дзынь-дзынь") + k * 0.22, 0.22)
g0 = WF(7, 22, "көтереді") + 0.4; g1 = WF(7, 23, "өшеді") + 0.6   # the whole kүй, to the end
x = tune(g1 - g0) * duck(g0, g1); x[-int(0.8 * SR):] *= np.linspace(1, 0, int(0.8 * SR))
add(g0, x, 0.55)
put(WF(7, 23, "Бүкіл"), 'cheer', 0.35, 4.0)
# ---------------------------------------------------------------- 8 mountain
add(S(8, 1) - 0.3, windnoise(9.0, 1.0), 0.07)
ding(S(8, 3), 0.35)

mix = voice + sfx
mix *= 0.97 / max(1e-6, np.abs(mix).max())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', OUT + 'aua-audio.m4a'],
               input=mix.astype(np.float32).tobytes(), check=True)
print('ok', TOTAL)
