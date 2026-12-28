"""Danh sách cảnh cho thí nghiệm 10 "May mắn hơn mọi người 1%", khớp 50 câu lời đọc (seed 41, run.json)."""
import random, json, math
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "render"))
from art import *
from props import *

BLUE = (80, 200, 240); YELLOW = (255, 205, 60); RED = (235, 80, 80); GREEN = (110, 210, 110)
WHITE = (255, 255, 255); GOLD = (255, 200, 40); PURPLE = (200, 150, 240)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85); NIGHT = (0.10, 0.16, 0.20)
RUN = json.load(open(os.path.join(HERE, "run.json")))
HIST, SNAPS = RUN["hist"], RUN["snaps"]
YOU_I, MINH_I, TUNG_I, LAN_I, HAI_I = 0, 3, 59, 55, 58
NAMES = {YOU_I: "BẠN", MINH_I: "MINH", TUNG_I: "TÙNG", LAN_I: "LAN", HAI_I: "HẢI"}
YC = (1.0, 0.80, 0.15)
LINE = {YOU_I: (YC, 8), MINH_I: ((0.92, 0.40, 0.40), 5), TUNG_I: ((0.40, 0.70, 1.0), 5), LAN_I: ((0.45, 0.85, 0.50), 5), HAI_I: ((0.80, 0.60, 0.95), 5)}
YOU, MINH, TUNG, LAN, HAI = 7, 22, 33, 8, 12   # seed hình nhân vật
CAL_LABEL = "NGÀY"


def T(text, x, y, size=46, bg=YELLOW, fg=(40, 30, 30), angle=-3):
    return dict(text=text, x=x, y=y, size=size, bg=bg, fg=fg, angle=angle)


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)


def plain(rgb):
    def f(c):
        c.set_source_rgb(*rgb); c.paint()
    return f


def B(a, b, w=1.0):
    return S(plain(CREAM), [], big=(a, b), w=w)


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


def rank(day, i):
    cs = SNAPS[day - 1]; return 1 + sum(1 for x in cs if x > cs[i])


def fmt(v):
    return str(int(round(v - 1e-6))) if v >= 1 else "<1"


def prop(fn):
    def f(c):
        sky(c); sun(c, 1120, 110, 50); cloud(c, 160, 110, 30)
        hill(c, 1000, 520, 800, 200); beach(c, 520)
        fn(c)
    return f


def one(c, seed, x=640, y=680, s=140, mood="smile"):
    person(c, x, y, s, random.Random(seed), "GZ", mood, None)


def coin(c, x, y, r=26, text="", col=(1.0, 0.80, 0.15)):
    c.arc(x, y, r, 0, 6.2832); fill_stroke(c, col, 4)
    c.arc(x, y, r * 0.72, 0, 6.2832); c.set_source_rgba(0.55, 0.35, 0.05, 0.5); c.set_line_width(3); c.stroke()
    if text:
        lab(c, text, x, y + r * 0.32, (0.35, 0.22, 0.05), int(r * 0.8), True)


def pile(c, x, y, n, r=18):
    """chồng xu: n đồng xếp tháp"""
    k = 0
    for row in range(10):
        for j in range(row + 1):
            if k >= n: return
            coin(c, x + (j - row / 2) * r * 2.1, y - (9 - row) * r * 0.9, r)
            k += 1


def crown(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, 20); c.line_to(-46, -24); c.line_to(-20, 0); c.line_to(0, -34); c.line_to(20, 0); c.line_to(46, -24); c.line_to(40, 20); c.close_path()
    fill_stroke(c, (1.0, 0.80, 0.15), 5); c.restore()


def flip(ls=YOU, rs=TUNG, win="left", amt="10", lmood=None, rmood=None):
    """Hai người tung đồng xu: đồng xu giữa, mũi tên tiền cược bay về người thắng."""
    def fn(c):
        lm = lmood or ("smile" if win != "right" else "sad")
        rm = rmood or ("smile" if win != "left" else "sad")
        one(c, ls, 380, 690, 140, lm); one(c, rs, 900, 690, 140, rm)
        coin(c, 640, 300, 56, "?")
        if win:
            c.set_source_rgb(0.25, 0.6, 0.3); c.set_line_width(9)
            if win == "left":
                c.move_to(780, 440); c.curve_to(720, 500, 560, 500, 500, 440)
            else:
                c.move_to(500, 440); c.curve_to(560, 500, 720, 500, 780, 440)
            c.stroke()
            coin(c, 640, 485, 30, amt)
    return prop(fn)


# ---------- lưới 101 người: kích thước/màu theo số xu ----------
def wcol(v):
    if v < 10: return (0.90, 0.30, 0.30)
    if v < 100: return (0.95, 0.60, 0.25)
    if v < 200: return (0.45, 0.82, 0.45)
    return (0.30, 0.70, 1.0)


def grid(day, hl=(YOU_I,), legend=True):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        cs = SNAPS[day - 1]
        cols = 13; gx0, gy0, dx, dy = 150, 280, 64, 46
        slots = [YOU_I] + [i for i in range(1, 101)]
        for k, i in enumerate(slots):
            r_, q = divmod(k, cols)
            x, y = gx0 + q * dx, gy0 + r_ * dy
            v = cs[i]
            rad = 5 + 15 * min(1.0, math.sqrt(v / 400))
            col = YC if i == YOU_I else wcol(v)
            if i in hl:
                for rr_, a in ((30, 0.18), (22, 0.35)):
                    c.set_source_rgba(1, 1, 1, a); c.arc(x, y, rr_, 0, 6.2832); c.fill()
            c.arc(x, y, rad, 0, 6.2832); fill_stroke(c, col, 3)
            if i in hl:
                lab(c, NAMES.get(i, ""), x, y - 24, (1, 1, 1), 18, True)
        if legend:
            cnt = [sum(1 for v in cs if lo <= v < hi) for lo, hi in ((200, 1e9), (100, 200), (10, 100), (0, 10))]
            for j, (name, colr) in enumerate((("≥ 200 XU", (0.30, 0.70, 1.0)), ("100–199", (0.45, 0.82, 0.45)), ("10–99", (0.95, 0.60, 0.25)), ("< 10 XU", (0.90, 0.30, 0.30)))):
                y = 330 + j * 62
                c.arc(1010, y, 15, 0, 6.2832); fill_stroke(c, colr, 3)
                lab(c, name, 1036, y - 2, (1, 1, 1), 19)
                lab(c, f"{cnt[j]} NGƯỜI", 1036, y + 22, colr, 20)
            c.arc(1010, 585, 17, 0, 6.2832); fill_stroke(c, YC, 3); lab(c, "BẠN " + fmt(cs[0]), 1036, 593, YC, 22)
    return f


X0, X1, Y0, Y1 = 130, 1040, 240, 600


# ---------- biểu đồ số xu theo ngày ----------
def coins(day, who=(YOU_I,), start=True, span_days=None):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        top = max(max(SNAPS[d][i] for d in range(day) for i in who), 120) * 1.12
        span = span_days or min(365, max(40, int(day * 1.12)))
        sx = lambda d: X0 + (X1 - X0) * d / span
        sy = lambda v: Y1 - (Y1 - Y0) * v / top
        c.set_source_rgb(0.30, 0.38, 0.44); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        lab(c, "0", X0 - 30, Y1 + 8, (0.7, 0.75, 0.8))
        if start:
            c.set_source_rgb(0.6, 0.66, 0.7); c.set_line_width(3); c.set_dash([12, 9]); c.move_to(X0, sy(100)); c.line_to(X1, sy(100)); c.stroke(); c.set_dash([])
            lab(c, "100 = LÚC ĐẦU", X0 + 10, sy(100) - 10, (0.7, 0.75, 0.8), 17)
        labs = []
        for i in sorted(who, key=lambda i: i == YOU_I):
            col, lw = LINE[i]
            c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(sx(0), sy(100))
            for d in range(day): c.line_to(sx(d + 1), sy(SNAPS[d][i]))
            c.stroke()
            x, y = sx(day), sy(SNAPS[day - 1][i])
            c.arc(x, y, 10, 0, 6.2832); fill_stroke(c, col, 4)
            labs.append([y, i, x, col])
        labs.sort()
        for k in range(1, len(labs)):
            if labs[k][0] - labs[k - 1][0] < 28: labs[k][0] = labs[k - 1][0] + 28
        for y, i, x, col in labs:
            lab(c, f"{NAMES[i]} {fmt(SNAPS[day - 1][i])}", min(x + 18, X1 - 40), min(y + 8, Y1 + 30), col, 24)
    return f


# ---------- bậc xếp hạng: 101 cột ----------
def ladder(day, who=(YOU_I,)):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        cs = SNAPS[day - 1]
        order = sorted(range(101), key=lambda i: (-cs[i], i))
        mx = max(cs[order[0]], 150) * 1.05
        bw = (X1 - X0) / 101
        hk = sorted(order.index(i) for i in who)
        off = {}
        for n, k in enumerate(hk):
            off[k] = 30 if n and (k - hk[n - 1]) * bw < 90 and not off.get(hk[n - 1]) else 0
        c.set_source_rgb(0.6, 0.66, 0.7); c.set_line_width(2); c.set_dash([10, 8])
        y100 = Y1 - (Y1 - Y0 - 40) * 100 / mx; c.move_to(X0, y100); c.line_to(X1, y100); c.stroke(); c.set_dash([])
        lab(c, "100", X1 + 8, y100 + 6, (0.7, 0.75, 0.8), 18)
        for k, i in enumerate(order):
            h = max(1.5, (Y1 - Y0 - 40) * cs[i] / mx)
            x = X0 + k * bw
            col = YC if i == YOU_I else wcol(cs[i])
            c.rectangle(x + 1, Y1 - h, bw - 2, h); c.set_source_rgb(*col); c.fill()
            if i in who:
                c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.rectangle(x - 1, Y1 - h - 2, bw + 2, h + 2); c.stroke()
                ty = Y1 - h - 18 - off.get(k, 0)
                c.move_to(x + bw / 2, ty + 8); c.line_to(x + bw / 2, Y1 - h - 4); c.stroke()
                lab(c, f"{NAMES[i]} #{rank(day, i)}", min(max(x + bw / 2, X0 + 60), X1 - 60), ty, (1, 1, 1), 20, True)
        lab(c, "HẠNG 1", X0, Y1 + 30, (0.7, 0.75, 0.8), 20)
        lab(c, "HẠNG 101", X1 - 100, Y1 + 30, (0.7, 0.75, 0.8), 20)
    return f


# ---------- phần xu của 10 người giàu nhất theo ngày ----------
def share(day):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        sx = lambda d: X0 + (X1 - X0) * d / 365
        sy = lambda v: Y1 - (Y1 - Y0) * v / 100
        c.move_to(sx(0), sy(0)); c.line_to(sx(0), sy(10))
        for h in HIST[:day]: c.line_to(sx(h['day']), sy(h['top10']))
        c.line_to(sx(day), sy(0)); c.close_path(); c.set_source_rgb(0.30, 0.70, 1.0); c.fill()
        c.set_source_rgb(0.30, 0.38, 0.44); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.move_to(sx(day), Y0 - 10); c.line_to(sx(day), Y1); c.stroke()
        v = HIST[day - 1]['top10']
        lab(c, f"10 NGƯỜI GIÀU NHẤT: {int(round(v))}%", min(sx(day) + 12, X1 - 330), sy(v) - 14, (0.75, 0.88, 1), 24)
        lab(c, "0%", X0 - 44, Y1 + 8, (0.7, 0.75, 0.8)); lab(c, "100%", X0 - 70, Y0 + 8, (0.7, 0.75, 0.8))
    return f


def hdr(text, col, sub):
    tg = [T(text, 590, 110, 50, col)]
    if sub: tg.append(T(sub, 590, 185, 36, WHITE, angle=3))
    return tg


def SG(day, text, who=(YOU_I,), col=GOLD, sub=None):
    return S(coins(day, who), hdr(text, col, sub), cal=day)


def SL(day, text, who=(YOU_I,), col=GOLD, sub=None):
    return S(ladder(day, who), hdr(text, col, sub), cal=day)


def SN(day, text, hl=(YOU_I,), col=GOLD, sub=None):
    return S(grid(day, hl), hdr(text, col, sub), cal=day)


def SA(day, text, col=GOLD, sub=None):
    return S(share(day), hdr(text, col, sub), cal=day)


def SP(fn, text, day=None, col=GOLD, sub=None, size=52):
    tg = [T(text, 590 if day else 640, 100, size, col)]
    if sub: tg.append(T(sub, 640, 200, 40, RED, WHITE, 3))
    return S(prop(fn), tg, cal=day)


def SF(text, win="left", rs=TUNG, amt="10", day=None, col=GOLD, sub=None, ls=YOU, lmood=None, rmood=None):
    tg = [T(text, 590 if day else 640, 100, 50, col)]
    if sub: tg.append(T(sub, 640, 190, 38, WHITE, angle=3))
    return S(flip(ls, rs, win, amt, lmood, rmood), tg, cal=day)


def town4(c):
    one(c, YOU, 250, 690, 115); one(c, MINH, 510, 690, 115); one(c, TUNG, 770, 690, 115); one(c, LAN, 1030, 690, 115)
    for x, n in ((250, "BẠN 51%"), (510, "MINH 50%"), (770, "TÙNG 50%"), (1030, "LAN 50%")):
        lab(c, n, x, 300, (0.2, 0.15, 0.15), 26, True)


def you_pile(n, mood):
    return lambda c: (one(c, YOU, 430, 690, 140, mood), pile(c, 860, 640, n, 20))


SHOTS = [
    # 0
    [D("MAY MẮN HƠN MỌI NGƯỜI 1%?"), D("THỬ TRÊN MÁY TÍNH", "SẼ RA SAO NẾU…")],
    # 1
    [B("183 THẮNG • 180 THUA", "BẠN THẮNG NHIỀU HƠN THUA"), SG(365, "100 ĐỒNG → 26 ĐỒNG", col=RED)],
    # 2
    [SN(365, "73/101 NGƯỜI NGHÈO ĐI", (), RED), D("CHUYỆN GÌ ĐÃ XẢY RA?", w=0.8)],
    # 3
    [D("THÍ NGHIỆM HOANG ĐẢO", "SẼ RA SAO NẾU…"), S(grid(1, (YOU_I,), False), [T("100 NGƯỜI + BẠN", 590, 110, 50, GOLD)])],
    # 4
    [B("100", "ĐỒNG XU MỖI NGƯỜI LÚC ĐẦU")],
    # 5
    [SF("MỖI NGÀY: 1 VÁN TUNG XU", None), SF("THẮNG: LẤY TIỀN CƯỢC", "left")],
    # 6
    [B("10%", "SỐ XU CỦA NGƯỜI NGHÈO HƠN"), SF("100 vs 300 → CƯỢC 10", "right", amt="10")],
    # 7
    [B("50%", "CƠ HỘI THẮNG CỦA MỌI NGƯỜI"), B("51%", "CƠ HỘI THẮNG CỦA BẠN")],
    # 8
    [B("51 vs 50", "VÁN THẮNG TRÊN 100 VÁN"), D("CHỪNG ẤY CÓ ĐỦ?", "ĐỂ GIÀU NHẤT THỊ TRẤN")],
    # 9
    [B("363", "VÁN BẠN CHƠI CẢ NĂM"), SP(town4, "BẠN • MINH • TÙNG • LAN", size=44)],
    # 10
    [SF("THUA VÁN ĐẦU", "right", rs=MINH, amt="10", day=1), SL(2, "NGÀY 2: 81 ĐỒNG • HẠNG 79", col=RED)],
    # 11
    [SL(7, "MINH: 147 ĐỒNG • HẠNG 5", (MINH_I, YOU_I), (240, 130, 130))],
    # 12
    [SG(7, "2/7 VÁN THẮNG • 73 ĐỒNG", col=RED), D("1% ≠ THẮNG MỖI NGÀY", col=BLUE)],
    # 13
    [B("13 THẮNG • 17 THUA", "THÁNG ĐẦU TIÊN CỦA BẠN"), SL(30, "BẠN HẠNG 78 • TÙNG HẠNG 3", (YOU_I, TUNG_I))],
    # 14
    [SG(30, "MINH: 67 ĐỒNG • HẠNG 76", (MINH_I, YOU_I), (240, 130, 130))],
    # 15
    [SL(30, "HẢI: GIÀU NHẤT", (HAI_I,), PURPLE), SG(118, "HẢI: 409 ĐỒNG", (HAI_I, YOU_I), PURPLE)],
    # 16
    [B("16/30 • 19/30", "VÁN THẮNG THÁNG 4 • THÁNG 5")],
    # 17
    [SG(120, "114 ĐỒNG", ), SL(150, "146 ĐỒNG • HẠNG 26")],
    # 18
    [SG(163, "NGÀY 163: 203 ĐỒNG!"), SL(163, "HẠNG 16 • ĐỈNH CAO NHẤT")],
    # 19
    [SL(163, "TÙNG GIÀU NHẤT • GẦN 400", (TUNG_I, YOU_I), BLUE), SG(163, "MINH 6 • LAN HẠNG 29", (MINH_I, LAN_I, YOU_I))],
    # 20
    [B("5/17", "VÁN THẮNG TỪ NGÀY 163 ĐẾN 180"), SG(180, "203 → 103 ĐỒNG", col=RED)],
    # 21
    [B("VẪN 51%", "MỖI VÁN, NHƯ NGÀY ĐẦU"), D("CHỈ LÀ MỘT CHUỖI THUA", col=RED)],
    # 22
    [SG(240, "NGÀY 240: 104 ĐỒNG"), SG(270, "70 ĐỒNG", col=RED), SG(300, "35 ĐỒNG", col=RED)],
    # 23
    [SL(365, "26 ĐỒNG • HẠNG 62", col=RED), B("183 vs 180", "THẮNG NHIỀU HƠN THUA, VẪN MẤT 3/4")],
    # 24
    [D("THẮNG NHIỀU HƠN THUA…", "…MÀ VẪN NGHÈO ĐI?", RED)],
    # 25
    [SF("THẮNG: 100 → 110", "left", amt="+10"), SF("THUA: 110 → 99", "right", amt="−11")],
    # 26
    [B("−1", "THẮNG 1 VÁN, THUA 1 VÁN"), D("THUA MẤT NHIỀU HƠN THẮNG", col=RED)],
    # 27
    [B("100 → 161", "THẮNG 5 VÁN LIỀN"), B("161 → 95", "RỒI THUA 5 VÁN LIỀN")],
    # 28
    [D("CƯỢC THEO NGƯỜI NGHÈO HƠN", col=BLUE), SF("600 vs 2 → CƯỢC 2 HÀO", "right", rs=LAN, amt="0,2", lmood="flat", rmood="smile")],
    # 29
    [SP(lambda c: (one(c, MINH, 380, 690, 130, "sad"), pile(c, 380, 360, 3, 16), one(c, LAN, 900, 690, 130), pile(c, 900, 380, 21, 16)), "RỦI RO KHÔNG CHIA ĐỀU", size=48)],
    # 30
    [SL(365, "LAN: GIÀU NHẤT • 684", (LAN_I, YOU_I), (130, 220, 130)), SG(365, "LAN: 50% MAY MẮN", (LAN_I, YOU_I), (130, 220, 130))],
    # 31
    [SG(365, "HẢI: 274 • HẠNG 11", (HAI_I, YOU_I), PURPLE)],
    # 32
    [B("185 NGÀY", "TÙNG ĐỨNG ĐẦU THỊ TRẤN"), SG(344, "TÙNG: 655 ĐỒNG", (TUNG_I, LAN_I), BLUE), SL(365, "TÙNG: HẠNG 2 • 570", (TUNG_I, LAN_I), BLUE)],
    # 33
    [SL(365, "MINH: < 1 ĐỒNG • HẠNG 101", (MINH_I,), RED)],
    # 34
    [B("10.100", "TỔNG SỐ XU: KHÔNG BAO GIỜ ĐỔI"), D("KHÔNG AI LÀM RA THÊM", "TIỀN CHỈ CHUYỂN TAY")],
    # 35
    [SA(1, "NGÀY 1: ~11%"), SA(163, "NGÀY 163: 30%"), SA(365, "CUỐI NĂM: 45%", RED), SN(365, "28 NGƯỜI ≥ 100 • 5 NGƯỜI < 1", ())],
    # 36
    [D("CHẠY LẠI 60 LẦN", "MỖI LẦN MỘT THỊ TRẤN MỚI")],
    # 37
    [B("35/60", "LẦN BẠN NGHÈO HƠN LÚC ĐẦU"), B("~65", "SỐ XU TRUNG VỊ CUỐI NĂM")],
    # 38
    [B("15/60", "LẦN THẮNG NHIỀU HƠN THUA MÀ VẪN NGHÈO ĐI")],
    # 39
    [B("2/60", "LẦN BẠN GIÀU NHẤT THỊ TRẤN"), B("9/60", "LẦN LỌT TOP 10"), B("~41", "HẠNG TRUNG VỊ CUỐI NĂM")],
    # 40
    [B("69/101", "NGƯỜI NGHÈO ĐI (TRUNG VỊ 60 THỊ TRẤN)"), B("43%", "SỐ XU CỦA 10 NGƯỜI GIÀU NHẤT"), B("< 7%", "SỐ XU CỦA 50 NGƯỜI NGHÈO NHẤT")],
    # 41
    [D("1% CÓ GIÚP GÌ KHÔNG?", col=BLUE), B("HẠNG 57", "NẾU BẠN CHỈ 50% • 46/60 LẦN NGHÈO ĐI")],
    # 42
    [B("HẠNG 7", "NẾU BẠN THẮNG 55% • 4/60 LẦN NGHÈO ĐI")],
    # 43
    [B("39/60", "THẮNG 60%: LẦN GIÀU NHẤT THỊ TRẤN"), D("PHẢI MAY HƠN RẤT NHIỀU", col=BLUE)],
    # 44
    [D("NẾU CHƠI 10 NĂM?", col=RED), B("~16", "SỐ XU TRUNG VỊ CỦA BẠN"), B("> 92%", "SỐ XU CỦA 10 NGƯỜI GIÀU NHẤT"), B("78/101", "NGƯỜI CÒN CHƯA TỚI 10 ĐỒNG")],
    # 45
    [B("1% LÀ KHÔNG ĐỦ", "THUA MẤT NHIỀU HƠN THẮNG"), B("LAN: 50%", "GIÀU NHẤT ≠ MAY MẮN NHẤT")],
    # 46
    [B("BẰNG NHAU LÚC ĐẦU", "TIỀN VẪN DỒN VỀ NHÓM NHỎ")],
    # 47
    [D("MÔ PHỎNG GIẢ ĐỊNH", "KHÔNG PHẢI LỜI KHUYÊN TÀI CHÍNH"), D("GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI", w=0.8)],
    # 48
    [SP(you_pile(6, "flat"), "ĐỪNG CƯỢC QUÁ NHIỀU", size=48)],
    # 49
    [SP(lambda c: one(c, YOU, s=150), "MAY MẮN HAY NỖ LỰC?", sub="BÌNH LUẬN NGAY")],
]
assert len(SHOTS) == 50, len(SHOTS)

ANCH = {}
