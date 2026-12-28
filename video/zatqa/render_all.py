import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
t = time.time()
E.render(None, 0.0, E.TL["total"] + 3.2, '/home/user/Qyallab-videos-/out/zatqa-video.mp4', workers=int(sys.argv[1]) if len(sys.argv) > 1 else 4)
print('done', time.time() - t)
