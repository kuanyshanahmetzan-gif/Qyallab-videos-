import sys, os
os.environ.setdefault('QLAB_SS', '1.0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E, all as A
from PIL import Image
ts = [float(x) for x in sys.argv[2:]]
ims = [E.frame(A.SHOTS, T).resize((640, 360)) for T in ts]
cols = 4; rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (640 * cols, 360 * rows))
for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * 640, (i // cols) * 360))
sheet.save(sys.argv[1])
