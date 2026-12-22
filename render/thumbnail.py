"""Vẽ thumbnail 1280x720 cho video dài, cùng phong cách hoạt hình của kênh.
Đọc EP_DIR/thumb.json:
{"line1": "8X BIẾN MẤT", "line2": "NHƯNG AI CŨNG MANG MÁU HỌ", "left": "GEN Z", "right": "8X",
 "left_kind": "GZ", "right_kind": "8X", "badge": "1.000 NĂM"}
Quy tắc: line1 tối đa ~14 ký tự (cú lật), line2 tối đa ~26 ký tự; không lặp nguyên tiêu đề.
Chạy: EP_DIR=../episodes/epNN python3 thumbnail.py  -> EP_DIR/thumbnail.png (và .jpg < 2 MB)
"""
import os, json, random, math
import cairocffi as cairo
from PIL import Image, ImageDraw
from art import *

EP = os.environ.get('EP_DIR', '.')
cfg = json.load(open(os.path.join(EP, 'thumb.json')))

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
c = cairo.Context(s)
# nền: trời hoàng hôn + biển + đảo
sky(c, (0.98, 0.62, 0.35), (1.0, 0.86, 0.55))
sun(c, 640, 330, 120)
sea(c, 420)
c.move_to(80, 720); c.curve_to(250, 430, 1030, 430, 1200, 720); c.close_path()
fill_stroke(c, (0.96, 0.84, 0.58))
from props import palm
# vạch chia hai phe
c.set_source_rgba(0.16, 0.12, 0.13, 0.9); c.set_line_width(8)
c.move_to(640, 470); c.line_to(640, 720); c.stroke()
crowd(c, 150, 600, 540, 700, 26, 86, random.Random(3), cfg.get('left_kind', 'GZ'), "smile", 0.2)
crowd(c, 690, 1140, 540, 700, 26, 86, random.Random(4), cfg.get('right_kind', '8X'), "sad", 0.5)
img = to_pil(s)
d = ImageDraw.Draw(img)

def big(text, y, size, fill):
    f = font(size, "Black")
    while d.textlength(text, font=f) > W - 80 and size > 40:
        size -= 4; f = font(size, "Black")
    d.text((W / 2 + 6, y + 8), text, font=f, fill=(30, 22, 22), anchor="mm")
    d.text((W / 2, y), text, font=f, fill=fill, anchor="mm", stroke_width=10, stroke_fill=(30, 22, 22))

big(cfg['line1'], 95, 118, (255, 214, 64))
big(cfg['line2'], 215, 64, (255, 255, 255))
tag(img, cfg.get('left', 'NHÓM A'), 330, 500, 50, bg=tuple(cfg.get('left_bg', (80, 200, 240))), angle=-5)
tag(img, cfg.get('right', 'NHÓM B'), 915, 500, 50, bg=tuple(cfg.get('right_bg', (250, 140, 60))), angle=5)
# huy hiệu năm
b = cfg.get('badge', '1.000 NĂM')
d.ellipse([1095, 285, 1255, 445], fill=(235, 70, 70), outline=(30, 22, 22), width=7)
d.text((1175, 352), b.split(' ')[0], font=font(44, "Black"), fill=(255, 255, 255), anchor="mm")
d.text((1175, 395), ' '.join(b.split(' ')[1:]), font=font(26, "Black"), fill=(255, 255, 255), anchor="mm")
out = os.path.join(EP, 'thumbnail.png')
img.save(out)
img.save(os.path.join(EP, 'thumbnail.jpg'), quality=90)
print('saved', out)
