"""Danh sách cảnh cho thí nghiệm 13 "10 mục tiêu năm mới", khớp 47 câu lời đọc (seed 53, run.json + stats.json + batch.json)."""
import random, json, math
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "render"))
from art import *
from props import *

BLUE = (80, 200, 240); YELLOW = (255, 205, 60); RED = (235, 80, 80); GREEN = (110, 210, 110)
WHITE = (255, 255, 255); GOLD = (255, 200, 40); PURPLE = (200, 150, 240)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85); NIGHT = (0.10, 0.14, 0.22)
RUN = json.load(open(os.path.join(HERE, "run.json")))
ST = json.load(open(os.path.join(HERE, "stats.json")))
DAYS = RUN["days"]
CAL_LABEL = "NGÀY"
NAMES = ["TẬP THỂ DỤC", "ĐỌC SÁCH", "DẬY 6 GIỜ", "HỌC TIẾNG ANH", "BỎ TRÀ SỮA", "TIẾT KIỆM 50K", "NGỦ TRƯỚC 23H", "UỐNG ĐỦ NƯỚC", "VIẾT NHẬT KÝ", "BỚT LƯỚT MẠNG"]
COST = [3.0, 1.5, 2.5, 2.0, 2.0, 1.0, 2.0, 1.0, 1.5, 3.0]
DROP = {int(g): d for g, d in RUN["drop_day"].items()}   # chỉ số ngày (0 = 1/1)
YOU, KHOA, MAI = 7, 12, 5
C_DONE = (0.40, 0.82, 0.50); C_MISS = (0.95, 0.45, 0.40); C_OFF = (0.28, 0.32, 0.40); C_TXT = (0.80, 0.85, 0.92)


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
    tg = [T(a, 640, 340 if b else 360, 54, col)]
    if b:
        tg.append(T(b, 640, 450, 40, WHITE, angle=3))
    return S(plain(DARK), tg, w=w)


def lab(c, text, x, y, col, size=24, center=False, right=False):
    c.select_font_face("Montserrat", 0, 1); c.set_font_size(size)
    ext = c.text_extents(text)
    if center: x -= ext[4] / 2
    if right: x -= ext[4]
    c.set_source_rgb(*col); c.move_to(x, y); c.show_text(text)


def hdr(text, col, sub):
    tg = [T(text, 560, 105, 46, col)]
    if sub: tg.append(T(sub, 560, 180, 34, WHITE, angle=3))
    return tg


# ---------- phong cảnh ----------
def town(fn=None):
    def f(c):
        sky(c, (0.98, 0.80, 0.60), (1.0, 0.92, 0.78))
        sun(c, 1120, 110, 50); cloud(c, 170, 110, 30)
        hill(c, 980, 470, 900, 220, (0.55, 0.76, 0.50))
        rr(c, -20, 480, 1320, 260, 0); fill_stroke(c, (0.82, 0.80, 0.76), 0.01)
        for x, s in ((110, 0.8), (1190, 0.9)): hut(c, x, 500, s)
        if fn: fn(c)
    return f


def one(c, seed, x=640, y=690, s=140, mood="smile", kind="VP"):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def you(c, x=640, y=690, s=140, mood="smile"): one(c, YOU, x, y, s, mood, "VP")
def khoa(c, x=640, y=690, s=140, mood="smile"): one(c, KHOA, x, y, s, mood, "HG")
def mai(c, x=640, y=690, s=140, mood="smile"): one(c, MAI, x, y, s, mood, "TK")


def dumbbell(c, x, y, s=1.0, cross=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -70, -8, 140, 16, 6); fill_stroke(c, (0.55, 0.55, 0.60), 4)
    for dx in (-80, 60):
        rr(c, dx, -40, 20, 80, 6); fill_stroke(c, (0.25, 0.25, 0.30), 4)
    c.restore()
    if cross:
        c.set_source_rgb(0.90, 0.25, 0.25); c.set_line_width(14 * s)
        c.move_to(x - 100 * s, y - 70 * s); c.line_to(x + 100 * s, y + 70 * s); c.stroke()


def teacup(c, x, y, s=1.0, cross=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-45, -70); c.line_to(45, -70); c.line_to(35, 60); c.line_to(-35, 60); c.close_path(); fill_stroke(c, (0.95, 0.85, 0.70), 4)
    rr(c, -50, -85, 100, 18, 6); fill_stroke(c, (0.90, 0.55, 0.60), 4)
    for k in range(6):
        c.arc(-20 + (k % 3) * 20, 40 - (k // 3) * 18, 7, 0, 6.2832); c.set_source_rgb(0.25, 0.18, 0.15); c.fill()
    c.restore()
    if cross:
        c.set_source_rgb(0.90, 0.25, 0.25); c.set_line_width(12 * s)
        c.move_to(x - 70 * s, y - 100 * s); c.line_to(x + 70 * s, y + 90 * s); c.stroke()


def notepad(c, d, x=640, y=230, s=1.0, header="MỤC TIÊU NĂM MỚI", items=None):
    """sổ 10 mục tiêu ở ngày d (chỉ số); d=None: mới viết, chưa đánh dấu."""
    items = items if items is not None else list(range(10))
    c.save(); c.translate(x, y); c.scale(s, s)
    h = 70 + 38 * len(items)
    rr(c, -220, 0, 440, h, 16); fill_stroke(c, (1.0, 0.98, 0.90), 5)
    rr(c, -220, 0, 440, 50, 16); fill_stroke(c, (0.95, 0.45, 0.40), 5)
    lab(c, header, 0, 34, (1, 1, 1), 24, True)
    for k, g in enumerate(items):
        yy = 90 + 38 * k
        rr(c, -195, yy - 22, 26, 26, 5); fill_stroke(c, (1, 1, 1), 3)
        dead = d is not None and g in DROP and DROP[g] <= d
        st_ = DAYS[d]['row'].get(str(g)) if d is not None else None
        col = (0.60, 0.55, 0.55) if dead else (0.20, 0.16, 0.16)
        lab(c, NAMES[g], -155, yy, col, 24)
        if dead:
            c.set_source_rgb(0.90, 0.25, 0.25); c.set_line_width(5); c.move_to(-160, yy - 9); c.line_to(185, yy - 9); c.stroke()
        elif st_ == 1:
            c.set_source_rgb(0.20, 0.65, 0.30); c.set_line_width(6); c.move_to(-192, yy - 10); c.line_to(-183, yy); c.line_to(-165, yy - 26); c.stroke()
    c.restore()


# ---------- bảng 10 mục tiêu × ngày ----------
GX0, GX1, GY0 = 250, 1040, 255
RH = 36


def grid10(d1, d0=0, mark=None):
    """các ngày d0..d1-1 (chỉ số). mark: chỉ số mục tiêu tô viền."""
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        span = d1 - d0; cw = (GX1 - GX0) / span; gap = 2 if cw > 8 else (0.5 if cw > 3 else 0)
        for g in range(10):
            y = GY0 + g * RH
            dead = g in DROP and DROP[g] < d1
            lab(c, NAMES[g], GX0 - 14, y + 25, (0.55, 0.58, 0.65) if dead else C_TXT, 18, right=True)
            for d in range(d0, d1):
                v = DAYS[d]['row'].get(str(g))
                col = C_OFF if v is None else (C_DONE if v == 1 else C_MISS)
                c.rectangle(GX0 + (d - d0) * cw + gap / 2, y + 4, max(cw - gap, 0.6), RH - 8); c.set_source_rgb(*col); c.fill()
            if mark is not None and g == mark:
                c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.rectangle(GX0 - 4, y + 1, GX1 - GX0 + 8, RH - 2); c.stroke()
        yb = GY0 + 10 * RH + 22
        if span <= 31:
            for d in range(d0, d1):
                if span <= 16 or (d - d0) % 5 == 0:
                    lab(c, str(d + 1), GX0 + (d - d0 + 0.5) * cw, yb, (0.6, 0.65, 0.72), 16, True)
        else:
            for m, nm in ((0, "T1"), (31, "T2"), (59, "T3"), (90, "T4"), (120, "T5"), (151, "T6"), (181, "T7"), (212, "T8"), (243, "T9"), (273, "T10"), (304, "T11"), (334, "T12")):
                if d0 <= m < d1: lab(c, nm, GX0 + (m - d0) * cw, yb, (0.6, 0.65, 0.72), 16)
        # chú giải
        for k, (t, col) in enumerate((("LÀM", C_DONE), ("BỎ 1 NGÀY", C_MISS), ("ĐÃ BỎ HẲN", C_OFF))):
            xx = 1065; yy = 330 + k * 40
            c.rectangle(xx, yy - 16, 20, 20); c.set_source_rgb(*col); c.fill(); lab(c, t, xx + 28, yy, C_TXT, 16)
        n = DAYS[d1 - 1]['active']
        lab(c, f"CÒN {n}/10", 1065, 520, (1.0, 0.85, 0.40), 30)
    return f


def SG(d1, text, d0=0, col=GOLD, sub=None, mark=None, cal=True):
    return S(grid10(d1, d0, mark), hdr(text, col, sub), cal=d1 if cal else None)


# ---------- động lực theo ngày ----------
def mcurve(d1, d0=0):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        X0, X1, Y0, Y1 = 150, 1040, 260, 600
        lo, hi = 0.8, 1.65
        span = max(d1 - d0, 2)
        sx = lambda d: X0 + (X1 - X0) * (d - d0) / (span - 1)
        sy = lambda v: Y1 - (Y1 - Y0) * (v - lo) / (hi - lo)
        c.set_source_rgb(0.35, 0.40, 0.50); c.set_line_width(3); c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        c.set_source_rgb(0.7, 0.75, 0.82); c.set_line_width(2); c.set_dash([10, 8]); c.move_to(X0, sy(1.0)); c.line_to(X1, sy(1.0)); c.stroke(); c.set_dash([])
        lab(c, "BÌNH THƯỜNG", X0 + 10, sy(1.0) - 10, (0.7, 0.75, 0.82), 17)
        lab(c, "ĐỘNG LỰC", X0 - 120, Y0 + 10, (0.7, 0.75, 0.82), 18)
        c.set_source_rgb(1.0, 0.75, 0.30); c.set_line_width(6)
        for d in range(d0, d1):
            (c.move_to if d == d0 else c.line_to)(sx(d), sy(DAYS[d]['M']))
        c.stroke()
        for d in range(d0, d1):
            if str(d) and any(DROP[g] == d for g in DROP):
                c.arc(sx(d), sy(DAYS[d]['M']), 8, 0, 6.2832); fill_stroke(c, C_MISS, 3)
        lab(c, f"NGÀY {d0 + 1}", X0, Y1 + 30, (0.6, 0.65, 0.72), 16)
        lab(c, f"NGÀY {d1}", X1 - 80, Y1 + 30, (0.6, 0.65, 0.72), 16)
        lab(c, "CHẤM ĐỎ = BỎ HẲN 1 MỤC TIÊU", X1 - 300, Y0 - 5, C_MISS, 17)
    return f


# ---------- thanh ngang chung ----------
def hbars(items, vmax, fmt, top=255, rh=36, hl=None, x0=330, wmax=600, title=None):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        if title: lab(c, title, x0, top - 12, (0.6, 0.65, 0.72), 18)
        for k, (name, v) in enumerate(items):
            y = top + k * rh
            on = hl is None or k in hl
            col = (1.0, 0.80, 0.30) if on else (0.40, 0.46, 0.56)
            lab(c, name, x0 - 14, y + rh * 0.68, C_TXT if on else (0.55, 0.58, 0.65), 18 if rh < 50 else 24, right=True)
            w = wmax * v / vmax
            rr(c, x0, y + 5, max(w, 6), rh - 10, 6); c.set_source_rgb(*col); c.fill()
            lab(c, fmt(v), x0 + max(w, 6) + 12, y + rh * 0.68, col, 18 if rh < 50 else 24)
    return f


def costs():
    it = sorted([(NAMES[g], COST[g]) for g in range(10)], key=lambda x: x[1])
    return hbars(it, 3.0, lambda v: f"{v:g}".replace(".", ","), title="SỨC TỰ GIÁC TỐN MỖI NGÀY")


def donebars():
    dn = ST['run']['done']
    it = sorted([(n, dn[n]) for n in NAMES], key=lambda x: -x[1])
    hl = {k for k, (n, v) in enumerate(it) if v < 5}
    return hbars(it, 365, lambda v: str(v), hl=hl, title="SỐ LẦN LÀM TRONG NĂM")


def pergoal(hl=None):
    pg = ST['per_goal_main']
    it = sorted([(n, pg[n]) for n in NAMES], key=lambda x: -x[1])
    if hl == 'zero': hlk = {k for k, (n, v) in enumerate(it) if v == 0}
    elif hl == 'top': hlk = {0, 1, 2}
    else: hlk = None
    return hbars(it, 60, lambda v: f"{v}/60", hl=hlk, title="GIỮ ĐƯỢC ĐẾN CUỐI NĂM (60 LẦN, 10 MỤC TIÊU)")


def kbars(metric, upto=10):
    TW = ST['town']
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        X0, Y0, Y1 = 150, 260, 590
        bw = 85
        vmax = 100 if metric == 'all' else 4
        for K in range(1, 11):
            v = TW[str(K)]['all_kept'] * 100 if metric == 'all' else TW[str(K)]['mean']
            x = X0 + (K - 1) * bw
            on = K <= upto
            h = (Y1 - Y0) * v / vmax
            rr(c, x + 8, Y1 - max(h, 3), bw - 16, max(h, 3), 6); c.set_source_rgb(*((0.45, 0.85, 0.60) if on else (0.30, 0.34, 0.44))); c.fill()
            lab(c, str(K), x + bw / 2, Y1 + 30, C_TXT, 22, True)
            if on:
                t = (f"{v:.0f}%" if v >= 1 or v == 0 else f"{v:.1f}%".replace(".", ",")) if metric == 'all' else f"{v:.1f}".replace(".", ",")
                lab(c, t, x + bw / 2, Y1 - max(h, 3) - 12, (1, 1, 1), 22, True)
        lab(c, "% GIỮ ĐỦ HẾT • THEO SỐ MỤC TIÊU ĐẶT RA (1–10)" if metric == 'all' else "SỐ MỤC TIÊU GIỮ ĐƯỢC (TB) • THEO SỐ MỤC TIÊU ĐẶT RA", X0, Y0 - 20, (0.6, 0.65, 0.72), 18)
    return f


def exbars(upto):
    it = [("CHỈ 1 MỤC TIÊU", 49), ("+ HỌC TIẾNG ANH", 16), ("+ DẬY 6 GIỜ", 5), ("CẢ 10 CÙNG LÚC", 0), ("THÊM DẦN MỖI THÁNG", 3)]
    return hbars(it, 60, lambda v: f"{v}/60", top=260, rh=62, hl=set(range(upto)), x0=420, title="TẬP THỂ DỤC GIỮ ĐƯỢC (60 LẦN)")


def SP(fn, text, cal=None, col=GOLD, sub=None, size=48):
    tg = [T(text, 590 if cal else 640, 100, size, col)]
    if sub: tg.append(T(sub, 640, 195, 38, RED, WHITE, 3))
    return S(town(fn), tg, cal=cal)


def trio(c):
    you(c, 330, 690, 125); khoa(c, 640, 690, 125); mai(c, 950, 690, 125)
    for x, n in ((330, "BẠN: 10"), (640, "ANH KHOA: 1"), (950, "CHỊ MAI: 3")):
        lab(c, n, x, 330, (0.2, 0.15, 0.15), 28, True)


def crowd_t(c, n=12, x0=200, x1=1100):
    crowd(c, x0, x1, 600, 700, n, 95, random.Random(9), "GZ", "smile", 0.0)


SHOTS = [
    # 0
    [SP(lambda c: (notepad(c, None, 420, 185, 0.9), you(c, 940, 690, 150)), "10 MỤC TIÊU NĂM MỚI"), D("ĐƯA VÀO MÁY TÍNH", "SỐNG TRỌN 1 NĂM")],
    # 1
    [SG(10, "NGÀY 10: CÒN 5/10", col=RED), SP(lambda c: (dumbbell(c, 420, 520, 1.6, True), you(c, 900, 690, 150, "sad")), "TẬP THỂ DỤC: 0 BUỔI", col=RED)],
    # 2
    [SP(lambda c: (khoa(c, 820, 690, 150), dumbbell(c, 400, 540, 1.6)), "1 MỤC TIÊU → 364 BUỔI", col=GREEN)],
    # 3
    [D("THÍ NGHIỆM HOANG ĐẢO", "SẼ RA SAO NẾU…"), SP(lambda c: crowd_t(c), "THỊ TRẤN 1.000 NGƯỜI", size=46)],
    # 4
    [B("1 → 10", "MỤC TIÊU • MỖI MỨC 100 NGƯỜI"), SP(lambda c: (notepad(c, None, 420, 185, 0.9), you(c, 940, 690, 150)), "BẠN: ĐẶT CẢ 10")],
    # 5
    [S(costs(), hdr("LUẬT 1: SỨC TỰ GIÁC", BLUE, "VIỆC KHÓ TỐN GẤP 3"))],
    # 6
    [S(mcurve(31), hdr("LUẬT 2: HĂNG HÁI GIẢM DẦN", BLUE, None)), D("NGÀY TỆ: ỐM • BẬN • MỆT", "SỨC CHỈ CÒN CHÚT ÍT", RED)],
    # 7
    [D("LUẬT 3: LẶP LẠI → THÓI QUEN", "CÀNG QUEN CÀNG ÍT TỐN SỨC", GREEN)],
    # 8
    [D("LUẬT 4: VIỆC DỄ LÀM TRƯỚC", "LÀM TỚI KHI HẾT SỨC", BLUE), B("6% → 18%", "BỎ 1 NGÀY → BỎ 3 NGÀY LIỀN")],
    # 9
    [D("BỎ HẲN 1 MỤC TIÊU", "NẢN LÂY SANG VIỆC KHÁC", RED)],
    # 10
    [SP(lambda c: (notepad(c, 0, 420, 185, 0.9), you(c, 940, 690, 150)), "NGÀY 1: LÀM 7/10", 1)],
    # 11
    [SG(1, "3 VIỆC ĐỂ MAI LÀM", sub="NGÀY HĂNG HÁI NHẤT NĂM"), SP(lambda c: (dumbbell(c, 300, 540, 1.1), phone(c, 640, 520, 0.9, False), you(c, 980, 690, 140)), "KHÔNG ĐỦ SỨC CHO CẢ 10", 1, RED, size=42)],
    # 12
    [SP(lambda c: (teacup(c, 420, 520, 1.3), you(c, 880, 690, 140)), "NGÀY 2: BỎ TRÀ SỮA → GẠCH", 2, size=42), SG(3, "NGÀY 3: GẠCH TẬP THỂ DỤC", col=RED, mark=0)],
    # 13
    [S(mcurve(5), hdr("MỖI LẦN GẠCH: NẢN THÊM", RED, None), cal=5), SG(5, "NGÀY 5: BỎ THÊM 2", col=RED)],
    # 14
    [SG(10, "NGÀY 10: DẬY 6 GIỜ ĐI THEO", col=RED, mark=2), SG(10, "MỚI 10 NGÀY: CÒN 5/10", col=RED)],
    # 15
    [SP(lambda c: (notepad(c, 9, 420, 185, 0.9), you(c, 940, 690, 150, "sad")), "VIỆC KHÓ NHẤT RA ĐI TRƯỚC", 10, RED, size=40)],
    # 16
    [S(mcurve(31), hdr("CUỐI THÁNG 1", RED, "DƯỚI MỨC BÌNH THƯỜNG"), cal=31)],
    # 17
    [S(mcurve(33), hdr("1/2: BẮT ĐẦU LẠI", BLUE, "CHỈ MỘT CHÚT"), cal=32)],
    # 18
    [SG(40, "9/2: 2 THÓI QUEN ĐẦU TIÊN", col=GREEN, sub="TIẾT KIỆM • UỐNG NƯỚC")],
    # 19
    [SG(57, "19/2 ĐỌC SÁCH • 26/2 NHẬT KÝ", col=GREEN), SG(71, "12/3: TIẾNG ANH", col=GREEN, mark=3, sub="NGÀY 71: THÀNH THÓI QUEN")],
    # 20
    [SG(269, "GẦN 200 NGÀY: GIỮ ĐỀU 5", col=GREEN), SP(lambda c: (book(c, 380, 460, 1.0), you(c, 900, 690, 150)), "MỌI CHUYỆN CÓ VẺ ỔN…", 269)],
    # 21
    [SP(trio, "HAI NGƯỜI HÀNG XÓM", size=44)],
    # 22
    [SP(lambda c: (khoa(c, 820, 690, 150), dumbbell(c, 400, 540, 1.5)), "ANH KHOA: CHỈ 1 VIỆC", size=44), SP(lambda c: (khoa(c, 820, 690, 150), dumbbell(c, 400, 540, 1.5)), "12/2: THÀNH THÓI QUEN", 43, GREEN, size=44)],
    # 23
    [SP(lambda c: (mai(c, 860, 690, 150), dumbbell(c, 300, 560, 1.0), book(c, 520, 440, 0.8)), "CHỊ MAI: 3 VIỆC", size=44), SP(lambda c: (mai(c, 860, 690, 150), dumbbell(c, 400, 540, 1.5)), "17/2: TẬP THÀNH THÓI QUEN", 48, GREEN, size=42)],
    # 24
    [SG(271, "27–28/9: 2 NGÀY TỆ", d0=255, col=RED, mark=8)],
    # 25
    [B("256 LẦN", "VIẾT NHẬT KÝ → BỊ GẠCH", cal=271)],
    # 26
    [SG(292, "19/10: LẠI 1 NGÀY TỆ", d0=278, col=RED, mark=3), D("CHỈ 1 BUỔI", "VÀ BỎ LUÔN", RED)],
    # 27
    [B("258 BUỔI", "HỌC TIẾNG ANH • KẾT THÚC VÌ 1 NGÀY TỆ", cal=292), D("QUEN TAY VẪN CÓ THỂ MẤT", "CHỈ LÀ KHÓ MẤT HƠN")],
    # 28
    [SG(365, "31/12: CÒN 3/10", col=GOLD), SP(lambda c: (notepad(c, 364, 420, 185, 0.9), you(c, 940, 690, 150)), "TOÀN VIỆC DỄ NHẤT", 365, size=44)],
    # 29
    [S(donebars(), hdr("CẢ NĂM", RED, None))],
    # 30
    [SP(lambda c: (khoa(c, 820, 690, 150), dumbbell(c, 400, 540, 1.5)), "ANH KHOA: 364/365 BUỔI", 365, GREEN, size=42), SP(lambda c: (mai(c, 820, 690, 150), dumbbell(c, 400, 540, 1.5)), "CHỊ MAI: GIỮ 3/3 • 344 BUỔI", 365, GREEN, size=40)],
    # 31
    [B("1.607 LƯỢT", "BẠN LÀM NHIỀU VIỆC HƠN HỌ"), D("THỨ MUỐN ĐỔI NHẤT", "KHÔNG ĐỔI CHÚT NÀO", RED)],
    # 32
    [D("CHẠY LẠI 60 LẦN", "CÙNG 10 MỤC TIÊU • CÙNG 4 LUẬT")],
    # 33
    [B("TỐI ĐA 4", "TRUNG VỊ GIỮ ĐƯỢC 3"), B("NGÀY 10", "TRUNG VỊ: BỎ MỘT NỬA DANH SÁCH")],
    # 34
    [S(pergoal('zero'), hdr("0/60 LẦN", RED, None)), B("54/60", "LẦN CẢ NĂM KHÔNG TẬP BUỔI NÀO")],
    # 35
    [S(pergoal('top'), hdr("CHỈ CÒN VIỆC DỄ", GREEN, None))],
    # 36
    [SP(lambda c: crowd_t(c, 14), "60 THỊ TRẤN", sub="6.000 NGƯỜI MỖI MỨC", size=48)],
    # 37
    [S(kbars('all', 1), hdr("1 MỤC TIÊU: 96%", GREEN, None)), S(kbars('all', 3), hdr("3 MỤC TIÊU: ~1/5", GOLD, None))],
    # 38
    [S(kbars('all', 5), hdr("5 MỤC TIÊU: ~2/1.000", RED, None)), S(kbars('all', 10), hdr("TỪ 6 TRỞ LÊN: 0", RED, None))],
    # 39
    [S(kbars('mean', 10), hdr("CÚ LẬT", RED, "10 → 3,2 • 3 → 2")), B("+7 MỤC TIÊU", "CHỈ GIỮ THÊM KHOẢNG 1")],
    # 40
    [S(exbars(1), hdr("MUỐN TẬP THỂ DỤC?", BLUE, None)), S(exbars(2), hdr("MUỐN TẬP THỂ DỤC?", BLUE, None)), S(exbars(3), hdr("MUỐN TẬP THỂ DỤC?", BLUE, None))],
    # 41
    [D("MỖI THÁNG THÊM 1", "TẬP T1 • ĐỌC SÁCH T2 • …", BLUE), B("4–5 THAY VÌ 3", "MỤC TIÊU GIỮ ĐƯỢC (TRUNG VỊ)"), B("26/60", "TIẾNG ANH SỐNG SÓT (THAY VÌ 4)")],
    # 42
    [S(exbars(5), hdr("TẬP THỂ DỤC: 3/60", RED, "VẪN LUÔN BỊ ĐỂ SAU CÙNG"))],
    # 43
    [B("1. NHIỀU MỤC TIÊU", "KHÔNG CÓ NGHĨA LÀ THAY ĐỔI NHIỀU"), B("2. SỨC CÓ HẠN", "VIỆC KHÓ NHẤT BỊ BỎ TRƯỚC"), B("3. ĐỨNG MỘT MÌNH", "VIỆC QUAN TRỌNG NHẤT • ĐẾN KHI THÀNH THÓI QUEN")],
    # 44
    [D("MÔ PHỎNG GIẢ ĐỊNH", "KHÔNG PHẢI SỐ LIỆU KHẢO SÁT"), D("GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI", w=0.8)],
    # 45
    [SP(lambda c: (notepad(c, 364, 420, 185, 0.9), you(c, 940, 690, 150)), "VẤN ĐỀ Ở ĐỘ DÀI DANH SÁCH", size=40)],
    # 46
    [SP(lambda c: (notepad(c, None, 420, 260, 1.0, "NĂM NAY?", [0]), you(c, 900, 690, 150)), "BẠN ĐẶT MẤY MỤC TIÊU?", sub="BÌNH LUẬN NGAY")],
]
assert len(SHOTS) == 47, len(SHOTS)
ANCH = {}
