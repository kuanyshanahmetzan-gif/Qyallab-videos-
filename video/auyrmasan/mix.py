"""Voice + a few natural sound effects (no music: the owner asked for none). Writes out/auyrmasan-audio.m4a.
SFX files are earlier ElevenLabs downloads kept outside git (SND)."""
import sys, os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
SND = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/396919907219/scratchpad/snd/files'
OUT = '/home/user/Qyallab-videos-/out/'
SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json')))
LN = {(l['scene'], l['idx']): l for l in TL['lines']}
SCS = TL['scenes']
TOTAL = TL['total'] + 2.0; N = int(TOTAL * SR)
def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.nan_to_num(np.frombuffer(r.stdout, np.float32).copy())
def rms(x):
    x = x[np.abs(x) > 1e-3]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-6
voice = np.zeros(N, np.float32); v = load(OUT + 'auyrmasan-voice.wav'); voice[:len(v)] = v[:N]
VR = rms(voice)
sfx = np.zeros(N, np.float32); cache = {}
def put(t, name, gain=0.3, dur=None, off=0.0, fade=0.3):
    if name not in cache:
        x = load(os.path.join(SND, f's_{name}.mp3')); cache[name] = x / (rms(x) + 1e-9)
    x = cache[name][int(off * SR):]
    if dur: x = x[:int(dur * SR)]
    x = x.copy(); f = min(len(x) // 2, int(fade * SR))
    if f > 0: x[-f:] *= np.linspace(1, 0, f); x[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    a = int(t * SR); b = min(N, a + len(x)); sfx[a:b] += x[:b - a] * gain * VR
def S(sc, i): return LN[(sc, i)]['start']
put(S(0, 4) + 0.3, 'sparkle', 0.35, 2.5)       # shooting star
put(S(0, 6) + 0.2, 'sparkle', 0.3, 2.0)
put(S(0, 8), 'tick', 0.18, 4.0)                # night hospital corridor
put(S(1, 7) - 0.3, 'tea', 0.25, 3.0)           # hot pan sizzle
put(S(2, 1) - 0.6, 'bell', 0.25, 2.0)          # school
put(S(2, 11), 'ping', 0.3, 0.6); put(S(2, 11) + 0.7, 'ping', 0.3, 0.6); put(S(2, 11) + 1.4, 'ping', 0.3, 0.6)
put(S(3, 1) - 0.5, 'cheer', 0.25, 2.5)         # studio audience
put(S(3, 1) + 0.5, 'camera', 0.25, 1.0)
put(S(3, 19) - 0.1, 'cheer', 0.35, 2.5)        # ҚАЙ-ҚАЙ
put(S(4, 12) + 0.2, 'alarm', 0.22, 3.0)        # fire alarm analogy
put(S(4, 13), 'alarm', 0.14, 2.0)
put(S(5, 7) - 0.4, 'siren', 0.28, 4.5)         # ambulance
put(S(5, 8) - 0.6, 'door', 0.25, 1.2)
put(S(6, 3) + 3.5, 'sparkle', 0.3, 2.5)        # second star
put(S(6, 9), 'cheer', 0.15, 2.0)               # friends laughing
put(S(7, 1) + 9.0, 'ping', 0.3, 0.6)
mix = voice + sfx
mix *= 0.97 / max(1e-6, np.abs(mix).max())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', OUT + 'auyrmasan-audio.m4a'],
               input=mix.astype(np.float32).tobytes(), check=True)
print('ok', TOTAL)
