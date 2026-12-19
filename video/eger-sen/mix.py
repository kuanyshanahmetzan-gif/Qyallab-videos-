"""Final audio mix: voice + mood music (ducked) + natural sound effects.

Music and SFX come from ElevenLabs (eleven_music_v2_5, eleven_text_to_sound_v3),
downloaded into SND (not in git). Writes out/eger-sen-audio.m4a.
"""
import sys, os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
SND = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/396919907219/scratchpad/snd/files'
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json')))
TOTAL = TL['total'] + 2.0
N = int(TOTAL * SR)


def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True, check=True)
    return np.nan_to_num(np.frombuffer(r.stdout, np.float32).copy())


def rms(x):
    x = x[np.abs(x) > 1e-3]
    return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-6


voice = np.zeros(N, np.float32)
v = load(os.path.join(ROOT, 'out', 'eger-sen-voice-v4.wav'))
voice[:min(N, len(v))] = v[:N]
VR = rms(voice)

# ---- speech envelope for ducking (attack 60 ms, release 500 ms) ----
hop = 441  # 10 ms
fr = np.sqrt(np.add.reduceat(voice ** 2, np.arange(0, N, hop)) / hop)
act = (fr > VR * 0.25).astype(np.float32)
env = np.zeros_like(act)
a_up, a_dn = 1 - np.exp(-1 / 6), 1 - np.exp(-1 / 50)
e = 0.0
for i, x in enumerate(act):
    e += (x - e) * (a_up if x > e else a_dn)
    env[i] = e
env = np.repeat(env, hop)[:N]

# ---- music ----
TR = {k: load(os.path.join(SND, f'm_{k}.mp3')) for k in
      ['hook', 'play', 'wedding', 'inspire', 'tense', 'sad', 'warm']}
for k in TR:
    TR[k] *= 0.1 / rms(TR[k])

# (start, end, track, level)  level 1.0 = normal bed
CUES = [
    (0.0, 35.2, 'hook', 1.15),
    (35.2, 111.6, 'play', 0.8),
    (111.6, 205.2, 'play', 0.9),
    (205.2, 240.5, 'inspire', 0.9),
    (240.5, 284.7, 'play', 0.9),
    (284.7, 304.6, 'wedding', 1.2),
    (304.6, 315.2, 'hook', 0.9),
    (315.2, 323.0, 'tense', 0.9),
    (323.0, 445.0, 'inspire', 0.9),
    (445.0, 488.9, 'tense', 1.0),
    (488.9, 493.5, 'inspire', 0.8),
    (493.5, 584.0, 'sad', 0.9),
    (584.0, 630.9, 'tense', 1.0),
    (630.9, 641.7, 'inspire', 1.0),
    (641.7, 649.0, 'sad', 0.9),
    (649.0, 692.2, 'warm', 0.9),
    (692.2, 700.2, 'play', 0.8),
    (700.2, TOTAL, 'hook', 1.0),
]
XF = 1.2  # crossfade between sections / loop repeats


def looped(x, n):
    """Loop a track to n samples with crossfaded seams."""
    xf = int(XF * SR)
    out = np.zeros(n + xf, np.float32)
    pos, L = 0, len(x)
    fade_in, fade_out = np.linspace(0, 1, xf), np.linspace(1, 0, xf)
    while pos < n:
        seg = x.copy()
        if pos > 0:
            seg[:xf] *= fade_in
        seg[-xf:] *= fade_out
        b = min(len(out), pos + L)
        out[pos:b] += seg[:b - pos]
        pos += L - xf
    return out[:n]


music = np.zeros(N, np.float32)
xf = int(XF * SR)
for s, e_, k, lv in CUES:
    a = max(0, int(s * SR) - xf // 2)
    b = min(N, int(e_ * SR) + xf // 2)
    seg = looped(TR[k], b - a) * lv
    if a > 0:
        seg[:xf] *= np.linspace(0, 1, xf)
    if b < N:
        seg[-xf:] *= np.linspace(1, 0, xf)
    music[a:b] += seg
# ending fade
fo = int(2.5 * SR)
music[-fo:] *= np.linspace(1, 0, fo)
# duck: in pauses music ~ -4 dB under voice level, under speech ~ -16 dB
music *= (0.36 - 0.26 * env)

# ---- SFX ----
FX = {}


def fx(name):
    if name not in FX:
        x = load(os.path.join(SND, f's_{name}.mp3'))
        FX[name] = x / (rms(x) + 1e-6) * VR
    return FX[name]


sfx = np.zeros(N, np.float32)


def put(t, name, g, dur=None, off=0.0, fade=0.3):
    x = fx(name)[int(off * SR):]
    if dur:
        x = x[:int(dur * SR)].copy()
        f = min(len(x) // 2, int(fade * SR))
        x[-f:] *= np.linspace(1, 0, f)
    f = min(len(x) // 4, int(0.02 * SR))
    x = x.copy(); x[:f] *= np.linspace(0, 1, f)
    a = int(t * SR); b = min(N, a + len(x))
    sfx[a:b] += x[:b - a] * g


put(34.9, 'alarm', 0.55, dur=2.6)
put(55.6, 'door', 0.35, dur=2.0)
put(63.0, 'tea', 0.30, dur=4.5, fade=1.0)
put(98.0, 'pages', 0.40)
put(111.4, 'street', 0.22, dur=13.0, fade=3.0)
put(134.0, 'bell', 0.32, dur=5.0, fade=1.5)
put(137.6, 'pages', 0.35)
put(160.2, 'sparkle', 0.30)
put(175.6, 'sparkle', 0.22)
put(192.8, 'gasp', 0.30, dur=4.0, fade=1.0)
put(214.0, 'sparkle', 0.25)
put(238.2, 'sparkle', 0.25)
for t in (241.0, 243.4, 245.6, 248.3, 251.4, 254.1, 256.3, 258.7):
    put(t, 'ping', 0.30, dur=0.7, fade=0.2)
put(285.0, 'cheer', 0.30, dur=4.0, fade=1.5)
put(296.0, 'cheer', 0.22, dur=3.0, fade=1.5)
put(302.6, 'cheer', 0.35, dur=5.0, fade=2.0)
put(328.4, 'camera', 0.30, dur=5.0, fade=1.5)
put(355.4, 'sparkle', 0.25)
put(377.2, 'rumble', 0.30, dur=4.0, fade=2.0)
put(417.0, 'camera', 0.25, dur=4.0, fade=1.5)
put(449.4, 'van', 0.45)
put(478.0, 'siren', 0.28, dur=7.0, fade=2.5)
put(584.0, 'rumble', 0.45, dur=9.0, fade=3.0)
put(595.5, 'rumble', 0.30, dur=8.0, fade=3.0)
put(615.6, 'tick', 0.40, dur=10.6, fade=0.6)
put(631.3, 'rocket', 0.45, dur=8.0, fade=3.0)
put(639.2, 'sparkle', 0.20)
put(691.9, 'alarm', 0.45, dur=2.0)

# soft whooshes only on whip transitions (kept subtle)
sys.path.insert(0, D)
try:
    import engine as E, all as A
    rng = np.random.default_rng(1)
    for s in A.SHOTS:
        if s.trans == 'whip':
            n = int(0.35 * SR)
            x = np.convolve(rng.standard_normal(n), np.ones(24) / 24, 'same')
            x *= np.sin(np.pi * np.linspace(0, 1, n)) ** 2
            a = int((s.start - 0.12) * SR); b = min(N, a + n)
            if a >= 0:
                sfx[a:b] += (x[:b - a] * 0.12).astype(np.float32)
except Exception as ex:  # transitions are optional
    print('no whooshes:', ex)

mix = voice + music + sfx
mix = np.clip(np.nan_to_num(mix), -1, 1).astype(np.float32)
out = os.path.join(ROOT, 'out', 'eger-sen-audio.m4a')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', str(SR), '-c:a', 'aac', '-b:a', '192k', out],
               input=mix.tobytes(), check=True)
print('ok', len(mix) / SR, 'voice rms', VR)
