"""Free stand-in voice (Piper kk_KZ-issai-high, ISSAI KazakhTTS2, CC-BY-4.0): one wav per line -> public/audio/orta/NN.wav
usage: python3 draft_voice.py <kk_KZ-issai-high.onnx>.  The final ElevenLabs lines go to the same folder as NN.mp3 and win over the wav."""
import os, sys, wave, numpy as np
from piper import PiperVoice
from piper.config import SynthesisConfig
from lines import LINES
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.abspath(D + '/../../public/audio/orta') + '/'
v = PiperVoice.load(sys.argv[1]); sr = v.config.sample_rate; SPK = {'nur': (0, .92), 'butler': (1, .95), 'chefs': (0, .9)}
for i, (who, _, text, _) in enumerate(LINES):
    s, ln = SPK[who]; a = np.concatenate([np.concatenate([c.audio_float_array, np.zeros(int(.12 * sr), np.float32)]) for c in v.synthesize(text, SynthesisConfig(speaker_id=s, length_scale=ln))])
    w = wave.open(f'{O}{i:02d}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a, -1, 1) * 32000).astype('<i2').tobytes())
