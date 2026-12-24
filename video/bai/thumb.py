"""YouTube preview: Aibek in front of the palace with a giraffe, a helicopter and the gold card. -> out/bai-preview.png (1280x720)"""
import os; os.environ['QLAB_SS'] = '1.5'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from props import *   # noqa
from PIL import ImageFilter
import places as P
import world
c = Canvas((0, 0, 0)); use(c, palace()); c.img = Image.blend(c.img, Image.new('RGB', c.img.size, (255, 206, 110)), .12); c.d = ImageDraw.Draw(c.img)
lights(c, [(1050, 560, 900, (255, 232, 150), .55)])
coin_rain(c, 1.7, 26)
heli(c, 430, 740, 1.15, .3)
giraffe_face(c, 1640, 440, 1.25, 'calm')
c.img = Image.blend(c.img, c.img.filter(ImageFilter.GaussianBlur(1)), .2); c.d = ImageDraw.Draw(c.img)
card(c, 1370, 235, .5, 12)
aibek(c, 1050, 1400, 1.5, 0, face="cool", arms="wave")
big_text(c, 440, 130, "БАЙДЫҢ", 158, 1, fill=(255, 214, 40), stroke=16)
big_text(c, 440, 310, "БАЛАСЫ?!", 142, 1, fill=(255, 255, 255), stroke=16)
c.img.resize((1920, 1080), Image.LANCZOS).save('/home/user/Qyallab-videos-/out/bai-preview-1920.png'); c.img.resize((1280, 720), Image.LANCZOS).save('/home/user/Qyallab-videos-/out/bai-preview.png')
