"""Audio mix for «Жүз сөз»: voice chunks + synthesized music bed (ducked) + synthesized SFX."""
import subprocess, sys
import numpy as np
import story as S

SR = 44100
rng = np.random.default_rng(7)


def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def t_(d): return np.arange(int(d * SR)) / SR
def env(n, a=0.005, r=None):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    if r:
        nr = min(n, int(r * SR)); e[-nr:] *= np.linspace(1, 0, nr)
    return e
def expd(d, k): return np.exp(-t_(d) * k)
def noise(d): return rng.standard_normal(int(d * SR))
def lp(x, k):  # one-pole lowpass, k in (0,1]
    y = np.empty_like(x); acc = 0.0
    a = k
    for i in range(len(x)):
        acc += a * (x[i] - acc); y[i] = acc
    return y
def lpf(x, cutoff):
    # FFT lowpass (fast)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))
def hpf(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 - 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))
def sine(f, d, ph=0): return np.sin(2 * np.pi * f * t_(d) + ph)


def sfx_bank():
    B = {}
    B["ding"] = (sine(1568, 0.5) * 0.6 + sine(2349, 0.5) * 0.3) * expd(0.5, 9) * env(int(0.5 * SR))
    B["sparkle"] = sum(sine(f, 1.4) * expd(1.4, 3) * np.clip(t_(1.4) - i * 0.07, 0, None).astype(bool)
                       for i, f in enumerate([1318, 1568, 1976, 2637, 3136, 3951])) * 0.25
    B["heart"] = np.concatenate([lpf(sine(55, 0.12) * expd(0.12, 30), 200), np.zeros(int(0.08 * SR)),
                                 lpf(sine(50, 0.15) * expd(0.15, 25), 200) * 0.7]) * 1.6
    B["tap"] = hpf(noise(0.03), 2000) * expd(0.03, 150) * 0.4
    B["click"] = B["tap"] * 1.5
    B["chime"] = (sine(880, 2.0) + 0.5 * sine(1320, 2.0) + 0.25 * sine(1760, 2.0)) * expd(2.0, 2.2) * 0.25
    ring = np.concatenate([(sine(1300, 0.06) + sine(1700, 0.06)) * 0.3, np.zeros(int(0.03 * SR))] * 8)
    B["ring"] = np.concatenate([ring, np.zeros(int(0.4 * SR)), ring])
    B["alarm"] = np.concatenate([(np.sign(sine(1900, 0.09)) * 0.12), np.zeros(int(0.06 * SR))] * 14) if False else \
        np.concatenate([np.sign(sine(1900, 0.09)) * 0.12 for _ in range(1)] + [np.zeros(1)])
    al = []
    for _ in range(14): al += [np.sign(sine(1900, 0.09)) * 0.12, np.zeros(int(0.06 * SR))]
    B["alarm"] = lpf(np.concatenate(al), 5000)
    B["water"] = lpf(hpf(noise(6.0), 800), 5000) * 0.05 * (0.7 + 0.3 * np.sin(t_(6.0) * 7))
    B["pour"] = lpf(hpf(noise(2.0), 600), 3000) * 0.12 * env(int(2 * SR), 0.2, 0.5)
    sw = noise(0.7); B["whoosh"] = lpf(sw, 1500) * np.sin(np.linspace(0, np.pi, len(sw))) ** 2 * 0.5
    B["swoosh_up"] = hpf(noise(1.0), 500) * np.linspace(0, 1, SR) ** 2 * 0.3
    B["boom"] = lpf(sine(48, 1.5) * expd(1.5, 3) + noise(1.5) * expd(1.5, 12) * 0.3, 300) * 1.2
    B["birds"] = np.zeros(int(6 * SR))
    for k in range(9):
        st = int(rng.uniform(0, 5.3) * SR); d = 0.12
        f = 2800 + 900 * np.sin(np.linspace(0, 6, int(d * SR)))
        chirp = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, int(d * SR))) * 0.07
        B["birds"][st:st + len(chirp)] += chirp
    B["hum"] = (sine(220, 2.5) + 0.5 * sine(330, 2.5)) * 0.05 * env(int(2.5 * SR), 0.2, 0.5) * (1 + 0.2 * np.sin(t_(2.5) * 30))
    g = hpf(noise(0.5), 1500) * (np.sign(np.sin(t_(0.5) * 60)) > 0) * 0.25
    B["glitch"] = g + np.sign(sine(110, 0.5)) * 0.05 * expd(0.5, 4)
    car = lpf(noise(3.0), 400) * 0.4 * np.sin(np.linspace(0, np.pi, 3 * SR)) ** 2
    B["car"] = car
    B["bell"] = np.concatenate([(np.sign(sine(900, 0.05)) * 0.12 * (0.6 + 0.4 * np.sin(t_(0.05) * 400))) for _ in range(40)]) * env(int(2 * SR), 0.01, 0.3)
    B["crowd"] = lpf(noise(6.0), 900) * 0.12 * env(int(6 * SR), 1.0, 2.0)
    d = 0.6; f = np.linspace(1200, 200, int(d * SR))
    B["record_scratch"] = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.2 * expd(d, 4) + hpf(noise(d), 2000) * 0.1 * expd(d, 6)
    B["stamp"] = lpf(noise(0.3), 400) * expd(0.3, 18) * 1.5 + sine(80, 0.3) * expd(0.3, 15) * 0.6
    lg = np.zeros(int(3 * SR))
    for k in range(10):
        st = int(rng.uniform(0, 2.3) * SR)
        hh = sum(np.sin(2 * np.pi * rng.uniform(250, 500) * h * t_(0.5)) / h for h in (1, 2, 3)) * (np.sin(t_(0.5) * 2 * np.pi * 6) > 0)
        lg[st:st + len(hh)] += hh * np.sin(np.linspace(0, np.pi, len(hh))) * 0.05
    B["laugh"] = lpf(lg, 3000)
    B["wind"] = lpf(noise(6.0), 500) * 0.25 * (0.6 + 0.4 * np.sin(t_(6.0) * 0.9)) * env(int(6 * SR), 1, 2)
    B["send"] = (sine(1046, 0.08) * 0.3 + 0) * expd(0.08, 20)
    B["send"] = np.concatenate([B["send"], sine(1568, 0.15) * 0.3 * expd(0.15, 20)])
    B["ping"] = (sine(1318, 0.4) * 0.35 + sine(1976, 0.4) * 0.2) * expd(0.4, 8)
    B["kids"] = lpf(hpf(noise(5.0), 400), 2500) * 0.08 * env(int(5 * SR), 0.8, 1.5)
    B["horn"] = lpf(np.sign(sine(370, 0.6)) + np.sign(sine(440, 0.6)), 2000) * 0.12 * env(int(0.6 * SR), 0.02, 0.1)
    d = 1.2; f = np.linspace(900, 600, int(d * SR))
    B["skid"] = (hpf(noise(d), 1500) * 0.25 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.08) * env(int(d * SR), 0.05, 0.4)
    B["pop"] = B["whoosh"] * 1.3
    B["door"] = lpf(noise(0.25), 300) * expd(0.25, 14) * 1.5
    B["hangup"] = np.concatenate([sine(480, 0.15) * 0.2, np.zeros(int(0.1 * SR)), sine(480, 0.15) * 0.2])
    return {k: v.astype(np.float32) for k, v in B.items()}


# ---------------------------------------------------------------- music (simple generative pads + plucks)
MOOD = {"00": "warm", "T": "title", "01": "light", "02": "light", "03": "warm", "04": "warm", "05": "tense",
        "06": "tense", "07": "sad", "08": "light", "09": "sad", "10": "tense", "11": "sad", "12": "warm",
        "13": "sad", "14": "warm"}
PROG = {"light": [(60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62)],
        "warm": [(53, 57, 60), (60, 64, 67), (55, 59, 62), (57, 60, 64)],
        "sad": [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)],
        "tense": [(57, 60, 64), (57, 60, 63), (53, 57, 60), (52, 56, 59)],
        "title": [(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)]}
BPM = {"light": 96, "warm": 80, "sad": 66, "tense": 104, "title": 110}


def mtof(m): return 440 * 2 ** ((m - 69) / 12)


def music_for(mood, dur):
    n = int(dur * SR); out = np.zeros(n, np.float32)
    beat = 60 / BPM[mood]; bar = beat * 4
    prog = PROG[mood]
    t = 0.0; i = 0
    while t < dur:
        ch = prog[i % len(prog)]
        L = min(bar, dur - t); m = int(L * SR); tt = np.arange(m) / SR
        pad = sum(np.sin(2 * np.pi * mtof(x) * tt) + 0.3 * np.sin(2 * np.pi * mtof(x) * 2 * tt) for x in ch)
        pad += 0.6 * np.sin(2 * np.pi * mtof(ch[0] - 12) * tt)
        e = np.minimum(1, np.minimum(tt / 0.4, (L - tt) / 0.4).clip(0))
        s = int(t * SR)
        out[s:s + m] += (pad * e * 0.05).astype(np.float32)
        # plucks / arpeggio
        if mood != "sad" or i % 2 == 0:
            step = beat / (2 if mood in ("light", "tense", "title") else 1)
            k = 0
            while k * step < L:
                note = ch[k % 3] + 12 + (12 if mood in ("light", "title") and k % 4 == 3 else 0)
                d = min(0.6, L - k * step); mm = int(d * SR); t2 = np.arange(mm) / SR
                pl = np.sin(2 * np.pi * mtof(note) * t2) * np.exp(-t2 * 6) * 0.06
                ss = s + int(k * step * SR)
                out[ss:ss + mm] += pl[:max(0, min(mm, n - ss))].astype(np.float32)
                k += 1
        if mood == "tense":
            for k in range(4):
                ss = s + int(k * beat * SR); mm = int(0.15 * SR); t2 = np.arange(mm) / SR
                kick = np.sin(2 * np.pi * (60 + 80 * np.exp(-t2 * 30)) * t2) * np.exp(-t2 * 20) * 0.25
                out[ss:ss + mm] += kick[:max(0, min(mm, n - ss))].astype(np.float32)
        t += bar; i += 1
    return out


def main(out_wav):
    n = int(S.TOTAL * SR) + SR
    voice = np.zeros(n, np.float32)
    for ch in S.CH if hasattr(S, "CH") else []:
        pass
    from lines import CH
    for ch in CH:
        v = load(f"../../public/audio/100-soz/{ch}.mp3")
        s = int((S.STARTS[ch] + S.PADS[ch][0]) * SR)
        voice[s:s + len(v)] += v[:n - s]
    music = np.zeros(n, np.float32)
    fade = int(1.0 * SR)
    for ch in S.ORDER:
        s = int(S.STARTS[ch] * SR); d = S.LENS[ch] + 1.0
        m = music_for(MOOD[ch], d)
        if ch == "00":   # cheerful start, turns sad when Aibek's mood drops
            ts = S.CHAPTERS["00"].wfind("Бірақ") - 0.2
            k = int(ts * SR); xf = int(1.2 * SR)
            sad = music_for("sad", d - ts) * 1.15
            g = np.ones(len(m), np.float32); g[k:k + xf] = np.linspace(1, 0, xf); g[k + xf:] = 0
            m = m * g
            m[k:k + len(sad)] += sad[:len(m) - k] * (1 - g[k:k + len(sad)])
        m[:fade] *= np.linspace(0, 1, fade); m[-fade:] *= np.linspace(1, 0, fade)
        e = min(n, s + len(m)); music[s:e] += m[:e - s]
    # ducking: envelope of voice
    a = np.abs(voice)
    win = int(0.05 * SR)
    def ma(x, w):
        c = np.cumsum(np.concatenate([np.zeros(w // 2 + 1), x.astype(np.float64), np.zeros(w)]))
        return ((c[w:w + len(x)] - c[:len(x)]) / w).astype(np.float32)
    envv = ma(a, win)
    envv = ma((envv > 0.01).astype(np.float32), int(0.4 * SR))
    duck = 1 - 0.85 * np.clip(envv * 1.5, 0, 1)        # ~ -16..-18 dB under voice
    music *= duck.astype(np.float32) * 0.9
    sfx = np.zeros(n, np.float32)
    B = sfx_bank()
    for t, name, g in S.SFX:
        x = B[name]; s = int(t * SR)
        if s >= n: continue
        e = min(n, s + len(x)); sfx[s:e] += x[:e - s] * g
    mix = voice * 1.0 + music + sfx * 0.8
    peak = np.max(np.abs(mix))
    if peak > 0.98: mix *= 0.98 / peak
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-ac", "2", out_wav], input=mix.astype(np.float32).tobytes(), check=True)
    print("audio", out_wav, len(mix) / SR, "peak", peak)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../../out/100-soz-mix.wav")
