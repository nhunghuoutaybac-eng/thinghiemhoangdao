"""Danh sách cảnh cho thí nghiệm 08 "Mỗi ngày giỏi hơn 1%", khớp 48 câu lời đọc (seed 18, run.json)."""
import random, json, math
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "render"))
from art import *
from props import *

BLUE = (80, 200, 240); YELLOW = (255, 205, 60); RED = (235, 80, 80); GREEN = (110, 210, 110)
WHITE = (255, 255, 255); GOLD = (255, 200, 40)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85)
RUN = json.load(open(os.path.join(HERE, "run.json")))
YOUH, LINHH = RUN["you"], RUN["linh"]
KHOA = RUN["top"]
YOU, LINH, KH = 7, 12, 33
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


def prop(fn):
    def f(c):
        sky(c); sun(c, 1120, 110, 50); cloud(c, 160, 110, 30)
        hill(c, 1000, 520, 800, 200); beach(c, 520)
        fn(c)
    return f


def one(c, seed, x=640, y=680, s=140, mood="smile"):
    person(c, x, y, s, random.Random(seed), "GZ", mood, None)


def duo(c, mood="smile"):
    one(c, YOU, 470, 680, 130, mood); one(c, LINH, 810, 680, 130, mood)


def crown(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, 20); c.line_to(-46, -24); c.line_to(-20, 0); c.line_to(0, -34); c.line_to(20, 0); c.line_to(46, -24); c.line_to(40, 20); c.close_path()
    fill_stroke(c, (1.0, 0.80, 0.15), 5); c.restore()


# ---------- biểu đồ trình độ ----------
X0, X1, Y0, Y1 = 130, 1040, 230, 600


def graph(day, linh=False, ymax=None, khoa=True):
    def f(c):
        c.set_source_rgb(0.13, 0.16, 0.26); c.paint()
        ys = [h['s'] for h in YOUH[:day]] + ([h['s'] for h in LINHH[:day]] if linh else [])
        top = ymax or max(220, max(ys) * 1.12)
        span = min(365, max(40, int(day * 1.15)))
        sx = lambda d: X0 + (X1 - X0) * d / span
        sy = lambda v: Y1 - (Y1 - Y0) * (v - 0) / top
        c.set_source_rgb(0.30, 0.34, 0.48); c.set_line_width(3)
        c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
        for lvl, col, dash in ((100, (0.6, 0.62, 0.7), True), (KHOA, (0.92, 0.32, 0.32), True)):
            if lvl == KHOA and not khoa: continue
            c.set_source_rgb(*col); c.set_line_width(3); c.set_dash([14, 10]); c.move_to(X0, sy(lvl)); c.line_to(X1, sy(lvl)); c.stroke(); c.set_dash([])
        def lab(text, x, y, col, size=24):
            c.select_font_face("Montserrat", 0, 1); c.set_font_size(size)
            c.set_source_rgb(*col); c.move_to(x, y); c.show_text(text)
        lab("100", X0 - 62, sy(100) + 8, (0.7, 0.72, 0.8))
        if khoa: lab("KHOA 188", X0 + 10, sy(KHOA) - 12, (0.95, 0.45, 0.45), 22)
        def line(H, col, lw):
            c.set_source_rgb(*col); c.set_line_width(lw)
            c.move_to(sx(0), sy(100))
            for h in H[:day]: c.line_to(sx(h['day']), sy(h['s']))
            c.stroke()
            if day:
                h = H[day - 1]; c.arc(sx(h['day']), sy(h['s']), 11, 0, 6.2832); fill_stroke(c, col, 4)
                lab(("LINH" if H is LINHH else "BẠN") + f" {h['s']:.0f}", min(sx(h['day']) + 18, X1 - 20), sy(h['s']) + (22 if H is LINHH and linh else -14), col, 24)
        if linh: line(LINHH, (0.35, 0.75, 0.98), 6)
        line(YOUH, (1.0, 0.80, 0.15), 8)
    def labels(img):
        pass
    return f


# ---------- lưới xếp hạng 1.000 người ----------
def town(rank, glow=True):
    def f(c):
        c.set_source_rgb(0.14, 0.17, 0.27); c.paint()
        cols, rows = 40, 25
        gx0, gy0, dx, dy = 190, 235, 21.5, 15.2
        for k in range(1000):
            r_, q = divmod(k, cols)
            x, y = gx0 + q * dx, gy0 + r_ * dy
            v = 1 - k / 1000
            c.set_source_rgb(0.30 + 0.25 * v, 0.34 + 0.25 * v, 0.50 + 0.2 * v)
            c.arc(x, y, 5.2, 0, 6.2832); c.fill()
        k = rank - 1; r_, q = divmod(k, cols)
        x, y = gx0 + q * dx, gy0 + r_ * dy
        if glow:
            for rr_, a in ((34, 0.15), (24, 0.3)):
                c.set_source_rgba(1.0, 0.8, 0.15, a); c.arc(x, y, rr_, 0, 6.2832); c.fill()
        c.set_source_rgb(1.0, 0.80, 0.15); c.arc(x, y, 11, 0, 6.2832); fill_stroke(c, (1.0, 0.80, 0.15), 4)
        # nhãn hạng 1 và 1.000
        c.set_source_rgb(0.92, 0.32, 0.32); c.arc(gx0, gy0, 7, 0, 6.2832); c.fill()
    return f


# ---------- đồng hồ động lực ----------
def meter(p):
    def f(c):
        c.set_source_rgb(0.13, 0.16, 0.26); c.paint()
        x, y, w, h = 520, 220, 240, 390
        rr(c, x - 8, y - 8, w + 16, h + 16, 30); fill_stroke(c, (0.95, 0.95, 0.97), 6)
        col = (0.40, 0.82, 0.45) if p >= 0.6 else ((1.0, 0.75, 0.2) if p >= 0.3 else (0.92, 0.32, 0.32))
        hh = (h - 20) * p
        rr(c, x + 10, y + h - 10 - hh, w - 20, hh, 20); fill_stroke(c, col, 4)
        c.set_source_rgb(0.92, 0.32, 0.32); c.set_line_width(4); c.set_dash([10, 8])
        yy = y + h - 10 - (h - 20) * 0.2; c.move_to(x - 40, yy); c.line_to(x + w + 40, yy); c.stroke(); c.set_dash([])
        rr(c, x + 80, y - 30, 80, 26, 8); fill_stroke(c, (0.95, 0.95, 0.97), 5)
    return f


# ---------- dải ngày tập / nghỉ ----------
def strip(d0, d1, who=None):
    H = who or YOUH
    def f(c):
        c.set_source_rgb(0.13, 0.16, 0.26); c.paint()
        n = d1 - d0 + 1; per = 19; size = 40
        for i, h in enumerate(H[d0 - 1:d1]):
            r_, q = divmod(i, per)
            x, y = 155 + q * 52, 250 + r_ * 62
            col = (0.40, 0.82, 0.45) if h['do'] else ((0.62, 0.64, 0.72) if h['forced'] else (0.92, 0.32, 0.32))
            rr(c, x, y, size, size, 8); fill_stroke(c, col, 3)
    return f


def SG(day, text, linh=False, col=GOLD, sub=None, ymax=None):
    tg = [T(text, 590, 110, 52, col)]
    if sub: tg.append(T(sub, 590, 190, 38, WHITE, angle=3))
    return S(graph(day, linh, ymax), tg, cal=day)


def ST(rank, text, day=None, col=GOLD, sub=None):
    tg = [T(text, 590, 110, 50, col)]
    if sub: tg.append(T(sub, 590, 180, 36, WHITE, angle=3))
    return S(town(rank), tg, cal=day)


def SM(p, text, day=None, col=GOLD):
    return S(meter(p), [T(text, 590, 110, 52, col)], cal=day)


def SP(fn, text, day=None, col=GOLD, sub=None, size=52):
    tg = [T(text, 590 if day else 640, 100, size, col)]
    if sub: tg.append(T(sub, 640, 200, 40, RED, WHITE, 3))
    return S(prop(fn), tg, cal=day)


SHOTS = [
    # 0
    [B("37,8 LẦN", "1% MỖI NGÀY × 365 NGÀY (LÝ THUYẾT)"), D("THỬ TRÊN MÁY TÍNH", "SẼ RA SAO NẾU…")],
    # 1
    [ST(1, "NGÀY 68: HẠNG 1/1.000", 68), ST(511, "VỀ VẠCH XUẤT PHÁT", 351, RED)],
    # 2
    [SG(365, "LINH: GẦN 23 LẦN", True, BLUE), D("CHUYỆN GÌ ĐÃ XẢY RA?", w=0.8)],
    # 3
    [D("THÍ NGHIỆM HOANG ĐẢO", "SẼ RA SAO NẾU…"), ST(511, "HÒN ĐẢO HÔM NAY: 1.000 NGƯỜI")],
    # 4
    [SP(lambda c: (one(c, YOU), book(c, 300, 380, 1.1)), "TIẾNG ANH • CHẠY BỘ • VẼ…"), ST(511, "BẠN: 100 ĐIỂM • HẠNG 511")],
    # 5
    [SP(lambda c: (one(c, KH, 640, 690, 150), crown(c, 640, 330, 1.3)), "KHOA – GIỎI NHẤT: 188 ĐIỂM"), ST(511, "999 NGƯỜI: GIỮ NGUYÊN")],
    # 6
    [B("+1%", "MỖI NGÀY TẬP"), B("−1%", "MỖI NGÀY NGHỈ"), D("KHÔNG TỤT DƯỚI", "MỨC BAN ĐẦU: 100 ĐIỂM")],
    # 7
    [D("KHÁC VỚI LÝ THUYẾT", "TẬP HAY KHÔNG = ĐỘNG LỰC"), SM(0.95, "NGÀY 1: 95% SẼ TẬP")],
    # 8
    [SM(0.9, "HỨNG THÚ GIẢM DẦN"), B("7 NGÀY LIỀN", "ĐỘNG LỰC TĂNG"), B("+10%", "TRÌNH ĐỘ → ĐỘNG LỰC TĂNG MẠNH")],
    # 9
    [SM(0.6, "NGHỈ VÌ LƯỜI → GIẢM", None, RED), B("1–4 NGÀY", "ỐM HOẶC BẬN"), SM(0.18, "DƯỚI 20% = BỎ CUỘC", None, RED)],
    # 10
    [SP(lambda c: duo(c), "BẠN & LINH • CÙNG 100 ĐIỂM"), SP(lambda c: duo(c), "1 NĂM SAU: AI GIỎI HƠN?")],
    # 11
    [SG(1, "101 ĐIỂM"), ST(382, "107 ĐIỂM • HẠNG 382", 7)],
    # 12
    [SG(14, "BẠN 115 • LINH 110", True), ST(164, "123 ĐIỂM • HẠNG 164", 21)],
    # 13
    [SG(30, "135 ĐIỂM"), ST(73, "HẠNG 73", 30)],
    # 14
    [D("ĐIỀU THÚ VỊ ĐẦU TIÊN", w=0.6), SG(30, "KHOA: CHƯA TỚI GẤP ĐÔI BẠN", ymax=230, col=RED)],
    # 15
    [ST(20, "HẠNG 20", 45), ST(4, "HẠNG 4", 60), SG(68, "189 > 188: HẠNG 1!")],
    # 16
    [SG(78, "LINH CŨNG VƯỢT KHOA", True, BLUE), SP(lambda c: (duo(c), crown(c, 470, 368), crown(c, 810, 368)), "TOP 2 / 1.000 NGƯỜI")],
    # 17
    [SG(100, "240 ĐIỂM"), B("39 NGÀY", "CHUỖI TẬP LIÊN TIẾP DÀI NHẤT")],
    # 18
    [D("ĐIỀU BẠN KHÔNG ĐỂ Ý", w=0.7), SG(109, "LINH VƯỢT BẠN", True, BLUE)],
    # 19
    [SG(150, "BẠN 350 • LINH 372", True), D("MỘT CÂU CHUYỆN THÀNH CÔNG?")],
    # 20
    [SP(lambda c: one(c, YOU, mood="sad"), "ỐM 2 NGÀY", 156), SM(0.976, "ĐỘNG LỰC VẪN CAO", 158)],
    # 21
    [SP(lambda c: one(c, YOU, mood="flat"), "KHÔNG ỐM • KHÔNG BẬN", 171), D("NGHỈ 2 NGÀY LIỀN", "VÌ LƯỜI", RED)],
    # 22
    [SM(0.87, "98% → 87%", 172), S(strip(150, 206), [T("XANH: TẬP • ĐỎ: NGHỈ VÌ LƯỜI", 590, 110, 44, YELLOW), T("XÁM: ỐM/BẬN", 590, 185, 36, WHITE, angle=3)])],
    # 23
    [D("CÁI BẪY BẠN KHÔNG THẤY", col=RED), B("MẤT THƯỞNG", "VÌ CHUỖI 7 NGÀY BỊ CẮT"), D("MỐC TIẾN BỘ", "XA DẦN")],
    # 24
    [SM(0.786, "ĐỘNG LỰC 79%", 180), S(strip(150, 206), [T("189–190 • 194–195", 590, 110, 48, RED, WHITE)]), SM(0.398, "CÒN 40%", 200, RED)],
    # 25
    [SG(203, "439 ĐIỂM • CAO NHẤT NĂM")],
    # 26
    [SM(0.196, "DƯỚI 20%", 206, RED), D("NGÀY 206", "BẠN BỎ CUỘC", RED)],
    # 27
    [SG(230, "VẪN 335 ĐIỂM"), SG(250, "274 • VẪN HẠNG 1")],
    # 28
    [ST(3, "MẤT VỊ TRÍ SỐ 1", 288, RED), ST(12, "RƠI KHỎI TOP 10", 304, RED), ST(102, "RƠI KHỎI TOP 100", 324, RED)],
    # 29
    [SG(351, "100 ĐIỂM", col=RED), ST(511, "HẠNG 511 – NHƯ NGÀY ĐẦU", 365, RED)],
    # 30
    [S(strip(1, 114, LINHH), [T("LINH: 340/365 NGÀY TẬP", 590, 110, 46, BLUE)]), B("9 NGÀY", "LINH NGHỈ VÌ LƯỜI CẢ NĂM")],
    # 31
    [SG(365, "LINH: 2.292 ĐIỂM", True, BLUE), B("×12", "SO VỚI KHOA")],
    # 32
    [B("176 vs 340", "NGÀY TẬP: BẠN vs LINH"), B("1 vs ~23", "LẦN, SAU 1 NĂM")],
    # 33
    [D("CHẠY LẠI 60 LẦN", "MỖI LẦN MỘT THỊ TRẤN MỚI")],
    # 34
    [B("45/60", "LẦN BẠN BỎ CUỘC"), B("NGÀY 130", "TRUNG VỊ NGÀY BỎ CUỘC")],
    # 35
    [B("39/60", "LẦN TỪNG ĐỨNG NHẤT"), B("21/60", "LẦN CÒN ĐỨNG NHẤT CUỐI NĂM")],
    # 36
    [D("BẤT NGỜ NHẤT", w=0.6), B("33/60", "LẦN VỀ ĐÚNG 100 ĐIỂM")],
    # 37
    [B("13,9–27,4", "LẦN (15 LẦN KHÔNG BỎ CUỘC)"), B("0/60", "LẦN ĐẠT 37,8 LẦN")],
    # 38
    [B("~25 LẦN", "KHÔNG BAO GIỜ LƯỜI, CHỈ ỐM/BẬN")],
    # 39
    [B("~12 LẦN", "TẬP 9/10 NGÀY"), B("6 LẦN", "TẬP 8/10 NGÀY"), B("~3 LẦN", "TẬP 7/10 NGÀY")],
    # 40
    [B("~1,6 LẦN", "TẬP 6/10 NGÀY • 9/60 LẦN ĐỨNG NHẤT"), B("0/60", "CỨ 2 NGÀY NGHỈ 1 → KHÔNG LẦN NÀO ĐỨNG NHẤT")],
    # 41
    [D("THÊM ĐÚNG 1 LUẬT", "KHÔNG BAO GIỜ NGHỈ 2 NGÀY LIỀN", GOLD)],
    # 42
    [B("45 → 18", "LẦN BỎ CUỘC"), B("21 → 46", "LẦN ĐỨNG NHẤT CUỐI NĂM"), B("1 → 17", "LẦN (TRUNG VỊ)")],
    # 43
    [D("NHỮNG NGÀY NGHỈ LIỀN NHAU", "MỚI KÉO BẠN XUỐNG", RED)],
    # 44
    [B("68 NGÀY", "ĐỂ ĐỨNG NHẤT THỊ TRẤN"), B("NGÀY 171", "NGÀY KHÓ NHẤT"), B("45 → 18", "LẦN BỎ CUỘC NẾU KHÔNG NGHỈ 2 NGÀY LIỀN")],
    # 45
    [D("MÔ PHỎNG GIẢ ĐỊNH", "GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI")],
    # 46
    [SP(lambda c: duo(c), "ÍT BỎ LỠ HƠN, KHÔNG GIỎI HƠN")],
    # 47
    [SP(lambda c: one(c, YOU, s=150), "BẠN SẼ LUYỆN GÌ?", sub="BÌNH LUẬN NGAY")],
]
assert len(SHOTS) == 48, len(SHOTS)

ANCH = {0: [None, "Tôi quyết định"], 1: [None, "Nhưng đến"], 2: [None, "Chuyện gì"], 3: [None, "Hôm nay"], 4: [None, "Bạn đứng"],
        5: [None, "999"], 6: [None, "Nhưng ngày nào", "Chỉ có điều"], 7: [None, "Ngày đầu tiên"], 8: [None, "Tập đủ", "Mỗi lần trình"],
        9: [None, "Thỉnh thoảng", "Và nếu"], 10: [None, "Hai người"], 11: [None, "Ngày thứ bảy"], 12: [None, "Ngày 21"],
        13: [None, "Nhưng bạn"], 14: [None, "Bạn không cần"], 15: [None, "Ngày 60", "Và ngày 68"], 16: [None, "Giờ hai"],
        17: [None, "Đến lúc này"], 18: [None, "Ngày 109"], 19: [None, "Nếu dừng"], 20: [None, "Không sao"], 21: [None, "Lần đầu"],
        22: [None, "Nhưng từ đây"], 23: [None, "Khi chuỗi", "Khi nghỉ nhiều"], 24: [None, "Ngày 189", "Ngày 200"],
        26: [None, "Ngày 206, bạn"], 27: [None, "Ngày 250"], 28: [None, "Ngày 304", "Ngày 324"], 29: [None, "Ngày cuối"],
        30: [None, "Cả năm"], 31: [None, "và gấp hơn 12"], 32: [None, "Nhưng kết quả"], 34: [None, "Trung vị"],
        35: [None, "Nhưng đến cuối"], 36: [None, "Ở 33"], 37: [None, "Không lần"], 39: [None, "8 trên", "7 trên"],
        40: [None, "Còn nếu"], 42: [None, "Số lần đứng", "Và trung vị"], 44: [None, "Hai:", "Ba:"]}
for k, v in ANCH.items():
    assert len(v) == len(SHOTS[k]), k
