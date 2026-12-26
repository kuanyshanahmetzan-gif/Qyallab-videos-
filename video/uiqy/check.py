"""Draw every shot at several moments; print the ones that fail. python3 check.py"""
import sys, os, traceback
os.environ.setdefault('QLAB_SS', '0.5'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E, all as A
from multiprocessing import Pool
def one(k):
    s = A.SHOTS[k]; out = set()
    for u in (.02, .15, .3, .45, .6, .75, .97):
        try: E.frame(A.SHOTS, s.start + s.dur * u)
        except Exception: out.add(traceback.format_exc()[-260:])
    return [(k, round(s.start, 1), x) for x in out]
if __name__ == '__main__':
    with Pool(4) as p: r = [x for q in p.map(one, range(len(A.SHOTS)), chunksize=4) for x in q]
    [print(*x) for x in r]; print('shots', len(A.SHOTS), 'errors', len(r)); print('gaps', [(round(a.end, 2), round(b.start, 2)) for a, b in zip(A.SHOTS, A.SHOTS[1:]) if abs(a.end - b.start) > .02], 'short', [(round(s.start, 1), round(s.dur, 2)) for s in A.SHOTS if s.dur < .6])
