"""Danh sách cảnh cho thí nghiệm 09 "Tốt với tất cả mọi người", khớp 50 câu lời đọc (seed 17, run.json)."""
import random, json, math
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "render"))
from art import *
from props import *

BLUE = (80, 200, 240); YELLOW = (255, 205, 60); RED = (235, 80, 80); GREEN = (110, 210, 110)
WHITE = (255, 255, 255); GOLD = (255, 200, 40)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85); NIGHT = (0.13, 0.16, 0.26)
RUN = json.load(open(os.path.join(HERE, "run.json")))
HIST, COINS, STRATS = RUN["hist"], RUN["coins"], RUN["strats"]
YOU_I, TUAN_I, MAI_I, HOA_I = 0, 36, 3, 89
NAMES = {YOU_I: "BẠN", TUAN_I: "TUẤN", MAI_I: "MAI", HOA_I: "HÒA"}
# màu theo kiểu người (0–1)
SC = {'K': (0.40, 0.82, 0.45), 'S': (0.35, 0.68, 0.98), 'I': (0.92, 0.32, 0.32)}
YC = (1.0, 0.80, 0.15)
YOU, TUAN, MAI, HOA = 7, 22, 8, 33   # seed hình nhân vật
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
    cs = COINS[day - 1]; return 1 + sum(1 for x in cs if x > cs[i])


def prop(fn):
    def f(c):
        sky(c); sun(c, 1120, 110, 50); cloud(c, 160, 110, 30)
        hill(c, 1000, 520, 800, 200); beach(c, 520)
        fn(c)
    return f


def one(c, seed, x=640, y=680, s=140, mood="smile"):
    person(c, x, y, s, random.Random(seed), "GZ", mood, None)


def coin(c, x, y, r=26, text="+3"):
    c.arc(x, y, r, 0, 6.2832); fill_stroke(c, (1.0, 0.80, 0.15), 4)
    lab(c, text, x, y + r * 0.35, (0.35, 0.22, 0.05), int(r * 0.9), True)


def cross(c, x, y, s=40):
    c.set_source_rgb(0.92, 0.25, 0.25); c.set_line_width(14); c.set_line_cap(1)
    c.move_to(x - s, y - s); c.line_to(x + s, y + s); c.move_to(x + s, y - s); c.line_to(x - s, y + s); c.stroke()


def crown(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, 20); c.line_to(-46, -24); c.line_to(-20, 0); c.line_to(0, -34); c.line_to(20, 0); c.line_to(46, -24); c.line_to(40, 20); c.close_path()
    fill_stroke(c, (1.0, 0.80, 0.15), 5); c.restore()


def meet(left_help=True, right_help=True, ls=YOU, rs=TUAN, lmood="smile", rmood="smile"):
    """Hai người gặp nhau: đồng xu bay sang nếu giúp, dấu X nếu không."""
    def fn(c):
        one(c, ls, 400, 690, 140, lmood); one(c, rs, 880, 690, 140, rmood)
        if left_help:
            c.set_source_rgb(0.25, 0.6, 0.3); c.set_line_width(8); c.move_to(520, 360); c.curve_to(580, 300, 700, 300, 760, 360); c.stroke()
            coin(c, 640, 300, 30)
        else:
            cross(c, 640, 330, 30)
        if right_help:
            c.set_source_rgb(0.25, 0.4, 0.8); c.set_line_width(8); c.move_to(760, 460); c.curve_to(700, 520, 580, 520, 520, 460); c.stroke()
            coin(c, 640, 515, 30)
        else:
            cross(c, 640, 490, 30)
    return prop(fn)


# ---------- lưới 101 người, tô màu theo kiểu ----------
def grid(day, hl=(YOU_I,), legend=True):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        st = STRATS[day - 1]
        cols = 13; gx0, gy0, dx, dy = 150, 280, 64, 46
        order = list(range(1, 101))
        slots = [YOU_I] + order
        for k, i in enumerate(slots):
            r_, q = divmod(k, cols)
            x, y = gx0 + q * dx, gy0 + r_ * dy
            col = YC if i == YOU_I else SC[st[i]]
            if i in hl:
                for rr_, a in ((30, 0.18), (22, 0.35)):
                    c.set_source_rgba(1, 1, 1, a); c.arc(x, y, rr_, 0, 6.2832); c.fill()
            c.arc(x, y, 15 if i != YOU_I else 18, 0, 6.2832); fill_stroke(c, col, 3)
            if i in hl:
                lab(c, NAMES.get(i, ""), x, y - 24, (1, 1, 1), 18, True)
        if legend:
            cnt = {s: st[1:].count(s) for s in 'KSI'}
            for j, (s, name) in enumerate((('K', 'TỐT BỤNG'), ('S', 'SÒNG PHẲNG'), ('I', 'ÍCH KỶ'))):
                y = 345 + j * 70
                c.arc(1010, y, 16, 0, 6.2832); fill_stroke(c, SC[s], 3)
                lab(c, name, 1036, y - 4, (1, 1, 1), 20)
                lab(c, str(cnt[s]), 1036, y + 22, SC[s], 24)
            c.arc(1010, 555, 18, 0, 6.2832); fill_stroke(c, YC, 3); lab(c, "BẠN", 1036, 563, YC, 22)
    return f


# ---------- biểu đồ số người mỗi kiểu theo ngày ----------
X0, X1, Y0, Y1 = 130, 1040, 240, 600


def share(day):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        span = max(40, int(day * 1.3))
        sx = lambda d: X0 + (X1 - X0) * d / span
        sy = lambda v: Y1 - (Y1 - Y0) * v / 100
        for lo_keys, s in ((('K', 'S', 'I'), 'I'), (('K', 'S'), 'S'), (('K',), 'K')):
            c.move_to(sx(0), sy(0))
            for h in HIST[:day]:
                c.line_to(sx(h['day']), sy(sum(h['cnt'][k] for k in lo_keys)))
            c.line_to(sx(day), sy(0)); c.close_path(); c.set_source_rgb(*SC[s]); c.fill()
        c.set_source_rgb(0.30, 0.34, 0.48); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.move_to(sx(day), Y0 - 10); c.line_to(sx(day), Y1); c.stroke()
        h = HIST[day - 1]['cnt']
        lab(c, f"ÍCH KỶ {h['I']}", sx(day) + 12, Y0 + 26, (1, 0.6, 0.6), 22)
        lab(c, f"SÒNG PHẲNG {h['S']}", sx(day) + 12, sy(h['K'] + h['S'] / 2) + 8, (0.75, 0.88, 1), 22)
        lab(c, f"TỐT BỤNG {h['K']}", sx(day) + 12, Y1 - 14, (0.8, 1, 0.8), 22)
        lab(c, "0", X0 - 30, Y1 + 8, (0.7, 0.72, 0.8)); lab(c, "100", X0 - 56, Y0 + 8, (0.7, 0.72, 0.8))
    return f


# ---------- biểu đồ đồng xu ----------
LINE = {YOU_I: (YC, 8), TUAN_I: (SC['I'], 5), HOA_I: (SC['K'], 5), MAI_I: ((0.85, 0.55, 0.95), 5)}


def coins(day, who=(YOU_I,), mean=True):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        top = max(max(COINS[d][i] for d in range(day) for i in who), HIST[day - 1]['mean']) * 1.12
        top = max(top, 200)
        span = min(365, max(40, int(day * 1.12)))
        sx = lambda d: X0 + (X1 - X0) * d / span
        sy = lambda v: Y1 - (Y1 - Y0) * v / top
        c.set_source_rgb(0.30, 0.34, 0.48); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        lab(c, "0", X0 - 30, Y1 + 8, (0.7, 0.72, 0.8))
        if mean:
            c.set_source_rgb(0.6, 0.62, 0.7); c.set_line_width(3); c.set_dash([12, 9]); c.move_to(sx(0), sy(100))
            for h in HIST[:day]: c.line_to(sx(h['day']), sy(h['mean']))
            c.stroke(); c.set_dash([])
        labs = []
        for i in sorted(who, key=lambda i: i == YOU_I):
            col, lw = LINE[i]
            c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(sx(0), sy(100))
            for d in range(day): c.line_to(sx(d + 1), sy(COINS[d][i]))
            c.stroke()
            x, y = sx(day), sy(COINS[day - 1][i])
            c.arc(x, y, 10, 0, 6.2832); fill_stroke(c, col, 4)
            labs.append([y, i, x, col])
        labs.sort()
        for k in range(1, len(labs)):
            if labs[k][0] - labs[k - 1][0] < 28: labs[k][0] = labs[k - 1][0] + 28
        for y, i, x, col in labs:
            lab(c, f"{NAMES[i]} {COINS[day - 1][i]}", min(x + 18, X1 - 30), y + 8, col, 24)
        if mean:
            lab(c, "TRUNG BÌNH", X0 + 10, sy(HIST[day - 1]['mean'] * 0.5 + 50) if day < 5 else Y1 - 14, (0.7, 0.72, 0.8), 18)
    return f


# ---------- bậc xếp hạng: 101 cột theo số đồng xu ----------
def ladder(day, who=(YOU_I,)):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        cs, st = COINS[day - 1], STRATS[day - 1]
        order = sorted(range(101), key=lambda i: -cs[i])
        mx = cs[order[0]] * 1.05
        bw = (X1 - X0) / 101
        hk = sorted(order.index(i) for i in who)
        off = {}
        for n, k in enumerate(hk):
            off[k] = 30 if n and (k - hk[n - 1]) * bw < 90 and not off.get(hk[n - 1]) else 0
        for k, i in enumerate(order):
            h = (Y1 - Y0 - 40) * cs[i] / mx
            x = X0 + k * bw
            col = YC if i == YOU_I else SC[st[i]]
            c.rectangle(x + 1, Y1 - h, bw - 2, h); c.set_source_rgb(*col); c.fill()
            if i in who:
                c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.rectangle(x - 1, Y1 - h - 2, bw + 2, h + 2); c.stroke()
                ty = Y1 - h - 18 - off.get(k, 0)
                c.move_to(x + bw / 2, ty + 8); c.line_to(x + bw / 2, Y1 - h - 4); c.stroke()
                lab(c, f"{NAMES[i]} #{k + 1}", min(max(x + bw / 2, X0 + 60), X1 - 60), ty, (1, 1, 1), 20, True)
        lab(c, "HẠNG 1", X0, Y1 + 30, (0.7, 0.72, 0.8), 20)
        lab(c, "HẠNG 101", X1 - 100, Y1 + 30, (0.7, 0.72, 0.8), 20)
    return f


def SG(day, text, who=(YOU_I,), col=GOLD, sub=None, mean=True):
    tg = [T(text, 590, 110, 50, col)]
    if sub: tg.append(T(sub, 590, 185, 36, WHITE, angle=3))
    return S(coins(day, who, mean), tg, cal=day)


def SL(day, text, who=(YOU_I,), col=GOLD, sub=None):
    tg = [T(text, 590, 110, 50, col)]
    if sub: tg.append(T(sub, 590, 185, 36, WHITE, angle=3))
    return S(ladder(day, who), tg, cal=day)


def SN(day, text, hl=(YOU_I,), col=GOLD, sub=None):
    tg = [T(text, 590, 110, 50, col)]
    if sub: tg.append(T(sub, 590, 185, 36, WHITE, angle=3))
    return S(grid(day, hl), tg, cal=day)


def SA(day, text, col=GOLD, sub=None):
    tg = [T(text, 590, 110, 50, col)]
    if sub: tg.append(T(sub, 590, 185, 36, WHITE, angle=3))
    return S(share(day), tg, cal=day)


def SP(fn, text, day=None, col=GOLD, sub=None, size=52):
    tg = [T(text, 590 if day else 640, 100, size, col)]
    if sub: tg.append(T(sub, 640, 200, 40, RED, WHITE, 3))
    return S(prop(fn), tg, cal=day)


def SM(text, lh=True, rh=True, rs=TUAN, day=None, col=GOLD, sub=None, rmood="smile", lmood="smile"):
    tg = [T(text, 590 if day else 640, 100, 50, col)]
    if sub: tg.append(T(sub, 640, 190, 38, WHITE, angle=3))
    return S(meet(lh, rh, YOU, rs, lmood, rmood), tg, cal=day)


def trio(c):
    one(c, TUAN, 330, 680, 120, "smile"); one(c, MAI, 640, 680, 120); one(c, HOA, 950, 680, 120)


SHOTS = [
    # 0
    [D("SỐNG TỐT QUÁ THÌ THIỆT?", w=1.0), D("THỬ TRÊN MÁY TÍNH", "SẼ RA SAO NẾU…")],
    # 1
    [SL(123, "NGÀY 123: HẠNG 99/101", col=RED), SL(90, "NGƯỜI ÍCH KỶ: HẠNG 1", (TUAN_I,), RED)],
    # 2
    [SL(365, "CUỐI NĂM: HẠNG 4"), SL(365, "ÍCH KỶ: HẠNG 64", (TUAN_I,), RED), D("CHUYỆN GÌ ĐÃ XẢY RA?", w=0.8)],
    # 3
    [D("THÍ NGHIỆM HOANG ĐẢO", "SẼ RA SAO NẾU…"), S(grid(1, (YOU_I,), False), [T("100 NGƯỜI + BẠN", 590, 110, 50, GOLD)])],
    # 4
    [SM("MỖI NGÀY GẶP 3 NGƯỜI"), SM("GIÚP HAY KHÔNG GIÚP?", True, False, rmood="flat")],
    # 5
    [B("−1", "ĐỒNG XU: NGƯỜI GIÚP MẤT"), B("+3", "ĐỒNG XU: NGƯỜI ĐƯỢC GIÚP NHẬN")],
    # 6
    [S(grid(1, ()), [T("30 TỐT BỤNG: AI CŨNG GIÚP", 590, 110, 46, (130, 220, 130))]), S(grid(1, ()), [T("30 ÍCH KỶ: CHỈ NHẬN", 590, 110, 46, RED, WHITE)])],
    # 7
    [S(grid(1, ()), [T("40 SÒNG PHẲNG", 590, 110, 50, BLUE)]), SM("LẦN TRƯỚC KHÔNG GIÚP?", False, False, rmood="flat", sub="LẦN NÀY CŨNG KHÔNG")],
    # 8
    [B("5%", "ĐỊNH GIÚP NHƯNG QUÊN / BẬN"), SM("BỊ TỪ CHỐI!", True, False, rs=MAI, lmood="sad")],
    # 9
    [D("CUỐI MỖI THÁNG", "NHÌN SANG NGƯỜI KHÁC"), D("AI KIẾM NHIỀU HƠN?", "BẮT CHƯỚC CÁCH SỐNG", BLUE)],
    # 10
    [SP(lambda c: (one(c, YOU, s=150), coin(c, 450, 360, 34), coin(c, 830, 360, 34)), "BẠN: TỐT VỚI TẤT CẢ", sub="KHÔNG BAO GIỜ ĐỔI")],
    # 11
    [B("100", "ĐỒNG XU MỖI NGƯỜI LÚC ĐẦU"), SP(trio, "TUẤN (ÍCH KỶ) • MAI • HÒA", size=44)],
    # 12
    [SG(1, "104 ĐỒNG • HẠNG 44", mean=False)],
    # 13
    [SL(1, "GIÀU NHẤT: NGƯỜI ÍCH KỶ", col=RED, who=()), B("155 vs 131", "NGÀY 10: ÍCH KỶ vs TỐT BỤNG")],
    # 14
    [SM("ÍCH KỶ: CHỈ NHẬN", True, False, rmood="smile", sub="KHÔNG MẤT ĐỒNG NÀO")],
    # 15
    [SG(30, "BẠN 201 • HẠNG 56", (YOU_I, TUAN_I)), SL(30, "TUẤN: HẠNG 8", (YOU_I, TUAN_I), RED)],
    # 16
    [B("146 • 100 • 91", "THÁNG 1: ÍCH KỶ • SÒNG PHẲNG • TỐT BỤNG")],
    # 17
    [SN(30, "CUỐI THÁNG 1", ()), SN(31, "15 NGƯỜI ĐỔI CÁCH SỐNG", ()), SA(31, "ÍCH KỶ: 30 → 42", RED)],
    # 18
    [SN(31, "MAI: TỪ NAY KHÔNG GIÚP AI", (YOU_I, MAI_I), RED)],
    # 19
    [SA(61, "45 NGƯỜI ÍCH KỶ", RED), SN(61, "GẦN NỬA THỊ TRẤN CHỈ NHẬN", (), RED)],
    # 20
    [SM("BẠN VẪN GIÚP", True, False, lmood="flat"), B("24 ĐỒNG", "CẢ THÁNG THỨ 3 BẠN KIẾM ĐƯỢC")],
    # 21
    [SL(90, "TUẤN: GIÀU NHẤT • 421", (TUAN_I, YOU_I), RED), SL(90, "BẠN: HẠNG 93", (YOU_I, MAI_I))],
    # 22
    [SL(123, "NGÀY 123: HẠNG 99/101", col=RED), D("SỐNG TỐT QUÁ THÌ THIỆT?", col=RED)],
    # 23
    [D("NHƯNG CÓ MỘT CHUYỆN…", w=0.6), SA(90, "NGƯỜI TỐT BỤNG ÍT DẦN", (130, 220, 130))],
    # 24
    [SM("SÒNG PHẲNG CÓ TRÍ NHỚ", False, False, rs=MAI, rmood="flat", sub="LẦN 2: KHÔNG GIÚP ÍCH KỶ"), SM("SÒNG PHẲNG GIÚP NHAU", True, True, rs=MAI)],
    # 25
    [SL(97, "GIÀU NHẤT: NGƯỜI SÒNG PHẲNG", (), BLUE)],
    # 26
    [B("43 • 55 • 79", "THÁNG 4: ÍCH KỶ • TỐT BỤNG • SÒNG PHẲNG"), D("ÍCH KỶ KHÔNG CÒN LỜI", col=RED)],
    # 27
    [SA(121, "ÍCH KỶ: 43 → 38", RED), SA(181, "→ 35 → 29", RED), SA(211, "NGÀY 211: CÒN 14", (130, 220, 130))],
    # 28
    [SN(91, "MAI → SÒNG PHẲNG", (YOU_I, MAI_I), BLUE)],
    # 29
    [SM("BẠN VẪN NHƯ CŨ", True, True, rs=HOA), SN(211, "THỊ TRẤN ĐÃ ĐỔI", ())],
    # 30
    [SG(204, "VƯỢT TUẤN", (YOU_I, TUAN_I)), SL(213, "NỬA TRÊN THỊ TRẤN", (YOU_I,)), SL(289, "TOP 10!", (YOU_I,))],
    # 31
    [D("VƯỢT CẢ NGƯỜI SÒNG PHẲNG?", "TẠI SAO?", BLUE)],
    # 32
    [B("5%", "QUÊN GIÚP VÌ BẬN"), SM("MỘT LẦN QUÊN…", False, True, rs=MAI, lmood="flat"), SM("…THÀNH CHUỖI TỪ CHỐI", False, False, rs=MAI, lmood="sad", rmood="sad")],
    # 33
    [SM("KHÔNG ĐỂ BỤNG", True, False, rs=MAI, rmood="flat"), SM("LẠI ĐƯỢC GIÚP", True, True, rs=MAI)],
    # 34
    [B("121 • 88 • 84", "THÁNG 12: TỐT BỤNG • SÒNG PHẲNG • ÍCH KỶ"), B("143", "ĐỒNG BẠN KIẾM THÁNG 12")],
    # 35
    [SG(365, "1.291 ĐỒNG • HẠNG 4", (YOU_I, HOA_I)), SL(365, "HÒA: HẠNG 1 • 1.313", (YOU_I, HOA_I), (130, 220, 130))],
    # 36
    [SL(90, "NGÀY 90: HÒA HẠNG 94", (HOA_I, YOU_I), RED), SG(365, "HÒA: 94 → 1", (HOA_I, YOU_I), (130, 220, 130))],
    # 37
    [SG(365, "TUẤN: 881 • HẠNG 64", (TUAN_I, YOU_I, HOA_I), RED), SN(271, "NGÀY 271: TUẤN → TỐT BỤNG", (TUAN_I,), (130, 220, 130))],
    # 38
    [SG(365, "MAI: 910 • HẠNG 63", (MAI_I, YOU_I), (220, 150, 240))],
    # 39
    [B("1.035", "LẦN BẠN GIÚP NGƯỜI KHÁC"), B("343", "LẦN BỊ TỪ CHỐI (277 LẦN BỞI ÍCH KỶ)"), B("HẠNG 4", "VẪN ĐỨNG THỨ 4")],
    # 40
    [D("CHẠY LẠI 60 LẦN", "MỖI LẦN MỘT THỊ TRẤN MỚI")],
    # 41
    [B("55/60", "LẦN TỪNG RƠI VÀO 10 NGƯỜI NGHÈO NHẤT"), B("25/60", "LẦN TỪNG NGHÈO NHẤT THỊ TRẤN")],
    # 42
    [B("56/60", "LẦN CUỐI NĂM Ở NỬA TRÊN"), B("~22", "HẠNG TRUNG VỊ CUỐI NĂM"), B("0/60", "LẦN ĐỨNG NHẤT")],
    # 43
    [D("NẾU BẠN SỐNG ÍCH KỶ?", col=RED), B("HẠNG 14", "THÁNG ĐẦU (TRUNG VỊ) • 25 LẦN TOP 10")],
    # 44
    [B("HẠNG 74", "CUỐI NĂM (TRUNG VỊ)"), B("59/60", "LẦN Ở NỬA DƯỚI THỊ TRẤN"), B("53/60", "LẦN KIẾM ÍT HƠN BẠN TỐT BỤNG")],
    # 45
    [D("NẾU BẠN SÒNG PHẲNG?", col=BLUE), B("18 vs 89", "HẠNG GIỮA NĂM: SÒNG PHẲNG vs TỐT BỤNG"), B("28 vs 22", "HẠNG CUỐI NĂM: SÒNG PHẲNG vs TỐT BỤNG")],
    # 46
    [B("CÓ THIỆT", "LÚC ĐẦU, KHI NHIỀU NGƯỜI CHỈ NHẬN"), B("ÍCH KỶ", "THẮNG NHANH, RỒI THIỆT NHẤT"), B("KHÔNG ĐỂ BỤNG", "ĐƯỢC GIÚP NHIỀU NHẤT")],
    # 47
    [D("MÔ PHỎNG GIẢ ĐỊNH", "GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI")],
    # 48
    [SP(lambda c: (one(c, HOA, 640, 690, 150), crown(c, 640, 330, 1.3)), "KHÔNG ĐỔI TRONG THÁNG TỆ NHẤT", size=44)],
    # 49
    [SP(lambda c: one(c, YOU, s=150), "BẠN LÀ KIỂU NGƯỜI NÀO?", sub="BÌNH LUẬN NGAY")],
]
assert len(SHOTS) == 50, len(SHOTS)

ANCH = {}
