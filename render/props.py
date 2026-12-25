"""Đạo cụ và các loại cảnh cho video. Mọi hàm vẽ trên khung 1280x720 (cairo context)."""
import math, random, json
import cairocffi as cairo
from art import *

import os
EP_DIR = os.environ.get('EP_DIR', '.')
_RUN = os.path.join(EP_DIR, 'run.json')
DATA = json.load(open(_RUN)) if os.path.exists(_RUN) else {}
STATS = DATA.get('stats', [])   # thí nghiệm không phải hoang đảo (ví dụ tập 7) không có 'stats'
# màu chấm dân cư trên bản đồ (shots.py của tập có thể đổi: import props; props.COLW = ...)
COLW, COLE = (0.30, 0.70, 0.95), (0.98, 0.55, 0.25)


def base(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    if kind == "day":
        sky(c)
    elif kind == "sunset":
        sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65))
    elif kind == "night":
        sky(c, (0.10, 0.14, 0.30), (0.22, 0.26, 0.45))
    elif kind == "storm":
        sky(c, (0.40, 0.44, 0.50), (0.58, 0.62, 0.66))
    elif kind == "dry":
        sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72))
    return s, c


# ---------- đạo cụ ----------
def net(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -110, -80, 220, 160, 18)
    fill_stroke(c, (0.98, 0.95, 0.85))
    c.set_source_rgb(*OUT); c.set_line_width(2.5)
    for i in range(-90, 100, 22):
        c.move_to(i, -70); c.line_to(i + 40, 70); c.stroke()
        c.move_to(i + 40, -70); c.line_to(i, 70); c.stroke()
    for fx, fy in ((-40, 10), (30, -20), (50, 35)):
        fish(c, fx, fy, 0.7)
    c.restore()


def fish(c, x, y, s=1.0, rgb=(0.35, 0.65, 0.90)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, 0); c.curve_to(-20, -25, 25, -25, 35, 0); c.curve_to(25, 25, -20, 25, -40, 0); c.close_path()
    fill_stroke(c, rgb)
    c.move_to(30, 0); c.line_to(55, -18); c.line_to(55, 18); c.close_path()
    fill_stroke(c, rgb)
    c.set_source_rgb(*OUT); c.arc(-22, -5, 4, 0, 2 * math.pi); c.fill()
    c.restore()


def rack(c, x, y):
    c.set_line_width(7); c.set_source_rgb(0.45, 0.30, 0.18)
    for dx in (-140, 140):
        c.move_to(x + dx, y); c.line_to(x + dx, y - 170); c.stroke()
    c.move_to(x - 160, y - 160); c.line_to(x + 160, y - 160); c.stroke()
    for i, dx in enumerate((-90, -30, 30, 90)):
        c.set_line_width(3); c.set_source_rgb(*OUT)
        c.move_to(x + dx, y - 160); c.line_to(x + dx, y - 130); c.stroke()
        c.save(); c.translate(x + dx, y - 95); c.rotate(math.pi / 2); fish(c, 0, 0, 0.7, (0.75, 0.55, 0.35)); c.restore()
    # khói
    c.set_source_rgba(0.6, 0.6, 0.6, 0.5)
    for i in range(5):
        c.arc(x + 20 * math.sin(i), y - 20 - i * 35, 18 + i * 4, 0, 2 * math.pi); c.fill()


def pot(c, x, y):
    # lửa
    for dx, h in ((-30, 50), (0, 70), (30, 50)):
        c.move_to(x + dx - 18, y); c.curve_to(x + dx - 15, y - h * 0.6, x + dx, y - h, x + dx, y - h)
        c.curve_to(x + dx, y - h, x + dx + 15, y - h * 0.6, x + dx + 18, y); c.close_path()
        fill_stroke(c, (1.0, 0.55, 0.2))
    rr(c, x - 85, y - 150, 170, 110, 30)
    fill_stroke(c, (0.45, 0.40, 0.38))
    c.set_source_rgba(1, 1, 1, 0.7)
    for i in range(3):
        c.arc(x - 30 + i * 30, y - 175 - i * 12, 14, 0, 2 * math.pi); c.fill()
    for i, dx in enumerate((-60, 60)):
        leaf(c, x + dx * 2.2, y - 40, 1.2)


def leaf(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 40); c.curve_to(-40, 10, -30, -40, 0, -50); c.curve_to(30, -40, 40, 10, 0, 40); c.close_path()
    fill_stroke(c, (0.35, 0.75, 0.35))
    c.set_source_rgb(*OUT); c.set_line_width(2); c.move_to(0, 40); c.line_to(0, -45); c.stroke()
    c.restore()


def heart(c, x, y, s=1.0, rgb=(0.95, 0.35, 0.45)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 30); c.curve_to(-60, -10, -30, -55, 0, -25); c.curve_to(30, -55, 60, -10, 0, 30); c.close_path()
    fill_stroke(c, rgb)
    c.restore()


def grave(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, 0); c.line_to(-60, -110); c.arc(0, -110, 60, math.pi, 2 * math.pi); c.line_to(60, 0); c.close_path()
    fill_stroke(c, (0.75, 0.75, 0.78))
    c.set_source_rgb(*OUT); c.set_line_width(5)
    c.move_to(0, -140); c.line_to(0, -60); c.stroke(); c.move_to(-25, -115); c.line_to(25, -115); c.stroke()
    for dx in (-80, 75):
        c.arc(dx, -12, 12, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.85, 0.3), 2)
    c.restore()


def field(c, y0, rows=6, crop=(0.45, 0.75, 0.30)):
    rr(c, -20, y0, W + 40, H - y0 + 20, 0)
    fill_stroke(c, (0.62, 0.45, 0.28))
    rnd = random.Random(2)
    for r in range(rows):
        yy = y0 + 25 + r * (H - y0 - 40) / rows
        for i in range(18):
            xx = 40 + i * 70 + (r % 2) * 35
            c.move_to(xx, yy + 10)
            c.curve_to(xx - 18, yy - 10, xx - 8, yy - 30, xx, yy - 34)
            c.curve_to(xx + 8, yy - 30, xx + 18, yy - 10, xx, yy + 10)
            fill_stroke(c, crop, 2)


def boat(c, x, y, s=1.0, sail=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-150, -30); c.curve_to(-120, 30, 120, 30, 150, -30); c.close_path()
    fill_stroke(c, (0.62, 0.40, 0.22))
    if sail:
        c.set_line_width(6); c.set_source_rgb(0.4, 0.26, 0.15); c.move_to(0, -30); c.line_to(0, -250); c.stroke()
        c.move_to(8, -240); c.curve_to(120, -200, 120, -90, 8, -50); c.close_path()
        fill_stroke(c, (0.98, 0.95, 0.88))
        c.move_to(-8, -220); c.curve_to(-90, -180, -90, -100, -8, -60); c.close_path()
        fill_stroke(c, (0.95, 0.88, 0.75))
    c.restore()


def board(c, x, y):
    rr(c, x - 200, y - 130, 400, 260, 12)
    fill_stroke(c, (0.80, 0.60, 0.38))
    c.set_source_rgb(0.35, 0.22, 0.12); c.set_line_width(5)
    rnd = random.Random(8)
    for r in range(4):
        yy = y - 85 + r * 55
        xx = x - 170
        while xx < x + 160:
            w = rnd.uniform(15, 35)
            kind = rnd.randint(0, 2)
            if kind == 0:
                c.move_to(xx, yy); c.line_to(xx + w, yy + 25)
            elif kind == 1:
                c.arc(xx + w / 2, yy + 12, w / 3, 0, 2 * math.pi)
            else:
                c.move_to(xx, yy + 25); c.line_to(xx + w / 2, yy); c.line_to(xx + w, yy + 25)
            c.stroke()
            xx += w + 14


def terraces(c, cx, y0):
    cols = [(0.45, 0.78, 0.40), (0.40, 0.72, 0.36), (0.36, 0.66, 0.32), (0.32, 0.60, 0.29)]
    for i in range(5):
        w = 1100 - i * 190
        yy = y0 - i * 60
        rr(c, cx - w / 2, yy, w, 70, 20)
        fill_stroke(c, cols[i % 4])
        c.set_source_rgba(0.3, 0.6, 0.9, 0.7)
        rr(c, cx - w / 2 + 20, yy + 10, w - 40, 14, 7); c.fill()


def school(c, x, y):
    rr(c, x - 220, y - 200, 440, 200, 6)
    fill_stroke(c, (0.95, 0.85, 0.65))
    c.move_to(x - 260, y - 195); c.line_to(x, y - 320); c.line_to(x + 260, y - 195); c.close_path()
    fill_stroke(c, (0.85, 0.40, 0.30))
    rr(c, x - 35, y - 110, 70, 110, 5); fill_stroke(c, (0.55, 0.35, 0.20))
    for dx in (-150, 110):
        rr(c, x + dx, y - 160, 50, 50, 4); fill_stroke(c, (0.60, 0.85, 0.95))
    c.arc(x, y - 245, 30, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1))
    c.set_source_rgb(*OUT); c.set_line_width(4)
    c.move_to(x, y - 245); c.line_to(x, y - 265); c.stroke(); c.move_to(x, y - 245); c.line_to(x + 14, y - 245); c.stroke()


def stump(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -35, -60, 70, 60, 6); fill_stroke(c, (0.60, 0.40, 0.24))
    c.save(); c.scale(1, 0.35); c.arc(0, -170, 35, 0, 2 * math.pi); c.restore()
    fill_stroke(c, (0.90, 0.75, 0.50))
    c.restore()


def storm_cloud(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    blobs = ((-70, 0, 55), (0, -30, 70), (75, 0, 55), (0, 15, 55))
    c.set_source_rgb(*OUT)
    for dx, dy, r in blobs:
        c.new_path(); c.arc(dx, dy, r + 3, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.45, 0.48, 0.55)
    for dx, dy, r in blobs:
        c.new_path(); c.arc(dx, dy, r - 1, 0, 2 * math.pi); c.fill()
    c.move_to(-10, 50); c.line_to(-40, 130); c.line_to(0, 125); c.line_to(-25, 210); c.line_to(45, 100); c.line_to(5, 105); c.line_to(30, 50); c.close_path()
    fill_stroke(c, (1.0, 0.85, 0.25))
    c.restore()
    c.set_source_rgba(0.5, 0.65, 0.85, 0.8); c.set_line_width(4)
    rnd = random.Random(4)
    for _ in range(70):
        xx, yy = rnd.uniform(0, W), rnd.uniform(0, H)
        c.move_to(xx, yy); c.line_to(xx - 12, yy + 35); c.stroke()


def virus(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(10):
        a = i * math.pi / 5
        c.set_source_rgb(*OUT); c.set_line_width(5)
        c.move_to(math.cos(a) * 60, math.sin(a) * 60); c.line_to(math.cos(a) * 95, math.sin(a) * 95); c.stroke()
        c.arc(math.cos(a) * 100, math.sin(a) * 100, 14, 0, 2 * math.pi); fill_stroke(c, (0.95, 0.40, 0.45))
    c.arc(0, 0, 70, 0, 2 * math.pi); fill_stroke(c, (0.55, 0.85, 0.45))
    c.restore()


def clash(c, x, y):
    for side, rgb in ((-1, (0.30, 0.70, 0.95)), (1, (0.85, 0.50, 0.25))):
        c.save(); c.translate(x + side * 60, y); c.rotate(side * 0.6)
        rr(c, -10, -160, 20, 200, 8); fill_stroke(c, (0.55, 0.38, 0.22))
        c.move_to(-35, -160); c.line_to(0, -230); c.line_to(35, -160); c.close_path(); fill_stroke(c, (0.75, 0.75, 0.80))
        c.restore()
    for i in range(8):
        a = i * math.pi / 4
        c.move_to(x + math.cos(a) * 30, y - 140 + math.sin(a) * 30)
        c.line_to(x + math.cos(a) * 75, y - 140 + math.sin(a) * 75)
        c.set_source_rgb(1, 0.8, 0.2); c.set_line_width(7); c.stroke()


# ---------- bản đồ đảo nhìn từ trên xuống, theo số liệu mô phỏng ----------
ISLAND = [(-1.0, 0.05), (-0.92, -0.35), (-0.6, -0.62), (-0.15, -0.70), (0.3, -0.62), (0.75, -0.48), (1.0, -0.08),
          (0.9, 0.35), (0.55, 0.62), (0.05, 0.70), (-0.45, 0.62), (-0.85, 0.42)]


def island_map(c, year, label_villages=True):
    st = STATS[max(0, min(len(STATS) - 1, year - 1))]
    c.set_source_rgb(0.25, 0.62, 0.85); c.paint()
    rnd = random.Random(1)
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3)
    for _ in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        c.move_to(x, y); c.line_to(x + 30, y); c.stroke()
    cx, cy, sx, sy = W / 2, H / 2 - 10, 520, 330

    def path(scale=1.0):
        pts = [(cx + px * sx * scale, cy + py * sy * scale) for px, py in ISLAND]
        c.move_to(*pts[0])
        for i in range(len(pts)):
            p0, p1 = pts[i], pts[(i + 1) % len(pts)]
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            c.curve_to(p0[0], p0[1], p0[0], p0[1], mx, my)
        c.close_path()
    path(1.06); c.set_source_rgb(0.96, 0.84, 0.58); c.fill()
    path(1.0); fill_stroke(c, (0.55, 0.80, 0.42), 4)
    # rừng: số cây theo lượng rừng
    frac = st['forest'] / 2000.0
    rnd = random.Random(7)
    ntree = int(140 * frac)
    trees = []
    while len(trees) < ntree:
        px, py = rnd.uniform(-0.75, 0.75), rnd.uniform(-0.5, 0.5)
        if (px / 0.8) ** 2 + (py / 0.55) ** 2 < 1 and abs(px) < 0.6:
            trees.append((cx + px * sx, cy + py * sy))
    for x, y in trees:
        c.move_to(x, y + 14); c.line_to(x - 16, y + 14); c.line_to(x, y - 22); c.line_to(x + 16, y + 14); c.close_path()
        fill_stroke(c, (0.20, 0.55, 0.28), 2)
    # dân cư: 1 chấm = 10 người
    def dots(n, x0, rgb):
        rnd2 = random.Random(int(x0))
        k = max(0, round(n / 4))
        if n > 0:
            c.save(); hut(c, x0, cy - 70, 0.55); c.restore()
        for i in range(k):
            a = rnd2.uniform(0, 2 * math.pi); r = math.sqrt(rnd2.random()) * (45 + 9 * math.sqrt(k))
            x, y = x0 + math.cos(a) * r, cy + math.sin(a) * r * 0.7
            c.arc(x, y, 9, 0, 2 * math.pi); fill_stroke(c, rgb, 2)
    merged = st['popE'] == 0 and year > 40
    if merged:
        # cộng đồng chung lan khắp đảo
        n = st['pop']
        rnd3 = random.Random(3)
        k = round(n / 8)
        for i in range(k):
            while True:
                px, py = rnd3.uniform(-0.95, 0.95), rnd3.uniform(-0.62, 0.62)
                if (px / 0.95) ** 2 + (py / 0.62) ** 2 < 1:
                    break
            gz_share = 1.0
            rgb = (0.55, 0.45, 0.90)
            c.arc(cx + px * sx, cy + py * sy, 6, 0, 2 * math.pi); fill_stroke(c, rgb, 1.5)
    else:
        dots(st['popW'], cx - sx * 0.72, COLW)
        dots(st['popE'], cx + sx * 0.72, COLE)
    return st, merged


def campfire(c, x, y, s=1.0):
    """Đống lửa trại: củi chéo + ngọn lửa."""
    for dx in (-1, 1):
        c.save(); c.translate(x, y); c.rotate(dx * 0.35)
        rr(c, -60 * s, -10 * s, 120 * s, 20 * s, 8 * s); fill_stroke(c, (0.55, 0.36, 0.20), 3)
        c.restore()
    for k, (rgb, h) in enumerate((((0.95, 0.35, 0.20), 120), ((1.0, 0.65, 0.20), 85), ((1.0, 0.90, 0.40), 50))):
        c.move_to(x - 40 * s * h / 120, y - 8 * s)
        c.curve_to(x - 50 * s * h / 120, y - 60 * s * h / 120, x - 5 * s, y - 80 * s * h / 120, x, y - h * s)
        c.curve_to(x + 5 * s, y - 80 * s * h / 120, x + 50 * s * h / 120, y - 60 * s * h / 120, x + 40 * s * h / 120, y - 8 * s)
        c.close_path(); fill_stroke(c, rgb, 3 if k == 0 else 0.01)


def book(c, x, y, s=1.0):
    """Cuốn sách mở (biểu tượng kiến thức hiện đại)."""
    for d in (-1, 1):
        c.move_to(x, y); c.line_to(x + d * 110 * s, y - 20 * s); c.line_to(x + d * 110 * s, y + 90 * s); c.line_to(x, y + 110 * s); c.close_path()
        fill_stroke(c, (0.98, 0.97, 0.92), 4)
        c.set_source_rgb(*OUT); c.set_line_width(3)
        for i in range(4):
            yy = y + 15 * s + i * 20 * s
            c.move_to(x + d * 20 * s, yy + 3 * s); c.line_to(x + d * 90 * s, yy - 10 * s); c.stroke()


def phone(c, x, y, s=1.0, cross=True):
    """Điện thoại (gạch chéo = bị lãng quên)."""
    rr(c, x - 55 * s, y - 100 * s, 110 * s, 200 * s, 18 * s); fill_stroke(c, (0.25, 0.25, 0.30), 4)
    rr(c, x - 43 * s, y - 82 * s, 86 * s, 150 * s, 8 * s); fill_stroke(c, (0.55, 0.80, 0.95), 3)
    if cross:
        c.set_source_rgb(0.90, 0.25, 0.25); c.set_line_width(16 * s)
        c.move_to(x - 90 * s, y - 120 * s); c.line_to(x + 90 * s, y + 120 * s); c.stroke()


def sacks(c, x, y, n=6, s=1.0):
    """Kho lương thực: các bao tải xếp chồng hình tháp (tập 3). x,y = giữa chân đống bao."""
    rows, k = [], n
    r = 1
    while k > 0:
        rows.append(min(r, k)); k -= r; r += 1
    rows = rows[::-1]
    bw, bh = 70 * s, 56 * s
    for i, cnt in enumerate(rows):
        yy = y - (i + 1) * bh * 0.85
        for j in range(cnt):
            xx = x + (j - (cnt - 1) / 2) * bw * 0.95
            rr(c, xx - bw / 2, yy, bw, bh, 18 * s)
            fill_stroke(c, (0.86, 0.72, 0.48), 5 * s)
            c.set_source_rgb(*OUT); c.set_line_width(4 * s)
            c.move_to(xx - bw * 0.2, yy + bh * 0.25); c.line_to(xx + bw * 0.2, yy + bh * 0.25); c.stroke()


def granary(c, x, y, s=1.0, full=1.0):
    """Nhà kho sàn mái lá; full = 0..1 số bao nhìn thấy trong kho."""
    for dx in (-90, 90):
        rr(c, x + dx * s - 8 * s, y - 60 * s, 16 * s, 60 * s, 4 * s); fill_stroke(c, (0.55, 0.38, 0.22), 5 * s)
    rr(c, x - 120 * s, y - 210 * s, 240 * s, 150 * s, 12 * s); fill_stroke(c, (0.80, 0.60, 0.36), 6 * s)
    c.move_to(x - 150 * s, y - 205 * s); c.line_to(x, y - 300 * s); c.line_to(x + 150 * s, y - 205 * s); c.close_path()
    fill_stroke(c, (0.93, 0.80, 0.45), 6 * s)
    rr(c, x - 95 * s, y - 190 * s, 190 * s, 115 * s, 8 * s); fill_stroke(c, (0.30, 0.22, 0.16), 5 * s)
    n = int(round(6 * full))
    if n:
        sacks(c, x, y - 78 * s, n, 0.62 * s)


def feast(c, x, y, s=1.0):
    """Mâm cỗ: bàn thấp với đĩa cá, trái cây, bình nước (tập 3)."""
    rr(c, x - 220 * s, y - 40 * s, 440 * s, 40 * s, 10 * s); fill_stroke(c, (0.70, 0.45, 0.25), 6 * s)
    for dx in (-190, 190):
        rr(c, x + dx * s - 10 * s, y, 20 * s, 50 * s, 4 * s); fill_stroke(c, (0.55, 0.35, 0.20), 5 * s)
    for dx, kind in ((-150, "fish"), (-50, "fruit"), (50, "fish"), (150, "fruit")):
        c.save(); c.scale(1, 0.4); c.arc(x + dx * s, (y - 46 * s) / 0.4, 48 * s, 0, 2 * math.pi); c.restore()
        fill_stroke(c, (0.97, 0.97, 0.95), 5 * s)
        if kind == "fish":
            fish(c, x + dx * s, y - 58 * s, 0.55 * s, (0.98, 0.60, 0.30))
        else:
            for k, col in enumerate(((0.95, 0.30, 0.30), (1.0, 0.80, 0.20), (0.45, 0.80, 0.30))):
                c.arc(x + dx * s + (k - 1) * 22 * s, y - 62 * s - (k == 1) * 14 * s, 15 * s, 0, 2 * math.pi)
                fill_stroke(c, col, 4 * s)


def baby(c, x, y, s=1.0):
    """Em bé quấn khăn."""
    rr(c, x - 34 * s, y - 50 * s, 68 * s, 70 * s, 30 * s); fill_stroke(c, (0.98, 0.85, 0.90), 5 * s)
    c.arc(x, y - 58 * s, 26 * s, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.86, 0.72), 5 * s)
    c.set_source_rgb(*OUT)
    for dx in (-9, 9):
        c.arc(x + dx * s, y - 58 * s, 3.5 * s, 0, 2 * math.pi); c.fill()
