"""Voice + a few natural sound effects (no music: the owner asked for none). Writes out/aken-audio.m4a.
SFX files are earlier ElevenLabs downloads kept outside git (SND)."""
import sys, os, json, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
SND = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/396919907219/scratchpad/snd/files'
OUT = '/home/user/Qyallab-videos-/out/'
SR = 44100
TL = json.load(open(os.path.join(D, 'timeline.json')))
LN = {(l['scene'], l['idx']): l for l in TL['lines']}
SCS = TL['scenes']
TOTAL = TL['total'] + 10.5; N = int(TOTAL * SR)
def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.nan_to_num(np.frombuffer(r.stdout, np.float32).copy())
def rms(x):
    x = x[np.abs(x) > 1e-3]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-6
voice = np.zeros(N, np.float32); v = load(OUT + 'aken-voice.wav'); voice[:len(v)] = v[:N]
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
put(S(0, 2) - 0.2, 'gasp', 0.3, 1.5)
put(S(0, 5), 'tick', 0.25, 6.0)               # the watch
put(S(0, 6) - 0.3, 'rumble', 0.2, 2.0)         # rewind
put(S(0, 14) - 0.5, 'tick', 0.3, 3.0); put(S(0, 14) + 2.0, 'sparkle', 0.3, 2.0)
put(S(1, 2) - 0.2, 'gasp', 0.3, 1.5)
put(S(2, 4) + 2.6, 'ping', 0.25, 0.6)          # car horn moment
put(S(2, 8) - 0.8, 'street', 0.2, 4.0)
put(S(2, 9), 'tick', 0.22, 3.0)
put(S(3, 1) - 0.4, 'ping', 0.2, 0.6); put(S(3, 1) + 0.4, 'ping', 0.2, 0.6)
put(S(3, 15) + 0.3, 'pages', 0.25, 2.0)
put(S(4, 1) - 0.6, 'bell', 0.25, 2.0)          # school
put(S(4, 7) - 0.1, 'gasp', 0.25, 1.2)
put(S(4, 13), 'pages', 0.2, 2.0)
put(S(5, 9) - 0.6, 'cheer', 0.3, 3.0)          # concert
put(S(5, 11) - 0.5, 'camera', 0.2, 0.6)        # the cup breaks
put(S(6, 1) - 0.5, 'tick', 0.15, 8.0)
put(S(6, 11) + 1.2, 'sparkle', 0.4, 2.5)
put(S(7, 5) - 0.5, 'cheer', 0.3, 4.0)          # football final
put(S(7, 8) - 0.3, 'cheer', 0.35, 3.0)
put(S(7, 10), 'tick', 0.3, 2.0); put(S(7, 11) + 1.0, 'sparkle', 0.35, 2.0)
mix = voice + sfx
mix *= 0.97 / max(1e-6, np.abs(mix).max())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', OUT + 'aken-audio.m4a'],
               input=mix.astype(np.float32).tobytes(), check=True)
print('ok', TOTAL)
