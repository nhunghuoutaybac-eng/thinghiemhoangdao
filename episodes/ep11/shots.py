"""Danh sách cảnh cho thí nghiệm 11 "Xuyên không về làng cổ", khớp 49 câu lời đọc (seed 44, run.json + base.json)."""
import random, json, math
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "render"))
from art import *
from props import *

BLUE = (80, 200, 240); YELLOW = (255, 205, 60); RED = (235, 80, 80); GREEN = (110, 210, 110)
WHITE = (255, 255, 255); GOLD = (255, 200, 40); PURPLE = (200, 150, 240); ORANGE = (250, 150, 60)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85); NIGHT = (0.12, 0.15, 0.13)
RUN = json.load(open(os.path.join(HERE, "run.json")))
BASE = json.load(open(os.path.join(HERE, "base.json")))
HIST = RUN["hist"]; SNAPS = RUN["snaps"]; YL = RUN["ylog"]; BYL = BASE["ylog"]
CAL_LABEL = "NĂM"
YOU, TU, BA, CUN = 5, 11, 23, 31   # seed hình nhân vật
YC = (1.0, 0.80, 0.15)


def T(text, x, y, size=46, bg=YELLOW, fg=(40, 30, 30), angle=-3):
    return dict(text=text, x=x, y=y, size=size, bg=bg, fg=fg, angle=angle)


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)


def plain(rgb):
    def f(c):
        c.set_source_rgb(*rgb); c.paint()
    return f


def B(a, b, w=1.0, cal=None):
    return S(plain(CREAM), [], cal=cal, big=(a, b), w=w)


def D(a, b=None, col=YELLOW, w=1.0):
    tg = [T(a, 640, 340 if b else 360, 58, col)]
    if b:
        tg.append(T(b, 640, 450, 42, WHITE, angle=3))
    return S(plain(DARK), tg, w=w)


def lab(c, text, x, y, col, size=24, center=False):
    c.select_font_face("Montserrat", 0, 1); c.set_font_size(size)
    if center:
        ext = c.text_extents(text); x -= ext[4] / 2
    c.set_source_rgb(*col); c.move_to(x, y); c.show_text(text)


def yr(m):
    return (m - 1) // 12 + 1


# ---------- phong cảnh làng ----------
def village(fn=None, dry=False):
    def f(c):
        if dry: sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72))
        else: sky(c)
        sun(c, 1120, 110, 50 if not dry else 70)
        if not dry: cloud(c, 170, 110, 30)
        hill(c, 980, 470, 900, 220, (0.55, 0.70, 0.40) if dry else (0.45, 0.78, 0.40))
        rr(c, -20, 470, 1320, 270, 0); fill_stroke(c, (0.80, 0.66, 0.42) if dry else (0.58, 0.80, 0.42), 0.01)
        for x, s in ((150, 0.9), (330, 1.1), (1150, 1.0)):
            hut(c, x, 500, s)
        if fn: fn(c)
    return f


def one(c, seed, x=640, y=690, s=140, mood="smile", kind="ND"):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def you(c, x=640, y=690, s=140, mood="smile"):
    one(c, YOU, x, y, s, mood, "HD")


def crowd_v(c, n=10, mood="flat", x0=700, x1=1200):
    crowd(c, x0, x1, 600, 700, n, 95, random.Random(7), "ND", mood, 0.4)


# ---------- đạo cụ mới ----------
def compass(c, x, y, s=1.0, ang=-0.5):
    """Bát nước, chiếc lá nổi, cây kim chỉ hướng."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.45); c.arc(0, 0, 150, 0, 6.2832); c.restore(); fill_stroke(c, (0.75, 0.55, 0.35), 5)
    c.save(); c.scale(1, 0.4); c.arc(0, -10, 125, 0, 6.2832); c.restore(); fill_stroke(c, (0.55, 0.80, 0.95), 4)
    c.move_to(-130, 0); c.curve_to(-110, 80, 110, 80, 130, 0); fill_stroke(c, (0.75, 0.55, 0.35), 5)
    c.save(); c.translate(0, -14); c.rotate(ang); c.scale(1.6, 0.6)
    c.move_to(0, 38); c.curve_to(-38, 10, -30, -38, 0, -46); c.curve_to(30, -38, 38, 10, 0, 38); c.close_path(); c.restore()
    fill_stroke(c, (0.35, 0.75, 0.35), 4)
    c.save(); c.translate(0, -18); c.rotate(ang)
    c.set_line_width(7); c.set_source_rgb(0.85, 0.20, 0.20); c.move_to(0, 0); c.line_to(80, 0); c.stroke()
    c.set_source_rgb(0.70, 0.72, 0.78); c.move_to(0, 0); c.line_to(-80, 0); c.stroke()
    c.restore()
    c.restore()


def lemon(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, dx in enumerate((-90, 0, 90)):
        c.save(); c.translate(dx, 0); c.scale(1, 0.75); c.arc(0, 0, 50, 0, 6.2832); c.restore()
        fill_stroke(c, (1.0, 0.90, 0.25), 4)
        rr(c, dx - 20, -60, 8, 30, 2); fill_stroke(c, (0.85, 0.50, 0.25), 2)
        rr(c, dx + 12, -60, 8, 30, 2); fill_stroke(c, (0.75, 0.78, 0.82), 2)
    c.set_source_rgb(*OUT); c.set_line_width(3)
    c.move_to(-74, -60); c.curve_to(-60, -100, -30, -100, -16, -60); c.stroke()
    c.move_to(16, -60); c.curve_to(30, -100, 60, -100, 74, -60); c.stroke()
    # bóng đèn nhỏ
    c.move_to(-110, -60); c.line_to(-150, -130); c.stroke(); c.move_to(106, -60); c.line_to(150, -130); c.stroke()
    c.arc(0, -175, 34, 0, 6.2832); fill_stroke(c, (1.0, 0.95, 0.55), 4)
    c.move_to(-150, -130); c.line_to(-14, -150); c.stroke(); c.move_to(150, -130); c.line_to(14, -150); c.stroke()
    c.restore()


def soap(c, x, y, s=1.0, broken=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -80, -45, 160, 90, 26); fill_stroke(c, (0.95, 0.85, 0.65) if not broken else (0.70, 0.62, 0.50), 5)
    if broken:
        c.set_source_rgb(*OUT); c.set_line_width(4); c.move_to(-10, -45); c.line_to(10, -5); c.line_to(-8, 20); c.line_to(6, 45); c.stroke()
    else:
        c.set_source_rgba(1, 1, 1, 0.8)
        for bx, by, r in ((-60, -70, 16), (-25, -90, 11), (20, -78, 14), (60, -95, 9)):
            c.arc(bx, by, r, 0, 6.2832); c.fill()
    c.restore()


def press(c, x, y, s=1.0, ok=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-110, 110):
        rr(c, dx - 12, -260, 24, 260, 4); fill_stroke(c, (0.55, 0.38, 0.22), 5)
    rr(c, -140, -280, 280, 30, 6); fill_stroke(c, (0.55, 0.38, 0.22), 5)
    c.set_source_rgb(*OUT); c.set_line_width(8); c.move_to(0, -250); c.line_to(0, -160); c.stroke()
    c.move_to(-70, -215); c.line_to(70, -215); c.stroke()
    rr(c, -80, -160, 160, 30, 4); fill_stroke(c, (0.45, 0.45, 0.50), 4)
    rr(c, -120, -90, 240, 40, 6); fill_stroke(c, (0.55, 0.38, 0.22), 5)
    rr(c, -70, -120, 140, 30, 3); fill_stroke(c, (1, 1, 1), 3)
    if ok:
        c.set_source_rgb(*OUT); c.set_line_width(2)
        for i in range(3): c.move_to(-55, -112 + i * 8); c.line_to(55, -112 + i * 8); c.stroke()
    else:
        c.set_source_rgb(0.9, 0.25, 0.25); c.set_line_width(14)
        c.move_to(-150, -300); c.line_to(150, 20); c.stroke(); c.move_to(150, -300); c.line_to(-150, 20); c.stroke()
    c.restore()


def wheel(c, x, y, r=150, ang=0.0):
    c.save(); c.translate(x, y)
    c.arc(0, 0, r, 0, 6.2832); c.set_source_rgb(0.55, 0.38, 0.22); c.set_line_width(14); c.stroke()
    for k in range(8):
        a = ang + k * math.pi / 4
        c.set_line_width(8); c.move_to(0, 0); c.line_to(r * math.cos(a), r * math.sin(a)); c.stroke()
        c.save(); c.translate(r * math.cos(a), r * math.sin(a)); c.rotate(a)
        rr(c, -14, -26, 28, 52, 6); fill_stroke(c, (0.62, 0.45, 0.28), 4); c.restore()
    c.arc(0, 0, 22, 0, 6.2832); fill_stroke(c, (0.45, 0.30, 0.20), 4)
    c.restore()
    rr(c, x - 260, y + r - 30, 520, 60, 10); fill_stroke(c, (0.45, 0.70, 0.95), 4)


def barrow(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(-80, -30, 32, 0, 6.2832); fill_stroke(c, (0.40, 0.30, 0.22), 5)
    c.move_to(-130, -90); c.line_to(80, -90); c.line_to(40, -40); c.line_to(-110, -40); c.close_path(); fill_stroke(c, (0.62, 0.45, 0.28), 5)
    c.set_source_rgb(*OUT); c.set_line_width(8); c.move_to(60, -70); c.line_to(170, -20); c.stroke()
    sacks(c, -30, -88, 3, 0.55)
    c.restore()


def boil(c, x, y):
    pot(c, x, y)


# ---------- lưới dân làng theo niềm tin ----------
def snap(m):
    best = SNAPS[0]
    for s in SNAPS:
        if s['m'] <= m: best = s
    return best


def tcol(t):
    g = (0.55, 0.55, 0.58); gr = (0.35, 0.80, 0.40)
    return tuple(g[i] + (gr[i] - g[i]) * min(1, t / 0.6) for i in range(3))


def grid(m, hl=('BÀ TƯ', 'ANH BA', 'CÚN'), legend=True):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        P = snap(m)['p']
        n = len(P)
        cols = 16 if n <= 144 else 18
        dx = 52 if cols == 16 else 47
        gx0, gy0, dy = 140, 290, 40
        for k, (t, na, nm) in enumerate(P):
            r_, q = divmod(k, cols)
            x, y = gx0 + q * dx, gy0 + r_ * dy
            if nm in hl:
                c.set_source_rgba(1, 1, 1, 0.3); c.arc(x, y, 20, 0, 6.2832); c.fill()
            c.arc(x, y, 13, 0, 6.2832); fill_stroke(c, tcol(t), 3)
            if na:
                c.arc(x, y, 6.5, 0, 6.2832); fill_stroke(c, (1.0, 0.85, 0.2), 2)
        for k, (t, na, nm) in enumerate(P):
            if nm in hl:
                r_, q = divmod(k, cols); x, y = gx0 + q * dx, gy0 + r_ * dy
                c.select_font_face("Montserrat", 0, 1); c.set_font_size(17); w_ = c.text_extents(nm)[4]
                rr(c, x + 16, y - 30, w_ + 14, 24, 6); fill_stroke(c, (1.0, 0.85, 0.2), 2)
                lab(c, nm, x + 23, y - 12, OUT, 17)
        if legend:
            adopt = sum(1 for p in P if p[1] > 0)
            hi = sum(1 for p in P if p[0] >= 0.4)
            x0 = 1010
            c.arc(x0, 330, 14, 0, 6.2832); fill_stroke(c, tcol(0), 3); lab(c, "CHƯA TIN", x0 + 26, 338, (1, 1, 1), 19)
            c.arc(x0, 385, 14, 0, 6.2832); fill_stroke(c, tcol(1), 3); lab(c, "TIN BẠN", x0 + 26, 393, (1, 1, 1), 19)
            c.arc(x0, 440, 14, 0, 6.2832); fill_stroke(c, tcol(0.3), 3)
            c.arc(x0, 440, 6.5, 0, 6.2832); fill_stroke(c, (1.0, 0.85, 0.2), 2); lab(c, "LÀM THEO", x0 + 26, 448, (1, 1, 1), 19)
            lab(c, f"{n} NGƯỜI", x0 - 10, 510, (1, 1, 1), 24)
            lab(c, f"{adopt} LÀM THEO", x0 - 10, 548, (1.0, 0.85, 0.2), 22)
            lab(c, f"THÁNG {m}", x0 - 10, 590, (0.7, 0.75, 0.8), 20)
    return f


X0, X1, Y0, Y1 = 130, 1040, 250, 610


def trust(m, marks=()):
    """Điểm tin tưởng trung bình (0–100) theo tháng."""
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        span = max(48, min(240, int(m * 1.12)))
        sx = lambda mm: X0 + (X1 - X0) * mm / span
        sy = lambda v: Y1 - (Y1 - Y0) * v / 100
        c.set_source_rgb(0.32, 0.40, 0.36); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        for v in (50, 100):
            c.set_dash([8, 8]); c.set_line_width(2); c.set_source_rgb(0.4, 0.48, 0.44); c.move_to(X0, sy(v)); c.line_to(X1, sy(v)); c.stroke(); c.set_dash([])
            lab(c, str(v), X0 - 46, sy(v) + 8, (0.7, 0.78, 0.74), 18)
        lab(c, "0", X0 - 30, Y1 + 8, (0.7, 0.78, 0.74), 18)
        lab(c, "ĐIỂM TIN TƯỞNG", X0 + 10, Y0 - 18, (0.7, 0.78, 0.74), 18)
        c.set_source_rgb(0.35, 0.85, 0.45); c.set_line_width(7)
        c.move_to(sx(0), sy(5))
        for h in HIST[:m]: c.line_to(sx(h['m']), sy(h['mt'] * 100))
        c.stroke()
        v = HIST[m - 1]['mt'] * 100
        c.arc(sx(m), sy(v), 10, 0, 6.2832); fill_stroke(c, (0.35, 0.85, 0.45), 4)
        lab(c, f"{int(round(v))}", min(sx(m) + 16, X1 - 20), sy(v) - 12, (1, 1, 1), 28)
        for mm, txt in marks:
            if mm <= m:
                x = sx(mm); y = sy(HIST[mm - 1]['mt'] * 100)
                c.set_source_rgb(1.0, 0.85, 0.2); c.set_line_width(2); c.move_to(x, y - 12); c.line_to(x, Y0 + 20); c.stroke()
                lab(c, txt, x, Y0 + 14, (1.0, 0.85, 0.2), 17, True)
        lab(c, f"THÁNG {m}", X1 - 110, Y1 + 34, (0.7, 0.78, 0.74), 20)
    return f


def pop(y):
    """Dân số làng có bạn và làng không có bạn theo năm."""
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        sx = lambda yy: X0 + (X1 - X0) * yy / 20
        sy = lambda v: Y1 - (Y1 - Y0) * (v - 50) / 100
        c.set_source_rgb(0.32, 0.40, 0.36); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        for v in (50, 100, 150):
            lab(c, str(v), X0 - 50, sy(v) + 8, (0.7, 0.78, 0.74), 18)
        c.set_dash([8, 8]); c.set_line_width(2); c.set_source_rgb(0.5, 0.56, 0.52); c.move_to(X0, sy(100)); c.line_to(X1, sy(100)); c.stroke(); c.set_dash([])
        for yy in range(1, 21):
            if BYL[yy - 1]['harvest'] < 1 and yy <= y:
                c.set_source_rgba(0.95, 0.55, 0.2, 0.25); c.rectangle(sx(yy - 1), Y0, sx(1) - X0, Y1 - Y0); c.fill()
        labs = []
        for data, col, name in ((BYL, (0.85, 0.45, 0.45), "KHÔNG CÓ BẠN"), (YL, (1.0, 0.80, 0.15), "CÓ BẠN")):
            c.set_source_rgb(*col); c.set_line_width(7); c.move_to(sx(0), sy(100))
            for d in data[:y]: c.line_to(sx(d['year']), sy(d['pop']))
            c.stroke()
            v = data[y - 1]['pop']
            c.arc(sx(y), sy(v), 10, 0, 6.2832); fill_stroke(c, col, 4)
            labs.append([sy(v), str(v), col, sx(y)])
        labs.sort()
        if labs[1][0] - labs[0][0] < 34: labs[1][0] = labs[0][0] + 34
        for yv, t, col, x in labs:
            lab(c, t, x + 16 if x < X1 - 60 else x - 62, yv + 8 if x < X1 - 60 else yv - 16, col, 28)
        for j, (col, name) in enumerate((((1.0, 0.80, 0.15), "LÀNG CÓ BẠN"), ((0.85, 0.45, 0.45), "LÀNG KHÔNG CÓ BẠN"))):
            rr(c, X0 + 30, Y0 + 14 + j * 34, 34, 12, 4); c.set_source_rgb(*col); c.fill()
            lab(c, name, X0 + 74, Y0 + 27 + j * 34, col, 20)
        lab(c, "DÂN SỐ", X0 + 10, Y0 - 18, (0.7, 0.78, 0.74), 18)
        c.set_source_rgba(0.95, 0.55, 0.2, 0.6); c.rectangle(X0, Y1 + 20, 22, 18); c.fill()
        lab(c, "NĂM MẤT MÙA", X0 + 30, Y1 + 36, (0.85, 0.75, 0.6), 18)
    return f


ITEMS = [('nuoc', "ĐUN SÔI NƯỚC"), ('xaphong', "XÀ PHÒNG"), ('phan', "PHÂN Ủ"), ('luan', "LUÂN CANH"), ('xe', "XE CÚT KÍT"),
         ('kho', "KHO LƯƠNG"), ('guong', "GUỒNG NƯỚC"), ('labàn', "LA BÀN"), ('pin', "PIN CHANH"), ('mayin', "MÁY IN")]


def techs(m, hl=None):
    """Bảng 10 thứ bạn biết: đã làm xong hay chưa, số lần hỏng tới tháng m."""
    def f(c):
        c.set_source_rgb(*CREAM); c.paint()
        done = {e['k']: e['m'] for e in RUN['events'] if e['ev'] == 'done'}
        fails = {}
        for e in RUN['events']:
            if e['ev'] == 'fail' and e['m'] <= m: fails[e['k']] = fails.get(e['k'], 0) + 1
        for i, (k, name) in enumerate(ITEMS):
            col, row = divmod(i, 5)
            x, y = 150 + col * 520, 205 + row * 76
            ok = k in done and done[k] <= m
            rr(c, x, y, 470, 66, 16)
            fill_stroke(c, (0.75, 0.92, 0.70) if ok else (1, 1, 1), 4 if k != hl else 7)
            if k == hl:
                c.set_source_rgb(0.9, 0.3, 0.3); c.set_line_width(6); rr(c, x - 6, y - 6, 482, 78, 20); c.stroke()
            lab(c, name, x + 24, y + 43, OUT, 26)
            if ok: lab(c, "XONG", x + 380, y + 43, (0.15, 0.55, 0.2), 22)
            if fails.get(k):
                lab(c, f"HỎNG {fails[k]}", x + 250, y + 43, (0.85, 0.25, 0.25), 22)
    return f


def hdr(text, col, sub):
    tg = [T(text, 590, 110, 48, col)]
    if sub: tg.append(T(sub, 590, 185, 34, WHITE, angle=3))
    return tg


def SG(m, text, hl=('BÀ TƯ', 'ANH BA', 'CÚN'), col=GOLD, sub=None):
    return S(grid(m, hl), hdr(text, col, sub), cal=yr(m))


def ST(m, text, marks=(), col=GOLD, sub=None):
    return S(trust(m, marks), hdr(text, col, sub), cal=yr(m))


def SPOP(y, text, col=GOLD, sub=None):
    return S(pop(y), hdr(text, col, sub), cal=y)


def STE(m, text, hl=None, col=GOLD):
    return S(techs(m, hl), [T(text, 590, 100, 40, col)], cal=yr(m))


def SP(fn, text, m=None, col=GOLD, sub=None, size=52, dry=False):
    tg = [T(text, 590 if m else 640, 100, size, col)]
    if sub: tg.append(T(sub, 640, 195, 38, RED, WHITE, 3))
    return S(village(fn, dry), tg, cal=yr(m) if m else None)


MK = ((35, "LA BÀN"), (38, "PIN"), (137, "MÁY IN"))


def town4(c):
    you(c, 250, 690, 120)
    one(c, TU, 510, 690, 110, "flat"); one(c, BA, 770, 690, 120); one(c, CUN, 1030, 690, 85)
    for x, n in ((250, "BẠN"), (510, "BÀ TƯ"), (770, "ANH BA • 30"), (1030, "CÚN • 8")):
        lab(c, n, x, 380, (0.2, 0.15, 0.15), 26, True)


SHOTS = [
    # 0
    [SP(lambda c: (you(c, 420, 690, 150, "flat"), crowd_v(c, 9)), "XUYÊN KHÔNG VỀ LÀNG CỔ?"), D("THỬ TRÊN MÁY TÍNH", "SẼ RA SAO NẾU…")],
    # 1
    [SP(lambda c: (soap(c, 330, 520), wheel(c, 680, 420, 110), press(c, 1060, 640, 0.8)), "XÀ PHÒNG • GUỒNG NƯỚC • MÁY IN", size=40),
     SP(lambda c: (compass(c, 640, 560, 1.3), you(c, 1050, 690, 130)), "THỨ ĐỔI CẢ LÀNG: CÂY KIM KHÂU", size=40), B("13 LẦN HỎNG", "CHIẾC MÁY IN: HƠN 7 NĂM")],
    # 2
    [D("KIẾN THỨC CÓ CỨU AI?", "NẾU KHÔNG AI NGHE BẠN", RED)],
    # 3
    [D("THÍ NGHIỆM HOANG ĐẢO", "SẼ RA SAO NẾU…"), SP(lambda c: (you(c, 300, 690, 150), crowd_v(c, 12, "flat")), "LÀNG CỔ 100 NGƯỜI + BẠN", size=46)],
    # 4
    [STE(1, "10 THỨ BẠN BIẾT LÀM")],
    # 5
    [B("40%", "XÀ PHÒNG THÀNH CÔNG MỖI LẦN THỬ"), B("25%", "MÁY IN THÀNH CÔNG MỖI LẦN THỬ")],
    # 6
    [B("4 • 8 • 3", "NGƯỜI PHỤ: KHO • GUỒNG • MÁY IN")],
    # 7
    [D("CHỈ DÙNG NẾU TIN BẠN", col=BLUE), B("5/100", "ĐIỂM TIN TƯỞNG LÚC ĐẦU")],
    # 8
    [SP(lambda c: (you(c, 380, 690, 140), crowd_v(c, 10, "smile")), "TIN: THẤY ĐIỀU KỲ DIỆU", size=46), SP(lambda c: (you(c, 380, 690, 140, "sad"), crowd_v(c, 10, "flat")), "MẤT TIN: THẤT BẠI", col=RED, size=46)],
    # 9
    [D("2 LÀNG GIỐNG HỆT", "CÙNG NĂM ĐƯỢC & MẤT MÙA"), SPOP(1, "CÓ BẠN vs KHÔNG CÓ BẠN")],
    # 10
    [D("LÀM THỨ HỮU ÍCH TRƯỚC", col=GREEN), SP(town4, "BẠN • BÀ TƯ • ANH BA • CÚN", size=42)],
    # 11
    [SP(lambda c: (boil(c, 420, 640), you(c, 800, 690, 140), crowd_v(c, 5, "flat", 950, 1220)), "THÁNG 1: ĐUN SÔI NƯỚC", 1), SG(3, "0 NGƯỜI LÀM THEO", col=RED)],
    # 12
    [SP(lambda c: (soap(c, 420, 560, 1.3, True), you(c, 850, 690, 140, "sad")), "XÀ PHÒNG: HỎNG", 5, RED), STE(23, "HỎNG 9 LẦN • GẦN 2 NĂM", 'xaphong', RED)],
    # 13
    [ST(12, "ĐIỂM TIN TƯỞNG ≈ 0", col=RED), SP(lambda c: (one(c, TU, 640, 690, 140, "flat"), grave(c, 1000, 690, 0.8)), "BÀ TƯ: CHƯA TỪNG TIN", 11, size=46)],
    # 14
    [STE(33, "PHÂN Ủ • LUÂN CANH • XE CÚT KÍT", 'xe')],
    # 15
    [SG(30, "THÁNG 30: ĐÚNG 1 NGƯỜI", col=RED), ST(33, "GẦN 3 NĂM KHÔNG AI NGHE", col=RED)],
    # 16
    [D("KIẾN THỨC KHÔNG SAI", "CHỈ LÀ CHƯA AI TIN")],
    # 17
    [SP(lambda c: (compass(c, 640, 560, 1.4, -0.3), you(c, 1060, 690, 130)), "THÁNG 34: KIM KHÂU + LÁ + NƯỚC", 34, size=42)],
    # 18
    [SP(lambda c: (compass(c, 380, 580, 1.0), crowd_v(c, 14, "smile", 640, 1220)), "CẢ LÀNG KÉO ĐẾN XEM", 35), ST(35, "8 → 27", MK)],
    # 19
    [SP(lambda c: (lemon(c, 640, 600, 1.2),), "PIN TỪ QUẢ CHANH", 38), ST(38, "THÁNG 38: GẦN 38", MK), SG(42, "ANH BA LÀM THEO", ('ANH BA',))],
    # 20
    [D("0 HẠT LÚA", "NHƯNG NGƯỜI TA CHỊU NGHE")],
    # 21
    [SP(lambda c: (granary(c, 420, 690, 1.0, 0.7), you(c, 820, 690, 130), crowd_v(c, 6, "smile", 950, 1220)), "THÁNG 39: KHO LƯƠNG", 39),
     SP(lambda c: (wheel(c, 640, 450, 150, 0.4),), "THÁNG 51: GUỒNG NƯỚC QUAY", 51)],
    # 22
    [SG(42, "THÁNG 42: 29 NGƯỜI"), SG(60, "THÁNG 60: 74/111 NGƯỜI")],
    # 23
    [SPOP(5, "NĂM 5: 111 vs 105"), B("+30% vs +10%", "LƯƠNG THỰC DƯ: CÓ BẠN vs KHÔNG CÓ BẠN", cal=5)],
    # 24
    [SP(lambda c: (barrow(c, 460, 690, 1.1), one(c, CUN, 800, 690, 125)), "CÚN 14 TUỔI: XE CÚT KÍT", 75, size=46)],
    # 25
    [SP(lambda c: (crowd_v(c, 10, "sad", 300, 1100),), "NĂM 6: MẤT MÙA", 61, RED, dry=True), SPOP(6, "KHÔNG CÓ BẠN: 14 CHẾT ĐÓI", RED, "105 → 90")],
    # 26
    [SP(lambda c: (wheel(c, 330, 470, 110, 0.9), granary(c, 900, 690, 0.9, 1.0)), "LÀNG CÓ BẠN: VẪN ĐỦ ĂN", 66, GREEN), SPOP(6, "0 CHẾT ĐÓI • 114 NGƯỜI", GREEN)],
    # 27
    [B("4 vs 0", "NĂM 8: CHẾT ĐÓI • KHÔNG CÓ BẠN vs CÓ BẠN", cal=8)],
    # 28
    [SP(lambda c: (crowd_v(c, 14, "smile", 250, 1100),), "CON CÁI CÓ CƠM ĂN", 80), ST(84, "THẤY TẬN MẮT", MK)],
    # 29
    [SP(lambda c: (press(c, 520, 690, 1.0, False), you(c, 920, 690, 130, "sad")), "MÁY IN: THÁNG 52 → HỎNG", 71, RED, size=46), STE(100, "MÁY IN: HỎNG, HỎNG, HỎNG…", 'mayin', RED)],
    # 30
    [ST(131, "58 → 29", MK, RED)],
    # 31
    [SP(lambda c: (press(c, 520, 690, 1.0, True), you(c, 920, 690, 130)), "THÁNG 137: IN ĐƯỢC!", 137), ST(137, "VỌT LÊN 63", MK)],
    # 32
    [B("0 HẠT LÚA", "MÁY IN TRONG MÔ PHỎNG NÀY", cal=12), B("~134", "NGƯỜI NẾU BỎ MÁY IN (VẪN Y HỆT)", cal=12)],
    # 33
    [SPOP(18, "NĂM 17–18: HẠN 2 NĂM", RED, "KHÔNG CÓ BẠN: +15 CHẾT ĐÓI")],
    # 34
    [SPOP(20, "SAU 20 NĂM: 136 vs 73"), B("33 vs 0", "NGƯỜI CHẾT ĐÓI TRONG 20 NĂM", cal=20)],
    # 35
    [ST(240, "TIN TƯỞNG: 95/100", MK), SG(240, "75 NGƯỜI DÙNG CẢ 5 THỨ", ('CÚN',))],
    # 36
    [ST(48, "MỌI THỨ BẮT ĐẦU Ở THÁNG 34", MK)],
    # 37
    [D("CHẠY LẠI 60 LẦN", "MỖI LẦN MỘT LÀNG MỚI")],
    # 38
    [B("59/60", "LẦN LÀNG CÓ BẠN ĐÔNG HƠN"), B("113 vs 83", "DÂN SỐ TRUNG VỊ SAU 20 NĂM"), B("55/60", "LẦN LÀNG KHÔNG CÓ BẠN DƯỚI 100")],
    # 39
    [B("1.461 vs 230", "CHẾT ĐÓI CỘNG 60 LẦN: KHÔNG CÓ vs CÓ BẠN"), B("NĂM 6", "MỚI CÓ 1 NỬA NGƯỜI LỚN ĐUN SÔI NƯỚC")],
    # 40
    [D("BỎ TỪNG THỨ MỘT", "XEM LÀNG THIẾU GÌ"), B("~113", "BỎ MÁY IN: GẦN NHƯ KHÔNG ĐỔI")],
    # 41
    [B("~97", "BỎ LA BÀN: DÂN SỐ TRUNG VỊ"), B("3 → 13", "CHẾT ĐÓI TRUNG VỊ KHI BỎ LA BÀN"), SP(lambda c: (compass(c, 640, 560, 1.4),), "THỨ VÔ DỤNG NHẤT = QUAN TRỌNG NHẤT", size=40)],
    # 42
    [B("~107 • 7", "MÁY IN TRƯỚC: DÂN SỐ • CHẾT ĐÓI")],
    # 43
    [B("~109 • 3", "LA BÀN TRƯỚC RỒI XEN KẼ")],
    # 44
    [D("KHÔNG PHẢI BIẾT BAO NHIÊU", "MÀ LÀ BAO LÂU MỚI ĐƯỢC TIN")],
    # 45
    [B("1. CẦN NGƯỜI TIN", "KIẾN THỨC ĐÚNG CHƯA ĐỦ"), B("2. ĐIỀU NHỎ", "MỞ ĐƯỜNG CHO ĐIỀU LỚN"), B("3. HOÀNH TRÁNG", "CHƯA CHẮC CÓ ÍCH NHẤT")],
    # 46
    [D("MÔ PHỎNG GIẢ ĐỊNH", "KHÔNG PHẢI LỊCH SỬ THẬT"), D("GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI", w=0.8)],
    # 47
    [SP(lambda c: (compass(c, 420, 580, 1.0), you(c, 860, 690, 140)), "CHO THẤY MỘT ĐIỀU NHỎ TRƯỚC", size=44)],
    # 48
    [SP(lambda c: you(c, 640, 690, 150), "BẠN SẼ LÀM GÌ ĐẦU TIÊN?", sub="BÌNH LUẬN NGAY")],
]
assert len(SHOTS) == 49, len(SHOTS)

ANCH = {}
