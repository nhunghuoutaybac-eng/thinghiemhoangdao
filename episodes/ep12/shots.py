"""Danh sách cảnh cho thí nghiệm 12 "Trúng số 10 tỷ", khớp 50 câu lời đọc (seed 44, run.json + stats.json)."""
import random, json, math
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "render"))
from art import *
from props import *

BLUE = (80, 200, 240); YELLOW = (255, 205, 60); RED = (235, 80, 80); GREEN = (110, 210, 110)
WHITE = (255, 255, 255); GOLD = (255, 200, 40); PURPLE = (200, 150, 240)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85); NIGHT = (0.09, 0.17, 0.15)
RUN = json.load(open(os.path.join(HERE, "run.json")))
ST = json.load(open(os.path.join(HERE, "stats.json")))
H, SNAPS = RUN["hist"], RUN["snaps"]
YOU_I, LAN_I, TUNG_I = 0, 66, 62
NAMES = {YOU_I: "BẠN", LAN_I: "CHỊ LAN", TUNG_I: "ANH TÙNG"}
YC = (1.0, 0.80, 0.15)
LINE = {YOU_I: (YC, 8), LAN_I: ((0.45, 0.88, 0.55), 6), TUNG_I: ((0.45, 0.70, 1.0), 6)}
YOU, LAN, TUNG = 7, 8, 31   # seed hình nhân vật
CAL_LABEL = "THÁNG"
MONEY = (0.40, 0.78, 0.45)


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


def money(v):
    """định dạng triệu đồng -> chuỗi ngắn"""
    if abs(v) >= 1000:
        s = f"{v / 1000:.1f}".replace(".", ",")
        return s.replace(",0", "") + " TỶ"
    return f"{int(round(v))} TR"


# ---------- phong cảnh thị trấn ----------
def town(fn=None, dusk=False):
    def f(c):
        if dusk: sky(c, (0.98, 0.66, 0.45), (1.0, 0.86, 0.65))
        else: sky(c)
        sun(c, 1120, 110, 50)
        cloud(c, 170, 110, 30)
        hill(c, 980, 470, 900, 220, (0.50, 0.76, 0.45))
        rr(c, -20, 480, 1320, 260, 0); fill_stroke(c, (0.80, 0.80, 0.78), 0.01)
        for x, s in ((120, 0.8), (1180, 0.9)):
            hut(c, x, 500, s)
        if fn: fn(c)
    return f


def one(c, seed, x=640, y=690, s=140, mood="smile", kind="VP"):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def you(c, x=640, y=690, s=140, mood="smile", rich=False):
    one(c, YOU, x, y, s, mood, "VP")


def lan(c, x=640, y=690, s=140, mood="smile"):
    one(c, LAN, x, y, s, mood, "TK")


def tung(c, x=640, y=690, s=140, mood="smile"):
    one(c, TUNG, x, y, s, mood, "HG")


def crowd_t(c, n=10, mood="smile", x0=700, x1=1200):
    crowd(c, x0, x1, 600, 700, n, 95, random.Random(9), "GZ", mood, 0.0)


# ---------- đạo cụ mới ----------
def note(c, x, y, s=1.0, ang=0.0):
    """một cọc tiền xanh"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rr(c, -60, -30, 120, 60, 8); fill_stroke(c, MONEY, 4)
    c.arc(0, 0, 16, 0, 6.2832); c.set_source_rgba(0.2, 0.45, 0.25, 0.8); c.set_line_width(4); c.stroke()
    rr(c, -14, -32, 28, 64, 2); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
    c.restore()


def stack(c, x, y, n, s=0.8):
    for k in range(n):
        note(c, x + ((k % 3) - 1) * 6, y - k * 22 * s, s, 0.02 * ((k % 5) - 2))


def ticket(c, x, y, s=1.0, ang=-0.12):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rr(c, -150, -80, 300, 160, 14); fill_stroke(c, (1.0, 0.92, 0.55), 5)
    c.set_source_rgb(0.85, 0.25, 0.25); c.set_line_width(4); c.set_dash([8, 7])
    c.move_to(80, -80); c.line_to(80, 80); c.stroke(); c.set_dash([])
    c.restore()
    c.save(); c.translate(x, y); c.rotate(ang)
    lab(c, "VÉ SỐ", -130 * s, -30 * s, (0.75, 0.15, 0.15), int(34 * s))
    lab(c, "10 TỶ", -130 * s, 40 * s, (0.30, 0.20, 0.10), int(54 * s))
    c.restore()


def house(c, x, y, s=1.0, sold=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -120, -150, 240, 150, 6); fill_stroke(c, (0.98, 0.90, 0.78), 5)
    c.move_to(-150, -150); c.line_to(0, -260); c.line_to(150, -150); c.close_path(); fill_stroke(c, (0.85, 0.35, 0.30), 5)
    rr(c, -30, -90, 60, 90, 4); fill_stroke(c, (0.55, 0.38, 0.22), 4)
    for dx in (-85, 55):
        rr(c, dx, -125, 30, 30, 3); fill_stroke(c, (0.60, 0.85, 1.0), 3)
    if sold:
        c.save(); c.rotate(-0.25); rr(c, -120, -150, 240, 60, 8); fill_stroke(c, (0.92, 0.25, 0.25), 5); c.restore()
    c.restore()
    if sold:
        c.save(); c.translate(x, y); c.rotate(-0.25)
        lab(c, "ĐÃ BÁN", -70 * s, -105 * s, (1, 1, 1), int(40 * s)); c.restore()


def car(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -150, -70, 300, 70, 22); fill_stroke(c, (0.30, 0.55, 0.95), 5)
    c.move_to(-90, -70); c.line_to(-55, -125); c.line_to(60, -125); c.line_to(100, -70); c.close_path(); fill_stroke(c, (0.30, 0.55, 0.95), 5)
    c.move_to(-75, -75); c.line_to(-48, -115); c.line_to(0, -115); c.line_to(0, -75); c.close_path(); fill_stroke(c, (0.75, 0.90, 1.0), 3)
    c.move_to(12, -75); c.line_to(12, -115); c.line_to(54, -115); c.line_to(84, -75); c.close_path(); fill_stroke(c, (0.75, 0.90, 1.0), 3)
    for dx in (-90, 90):
        c.arc(dx, 0, 30, 0, 6.2832); fill_stroke(c, (0.20, 0.20, 0.22), 5)
        c.arc(dx, 0, 12, 0, 6.2832); fill_stroke(c, (0.75, 0.75, 0.78), 3)
    c.restore()


def bubble(c, x, y, text, w=260):
    c.select_font_face("Montserrat", 0, 1); c.set_font_size(30); w = max(w, c.text_extents(text)[4] + 50)
    rr(c, x - w / 2, y - 45, w, 80, 24); fill_stroke(c, (1, 1, 1), 4)
    c.move_to(x - 20, y + 35); c.line_to(x - 40, y + 70); c.line_to(x + 10, y + 35); fill_stroke(c, (1, 1, 1), 4)
    lab(c, text, x, y + 10, (0.2, 0.15, 0.15), 30, True)


def chart_box(c):
    c.set_source_rgb(*NIGHT); c.paint()


X0, X1, Y0, Y1 = 150, 1040, 240, 600


# ---------- biểu đồ tài sản theo tháng ----------
def nw(m, who=(YOU_I,), top=None, start_line=True, m0=0):
    def f(c):
        chart_box(c)
        tp = top or max(max(SNAPS[d][i] for d in range(m0, m) for i in who), 200) * 1.12
        span = 120 - m0
        sx = lambda d: X0 + (X1 - X0) * (d - m0) / span
        sy = lambda v: Y1 - (Y1 - Y0) * max(min(v, tp), 0) / tp
        c.set_source_rgb(0.30, 0.42, 0.40); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        for yy in range(0, 11):
            if yy * 12 < m0: continue
            x = sx(yy * 12)
            c.move_to(x, Y1); c.line_to(x, Y1 + 8); c.stroke()
        lab(c, "0", X0 - 30, Y1 + 8, (0.7, 0.8, 0.78))
        lab(c, money(tp / 1.12), X0 - 120, sy(tp / 1.12) + 8, (0.7, 0.8, 0.78), 20)
        lab(c, f"NĂM {m0 // 12 + 1}", sx(m0) + 4, Y1 + 34, (0.7, 0.8, 0.78), 18)
        lab(c, "NĂM 10", sx(108) + 4, Y1 + 34, (0.7, 0.8, 0.78), 18)
        if start_line and tp < 3000:
            c.set_source_rgb(0.6, 0.7, 0.68); c.set_line_width(3); c.set_dash([12, 9]); c.move_to(X0, sy(80)); c.line_to(X1, sy(80)); c.stroke(); c.set_dash([])
            lab(c, "80 TR = TRƯỚC KHI TRÚNG", X0 + 10, sy(80) - 10, (0.7, 0.8, 0.78), 17)
        labs = []
        for i in sorted(who, key=lambda i: i == YOU_I):
            col, lw = LINE[i]
            c.set_source_rgb(*col); c.set_line_width(lw)
            if m0 == 0:
                c.move_to(sx(0), sy(SNAPS[0][i] if i else 80))
            else:
                c.move_to(sx(m0), sy(SNAPS[m0 - 1][i]))
            for d in range(m0, m): c.line_to(sx(d + 1), sy(SNAPS[d][i]))
            c.stroke()
            x, y = sx(m), sy(SNAPS[m - 1][i])
            c.arc(x, y, 10, 0, 6.2832); fill_stroke(c, col, 4)
            labs.append([y, i, x, col])
        labs.sort()
        for k in range(1, len(labs)):
            if labs[k][0] - labs[k - 1][0] < 30: labs[k][0] = labs[k - 1][0] + 30
        for y, i, x, col in labs:
            t_ = f"{NAMES[i]} {money(SNAPS[m - 1][i])}"
            c.select_font_face("Montserrat", 0, 1); c.set_font_size(24); w_ = c.text_extents(t_)[4]
            lab(c, t_, min(x + 18, 1265 - w_), min(y + 8, Y1 + 30), col, 24)
    return f


# ---------- 101 cột xếp hạng (căn bậc hai để thấy cả người nghèo) ----------
def ladder(m, who=(YOU_I,)):
    def f(c):
        chart_box(c)
        cs = SNAPS[m - 1]
        order = sorted(range(101), key=lambda i: (-cs[i], i))
        mx = math.sqrt(max(cs[order[0]], 100))
        bw = (X1 - X0) / 101
        hk = sorted(order.index(i) for i in who); off = {}
        for n_, k_ in enumerate(hk):
            off[k_] = 34 if n_ and (k_ - hk[n_ - 1]) * bw < 170 and not off.get(hk[n_ - 1]) else 0
        for k, i in enumerate(order):
            h = max(2.0, (Y1 - Y0 - 50) * math.sqrt(max(cs[i], 0)) / mx)
            x = X0 + k * bw
            col = YC if i == YOU_I else (LINE[i][0] if i in LINE else (0.45, 0.62, 0.60))
            c.rectangle(x + 1, Y1 - h, bw - 2, h); c.set_source_rgb(*col); c.fill()
            if i in who:
                c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.rectangle(x - 1, Y1 - h - 2, bw + 2, h + 2); c.stroke()
                rank = k + 1
                ty = max(Y1 - h - 22, Y0 - 5) - off.get(k, 0)
                lab(c, f"{NAMES[i]} #{rank}", min(max(x + bw / 2, X0 + 70), X1 - 70), ty, (1, 1, 1), 22, True)
        lab(c, "GIÀU NHẤT", X0, Y1 + 30, (0.7, 0.8, 0.78), 20)
        lab(c, "NGHÈO NHẤT", X1 - 130, Y1 + 30, (0.7, 0.8, 0.78), 20)
    return f


# ---------- chi tiêu mỗi tháng ----------
def spend(m):
    def f(c):
        chart_box(c)
        tp = 120
        bw = (X1 - X0) / 120
        for d in range(m):
            v = H[d]['spend']; h = (Y1 - Y0) * min(v, tp) / tp
            c.rectangle(X0 + d * bw + 1, Y1 - h, bw - 2, h); c.set_source_rgb(0.95, 0.55, 0.30); c.fill()
        y10 = Y1 - (Y1 - Y0) * 10 / tp
        c.set_source_rgb(0.8, 0.9, 0.85); c.set_line_width(3); c.set_dash([10, 8]); c.move_to(X0, y10); c.line_to(X1, y10); c.stroke(); c.set_dash([])
        lab(c, "10 TR = NGÀY XƯA", X1 + 14, y10 + 6, (0.8, 0.9, 0.85), 18)
        c.set_source_rgb(0.30, 0.42, 0.40); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        v = H[m - 1]['spend']
        lab(c, f"THÁNG {m}: {money(v)}/THÁNG", min(X0 + m * bw + 10, X1 - 330), min(Y1 - (Y1 - Y0) * min(v, tp) / tp - 14, Y1 - 120), (1, 0.8, 0.6), 24)
        lab(c, "TIÊU MỖI THÁNG", X0, Y0 - 20, (0.7, 0.8, 0.78), 20)
    return f


# ---------- lưới 101 người: ai biết chuyện ----------
def know(m, n_override=None):
    def f(c):
        chart_box(c)
        n = n_override if n_override is not None else H[m - 1]['know']
        rnd = random.Random(3); idx = list(range(1, 101)); rnd.shuffle(idx)
        lit = set(idx[:n])
        cols = 13; gx0, gy0, dx, dy = 170, 270, 62, 44
        for k in range(101):
            r_, q = divmod(k, cols)
            x, y = gx0 + q * dx, gy0 + r_ * dy
            if k == 0:
                c.arc(x, y, 18, 0, 6.2832); fill_stroke(c, YC, 3); continue
            on = k in lit
            c.arc(x, y, 13 if on else 9, 0, 6.2832); fill_stroke(c, (0.95, 0.45, 0.40) if on else (0.35, 0.48, 0.46), 3)
        lab(c, f"{n}/100", 1010, 380, (0.95, 0.55, 0.50), 64 if n < 100 else 54)
        lab(c, "NGƯỜI BIẾT", 1010, 425, (1, 1, 1), 26)
        lab(c, "BẠN TRÚNG SỐ", 1010, 460, (1, 1, 1), 26)
    return f


# ---------- 10 tỷ đi đâu ----------
def where(k=4):
    items = [("TIÊU XÀI", 6550, (0.95, 0.55, 0.30)), ("CHO VAY MẤT", 4106, (0.90, 0.35, 0.35)),
             ("NHÀ + XE LỖ", 1163, (0.65, 0.55, 0.95)), ("LÀM ĂN", -200, (0.45, 0.85, 0.55))]
    def f(c):
        chart_box(c)
        for j, (name, v, col) in enumerate(items[:k]):
            y = 270 + j * 85
            w = 680 * abs(v) / 6550
            rr(c, 420, y, max(w, 14), 56, 10); fill_stroke(c, col, 3)
            lab(c, name, 120, y + 38, (1, 1, 1), 30)
            lab(c, ("+" if v < 0 else "−") + money(abs(v)), 430 + max(w, 14), y + 38, col, 30)
    return f


def hdr(text, col, sub):
    tg = [T(text, 590, 110, 50, col)]
    if sub: tg.append(T(sub, 590, 185, 36, WHITE, angle=3))
    return tg


def SN(m, text, who=(YOU_I,), col=GOLD, sub=None, top=None, m0=0):
    return S(nw(m, who, top, m0=m0), hdr(text, col, sub), cal=m)


def SL(m, text, who=(YOU_I,), col=GOLD, sub=None):
    return S(ladder(m, who), hdr(text, col, sub), cal=m)


def SS(m, text, col=GOLD, sub=None):
    return S(spend(m), hdr(text, col, sub), cal=m)


def SK(m, text, col=GOLD, sub=None):
    return S(know(m), hdr(text, col, sub), cal=m)


def SP(fn, text, m=None, col=GOLD, sub=None, size=52, dusk=False):
    tg = [T(text, 590 if m else 640, 100, size, col)]
    if sub: tg.append(T(sub, 640, 200, 40, RED, WHITE, 3))
    return S(town(fn, dusk), tg, cal=m)


def trio(c):
    you(c, 330, 690, 125); tung(c, 640, 690, 125); lan(c, 950, 690, 125)
    for x, n in ((330, "BẠN"), (640, "ANH TÙNG"), (950, "CHỊ LAN")):
        lab(c, n, x, 330, (0.2, 0.15, 0.15), 28, True)


SHOTS = [
    # 0
    [SP(lambda c: (ticket(c, 420, 520, 1.2), you(c, 900, 690, 150)), "TRÚNG SỐ 10 TỶ?"), D("10 NĂM SAU", "BẠN Ở ĐÂU?")],
    # 1
    [SL(1, "THÁNG 1: GIÀU NHẤT"), SL(96, "NĂM THỨ 8: NGHÈO NHẤT", col=RED), SP(lambda c: (lan(c, 640, 690, 150),), "NGƯỜI GIÀU NHẤT: TỪNG VAY BẠN", size=40)],
    # 2
    [D("KHÔNG PHẢI VÌ", "LÀM ĂN THUA LỖ", RED)],
    # 3
    [D("THÍ NGHIỆM HOANG ĐẢO", "SẼ RA SAO NẾU…"), SP(lambda c: (you(c, 300, 690, 150), crowd_t(c, 12)), "THỊ TRẤN 100 NGƯỜI + BẠN", size=46)],
    # 4
    [SP(lambda c: (crowd_t(c, 12, "smile", 200, 1100),), "LƯƠNG 7–20 TR • LÃI 0,4%/THÁNG", size=40), SP(lambda c: (you(c, 420, 690, 150), stack(c, 860, 640, 3)), "BẠN: LƯƠNG 12 • TIÊU 10 • CÓ 80 TR", size=38)],
    # 5
    [SP(lambda c: (ticket(c, 640, 480, 1.4),), "THÁNG 1: TRÚNG 10 TỶ", 1), D("120 THÁNG = 10 NĂM", "3 LUẬT CHƠI")],
    # 6
    [D("LUẬT 1: TIÊU THEO THÓI QUEN", "~1% TÀI SẢN MỖI THÁNG", BLUE), D("TĂNG NHANH", "GIẢM RẤT CHẬM", RED)],
    # 7
    [SK(1, "LUẬT 2: TIN LAN ĐI", sub="LÚC ĐẦU: 8 NGƯỜI THÂN"), SP(lambda c: (you(c, 380, 690, 140, rich=True), tung(c, 880, 690, 140), bubble(c, 960, 380, "CHO VAY NHÉ?")), "CHỈ 1/4 ĐƯỢC TRẢ LẠI", col=RED, size=46)],
    # 8
    [D("LUẬT 3: GÓP VỐN LÀM ĂN", "LÃI • HÒA • MẤT TRẮNG", PURPLE), B("60%", "SỐ VỤ LÀM ĂN MẤT TRẮNG")],
    # 9
    [SP(trio, "BẠN • ANH TÙNG • CHỊ LAN", size=44)],
    # 10
    [SL(1, "HƠN 10 TỶ", sub="NGƯỜI THỨ 2: ~297 TR"), B("GẤP 30+", "LẦN NGƯỜI GIÀU THỨ HAI", cal=1)],
    # 11
    [SP(lambda c: (car(c, 450, 640, 1.1), you(c, 900, 690, 140, rich=True)), "THÁNG 2: XE 1 TỶ", 2), SP(lambda c: (house(c, 450, 650, 1.1), you(c, 900, 690, 140, rich=True)), "THÁNG 5: NHÀ 2,5 TỶ", 5), SP(lambda c: (you(c, 640, 690, 150, rich=True),), "THÁNG 7: NGHỈ VIỆC", 7, RED)],
    # 12
    [SS(1, "TRƯỚC: 10 TR/THÁNG"), SS(14, "THÁNG 14: GẦN 105 TR", RED, sub="GẤP HƠN 10 LẦN"), SP(lambda c: (you(c, 420, 690, 150, rich=True), stack(c, 860, 640, 6)), "100 TR CÓ VẺ CHẲNG LÀ BAO", size=42)],
    # 13
    [SK(1, "THÁNG 1: 8 NGƯỜI BIẾT"), SK(7, "THÁNG 7: 57 NGƯỜI"), SK(12, "THÁNG 12: 95 NGƯỜI"), SK(18, "THÁNG 18: CẢ THỊ TRẤN", RED)],
    # 14
    [B("30 LẦN", "BỊ HỎI VAY TRONG NĂM ĐẦU", cal=12), B("14 LẦN", "BẠN ĐỒNG Ý • CHO ĐI ~1,4 TỶ", cal=12)],
    # 15
    [SP(lambda c: (tung(c, 420, 690, 150), bubble(c, 520, 360, "LẦN NÀY NỮA THÔI"), you(c, 920, 690, 140, rich=True)), "ANH TÙNG: 4 LẦN • 477 TR", size=46)],
    # 16
    [SP(lambda c: (lan(c, 420, 690, 150), stack(c, 860, 640, 2)), "CHỊ LAN: VAY 179 TR", size=46), SP(lambda c: (lan(c, 420, 690, 150), stack(c, 860, 640, 4)), "LƯƠNG ~18 TR • ĐỂ DÀNH 15%", size=44)],
    # 17
    [D("KHÔNG PHẢI NGƯỜI LẠ", col=RED), B("~1,8 TỶ", "8 NGƯỜI HỌ HÀNG NHẬN"), B("60 NGƯỜI", "TỪNG CẦM TIỀN CỦA BẠN")],
    # 18
    [B("229 LẦN", "BỊ HỎI VAY TRONG 10 NĂM"), B("144 • 85", "LẦN TỪ CHỐI • LẦN CHO"), B("5,7 → 1,6", "TỶ CHO ĐI → TỶ ĐƯỢC TRẢ")],
    # 19
    [D("NĂM THỨ 2: GÓP VỐN", col=PURPLE), B("475 TR", "THÁNG 13 GÓP → MẤT TRẮNG", cal=25)],
    # 20
    [B("637 → 1,6 TỶ", "THÁNG 14 GÓP → TRÚNG LỚN", cal=26)],
    # 21
    [B("2 • 2 • 2", "THẮNG • HÒA • MẤT TRẮNG"), B("2,1 → 2,3 TỶ", "GÓP VÀO → NHẬN VỀ")],
    # 22
    [D("LÀM ĂN KHÔNG LÀM BẠN MẤT TIỀN", "VẬY 10 TỶ ĐI ĐÂU?")],
    # 23
    [SN(24, "CUỐI NĂM 2: ~4,7 TỶ"), SS(24, "THÓI QUEN: HƠN 80 TR/THÁNG", RED)],
    # 24
    [SN(48, "THÁNG 48: TIỀN MẶT ~111 TR", col=RED), SP(lambda c: (you(c, 640, 690, 150, "flat"),), "ĐI LÀM LẠI: LƯƠNG 10 TR", 48)],
    # 25
    [B("41 THÁNG", "NGHỈ VIỆC • BỎ LỠ ~490 TR LƯƠNG")],
    # 26
    [SP(lambda c: (house(c, 450, 650, 1.1, True), you(c, 900, 690, 140, "sad")), "BÁN NHÀ: 2,5 → 2,1 TỶ", 50, RED, size=46)],
    # 27
    [SL(54, "VẪN GIÀU NHẤT…"), SS(60, "TIÊU 60–70 TR • KIẾM 10 TR", RED)],
    # 28
    [SL(73, "THÁNG 73: LẦN CUỐI ĐỨNG ĐẦU", (YOU_I, LAN_I))],
    # 29
    [SN(72, "NGƯỜI THỨ 2: CHỊ LAN", (YOU_I, LAN_I)), SN(72, "512 TR → 817 TR", (LAN_I,), col=GREEN, sub="CHƯA BAO GIỜ ĐI LÙI", m0=12)],
    # 30
    [SL(78, "THÁNG 78: HẠNG 13", (YOU_I, LAN_I)), SL(86, "THÁNG 86: HẠNG 55", (YOU_I, LAN_I), RED), SP(lambda c: (car(c, 450, 640, 1.0), you(c, 900, 690, 140, "sad")), "BÁN XE: 1 TỶ → 212 TR", 89, RED, size=46)],
    # 31
    [SN(94, "THÁNG 94: ~61 TR", (YOU_I, LAN_I), col=RED, m0=72), SL(96, "THÁNG 96: NGHÈO NHẤT", (YOU_I, LAN_I), RED)],
    # 32
    [SS(120, "NĂM 10: ~11,5 TR/THÁNG")],
    # 33
    [S(where(1), hdr("10 TỶ ĐI ĐÂU?", GOLD, None)), S(where(2), hdr("10 TỶ ĐI ĐÂU?", GOLD, None)), S(where(4), hdr("10 TỶ ĐI ĐÂU?", GOLD, None))],
    # 34
    [SL(120, "CÒN 12 TR • HẠNG 101/101", (YOU_I, TUNG_I), RED), SN(120, "ANH TÙNG: ~544 TR", (YOU_I, TUNG_I), col=BLUE, m0=72)],
    # 35
    [SN(120, "GIÀU NHẤT: CHỊ LAN ~1,1 TỶ", (YOU_I, LAN_I), col=GREEN, m0=72), SP(lambda c: (lan(c, 640, 690, 160),), "ĐI LÀM • ĐỂ DÀNH • 10 NĂM", size=46)],
    # 36
    [SN(120, "TỪNG GẤP 30+ LẦN", (YOU_I, LAN_I)), D("KHÔNG PHẢI 1 SAI LẦM LỚN", "MÀ LÀ HÀNG TRĂM QUYẾT ĐỊNH NHỎ")],
    # 37
    [D("CHẠY LẠI 60 LẦN", "CÙNG 10 TỶ • CÙNG 3 LUẬT")],
    # 38
    [B("47/60", "LẦN TRẮNG TAY TRƯỚC NĂM 10"), B("THÁNG 95", "TRUNG VỊ ≈ NĂM THỨ 8")],
    # 39
    [B("59/60", "LẦN MẤT VỊ TRÍ GIÀU NHẤT"), B("43/60", "LẦN NGHÈO NHẤT SAU 10 NĂM")],
    # 40
    [B("60/60 • 50/60", "NGHỈ VIỆC • PHẢI BÁN NHÀ")],
    # 41
    [B("6,2 • 4,4 TỶ", "TRUNG VỊ: TIÊU • CHO VAY"), B("12/60", "LẦN LÀM ĂN CÓ LÃI")],
    # 42
    [D("NẾU GIỮ BÍ MẬT?", col=BLUE), B("47 → 19", "SỐ LẦN TRẮNG TAY / 60")],
    # 43
    [B("1 TỶ: 60/60", "TIÊU HẾT • TRUNG VỊ 34 THÁNG"), B("50 TỶ: 12/60", "VẪN TRẮNG TAY")],
    # 44
    [D("LUẬT KHÁC: GIỮ GỐC", "CHỈ TIÊU TIỀN LÃI", GREEN)],
    # 45
    [B("0/60", "LẦN TRẮNG TAY"), B("~8,6 TỶ", "TRUNG VỊ CÒN LẠI SAU 10 NĂM"), SP(lambda c: (ticket(c, 640, 480, 1.3),), "CÙNG 1 TỜ VÉ SỐ, KHÁC CÁCH TIÊU", size=40)],
    # 46
    [B("1. TIỀN NHIỀU", "KHÔNG GIỮ ĐƯỢC NGƯỜI TIÊU NHIỀU"), B("2. THÓI QUEN", "TĂNG NHANH • GIẢM CHẬM"), B("3. KHOẢN NHỎ", "LỚN HƠN MỌI VỤ THUA LỖ")],
    # 47
    [D("MÔ PHỎNG GIẢ ĐỊNH", "KHÔNG PHẢI LỜI KHUYÊN TÀI CHÍNH"), D("GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI", w=0.8)],
    # 48
    [SP(lambda c: (lan(c, 640, 690, 150),), "GIỮ THÓI QUEN TỐT LÂU NHẤT", size=44)],
    # 49
    [SP(lambda c: (ticket(c, 400, 500, 1.0), you(c, 880, 690, 150)), "VIỆC ĐẦU TIÊN BẠN LÀM?", sub="BÌNH LUẬN NGAY")],
]
assert len(SHOTS) == 50, len(SHOTS)

ANCH = {}
