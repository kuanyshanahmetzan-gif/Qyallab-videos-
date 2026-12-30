"""contact sheets for checking: python3 sheets.py <outdir> [shot-from shot-to] — a frame near the end of every shot."""
import sys, os
os.environ.setdefault('QLAB_SS', '1.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E, all as A
from PIL import Image, ImageDraw
from multiprocessing import Pool
def one(k):
    s = A.SHOTS[k]; T = s.start + s.dur * 0.82
    im = E.frame(A.SHOTS, T).resize((480, 270)); ImageDraw.Draw(im).text((4, 254), f'{k} {T:.1f}', fill=(255, 0, 255)); return im
if __name__ == '__main__':
    r = range(int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else range(len(A.SHOTS))
    with Pool(4) as p: ims = p.map(one, r, chunksize=6)
    for n in range(0, len(ims), 28):
        S = Image.new('RGB', (1920, 1890)); [S.paste(im, ((i % 4) * 480, (i // 4) * 270)) for i, im in enumerate(ims[n:n + 28])]
        S.save(f'{sys.argv[1]}/sheet{n // 28}.png')
    print(len(ims))
