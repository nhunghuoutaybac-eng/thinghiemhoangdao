"""Danh sách cảnh cho thí nghiệm "Kể bí mật cho 1 người", khớp 51 câu lời đọc.
Một cảnh = (hàm vẽ nền cairo, danh sách nhãn, năm trên thẻ lịch, số lớn)."""
import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "render"))
from art import *
from props import *
import props

BLUE = (80, 200, 240); ORANGE = (250, 140, 60); YELLOW = (255, 205, 60); RED = (235, 80, 80)
GREEN = (110, 210, 110); WHITE = (255, 255, 255); PURPLE = (170, 140, 240); PINK = (255, 110, 170)
NDC, VPC = (255, 205, 60), (110, 170, 245)
props.COLW, props.COLE = (0.45, 0.75, 0.35), (0.40, 0.62, 0.95)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85)


def T(text, x, y, size=46, bg=YELLOW, fg=(40, 30, 30), angle=-3):
    return dict(text=text, x=x, y=y, size=size, bg=bg, fg=fg, angle=angle)


def skyf(c, skyk):
    if skyk == "day": sky(c); sun(c, 1120, 110, 50); cloud(c, 160, 110, 30)
    elif skyk == "sunset": sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65)); sun(c, 1120, 120, 55)
    elif skyk == "storm": sky(c, (0.40, 0.44, 0.50), (0.58, 0.62, 0.66))
    elif skyk == "dry": sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72)); sun(c, 1100, 120, 70)
    elif skyk == "night": sky(c, (0.10, 0.14, 0.30), (0.22, 0.26, 0.45))


def beach_crowd(kind="GZ", mood="smile", skyk="day", n=50, seed=1):
    def f(c):
        skyf(c, skyk)
        sea(c, 380); beach(c, 470)
        palm(c, 90, 500, 230, -0.15); palm(c, 1190, 520, 260, 0.12)
        crowd(c, 170, 1110, 470, 640, n, 62, random.Random(seed), kind, mood, 0.0)
    return f


def village(kind="GZ", mood="smile", skyk="sunset", n=30, seed=5, store=None, party=False):
    def f(c):
        skyf(c, skyk)
        hill(c, 900, 470, 900, 260); hill(c, 300, 470, 700, 180, (0.40, 0.70, 0.36))
        beach(c, 470)
        hut(c, 1100, 510, 0.85)
        if store is not None: granary(c, 190, 560, 0.75, store)
        else: hut(c, 200, 520, 1.0)
        if party: campfire(c, 640, 470, 0.7)
        if n:
            crowd(c, 380, 1000, 480, 640, n, 66, random.Random(seed), kind, mood, 0.0)
    return f


def split(nl=26, nr=26, moodl="smile", moodr="smile", skyk="day"):
    def f(c):
        skyf(c, skyk)
        sea(c, 400); beach(c, 480)
        c.set_source_rgb(*OUT); c.set_line_width(6); c.move_to(W / 2, 0); c.line_to(W / 2, H); c.stroke()
        if nl: crowd(c, 60, 580, 490, 640, nl, 58, random.Random(11), "GZ", moodl)
        if nr: crowd(c, 700, 1220, 490, 640, nr, 58, random.Random(12), "GZ", moodr)
    return f


def stores(fl, fr, skyk="day"):
    """Hai nhà kho cạnh nhau: tây (tiết kiệm) và đông (tiêu hoang)."""
    def f(c):
        skyf(c, skyk)
        hill(c, 640, 560, 1400, 160); beach(c, 560)
        c.set_source_rgb(*OUT); c.set_line_width(6); c.move_to(W / 2, 0); c.line_to(W / 2, H); c.stroke()
        granary(c, 330, 620, 1.05, fl); granary(c, 950, 620, 1.05, fr)
    return f


def mapf(year):
    def f(c):
        island_map(c, year)
    return f


def prop(fn, skyk="day", ground=True):
    def f(c):
        skyf(c, skyk)
        if ground:
            hill(c, 1000, 520, 800, 200); beach(c, 520)
        fn(c)
    return f


def plain(rgb):
    def f(c):
        c.set_source_rgb(*rgb); c.paint()
    return f


def duo(c, x=640, y=640, kinds=("GZ", "GZ"), mood="smile", s=110, gap=110, seeds=(21, 22)):
    person(c, x - gap, y, s, random.Random(seeds[0]), kinds[0], mood, None)
    person(c, x + gap, y, s, random.Random(seeds[1]), kinds[1], mood, None)


def one(c, kind, x=640, y=660, s=130, mood="smile", seed=40):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def party(c):
    feast(c, 640, 560, 1.0)
    for i, x in enumerate((250, 400, 880, 1030)):
        person(c, x, 690, 95, random.Random(70 + i), "GZ", "smile", None)


def family(c, kind, n, seed, x0=200, x1=1080):
    """Hàng con cháu: n người nhỏ."""
    rnd = random.Random(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        person(c, x, 610 - (i % 2) * 25, 72, rnd, kind, "smile", None)


YOU, VY = 7, 12   # seed vẽ cố định: "bạn" và Vy
CAL_LABEL = "NGÀY"


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)




def thinkers(c, n=6, seed=3):
    """Dân văn phòng: ngồi nghĩ, có sách."""
    rnd = random.Random(seed)
    for i in range(n):
        x = 160 + i * (960 / max(1, n - 1)); y = 600 + (i % 2) * 40
        person(c, x, y, 78, rnd, "GZ", "smile", None)
    book(c, 640, 330, 1.2)


def farmers(c, n=8, seed=8):
    """Nông dân bên ruộng."""
    field(c, 430)
    crowd(c, 200, 1080, 560, 680, n, 64, random.Random(seed), "GZ", "smile", 0.0)


def ssplit(nl, nr, tl, tr, cal=None, ml="smile", mr="smile", skyk="day", size=64):
    return S(split(nl, nr, ml, mr, skyk), [T(tl, 330, 110, size, NDC), T(tr, 960, 110, size, VPC)], cal=cal)


def graves(c, n, x0=260, x1=1020):
    for i in range(n):
        grave(c, x0 + (x1 - x0) * i / max(1, n - 1), 560 + (i % 2) * 40, 0.9)


def B(a, b, w=1.0):
    return S(plain(CREAM), [], big=(a, b), w=w)


def D(a, b=None, col=YELLOW, w=1.0):
    tg = [T(a, 640, 340 if b else 360, 60, col)]
    if b:
        tg.append(T(b, 640, 450, 44, WHITE, angle=3))
    return S(plain(DARK), tg, w=w)


GOLD = (255, 200, 40)


def school(n, classes, ver_true=None):
    """25 lớp (5x5), mỗi lớp 40 chấm. n người biết phân bố minh họa trong 'classes' lớp (lớp của bạn ở góc trên trái).
    Chấm vàng = biết bản đúng, chấm đỏ = biết bản đã bị nói sai (theo tỉ lệ ver_true nếu có)."""
    def f(c):
        c.set_source_rgb(0.15, 0.18, 0.28); c.paint()
        rnd = random.Random(3)
        order = list(range(25)); rest = order[1:]; rnd.shuffle(rest); order = [0] + rest
        reach = order[:max(1, classes)]
        left = n; counts = {}
        for i, k in enumerate(reach):
            share = left if i == len(reach) - 1 else max(1, min(40, round(left * (0.5 if i == 0 else 1.0 / (len(reach) - i)))))
            share = min(40, share); counts[k] = share; left -= share
            if left <= 0: break
        while left > 0:
            for k in reach:
                if left <= 0: break
                if counts.get(k, 0) < 40: counts[k] = counts.get(k, 0) + 1; left -= 1
        wrong_total = 0 if ver_true is None else round(n * (1 - ver_true))
        dots = []
        for k in range(25):
            r_, col = divmod(k, 5)
            x0, y0 = 170 + col * 192, 250 + r_ * 92
            c.set_source_rgb(0.24, 0.28, 0.40); c.rectangle(x0 - 6, y0 - 6, 176, 80); c.fill()
            for j in range(40):
                rr_, cc = divmod(j, 10)
                dots.append((k, j, x0 + 8 + cc * 16, y0 + 8 + rr_ * 17))
        lit = []
        for k, j, x, y in dots:
            on = j < counts.get(k, 0)
            c.set_source_rgb(0.42, 0.46, 0.58) if not on else c.set_source_rgb(1.0, 0.80, 0.15)
            if on: lit.append((x, y))
            c.arc(x, y, 5.5, 0, 6.2832); c.fill()
        r2 = random.Random(8); r2.shuffle(lit)
        c.set_source_rgb(0.95, 0.30, 0.30)
        for x, y in lit[:wrong_total]:
            c.arc(x, y, 5.5, 0, 6.2832); c.fill()
    return f


def bubble(c, x, y, s=1.0, text_dots=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-90, -40); c.curve_to(-90, -95, 90, -95, 90, -40); c.curve_to(90, 10, -10, 10, -30, 10)
    c.line_to(-60, 45); c.line_to(-50, 8); c.curve_to(-90, 0, -90, -20, -90, -40); c.close_path()
    fill_stroke(c, (1, 1, 1), 5)
    c.set_source_rgb(0.2, 0.15, 0.15)
    for dx in (-40, 0, 40):
        c.arc(dx, -42, 9, 0, 6.2832); c.fill()
    c.restore()


def whisper(c, kinds=("GZ", "GZ"), seeds=(YOU, VY), mood=("smile", "smile")):
    person(c, 470, 680, 130, random.Random(seeds[0]), kinds[0], mood[0], None)
    person(c, 810, 680, 130, random.Random(seeds[1]), kinds[1], mood[1], None)
    bubble(c, 600, 300, 1.0)


def SC_(n, classes, cal=None, top=None, sub=None, vt=None):
    tg = [T(top or f"{n} NGƯỜI BIẾT", 640, 110, 58, GOLD)]
    if sub: tg.append(T(sub, 640, 200, 40, WHITE, angle=3))
    return S(school(n, classes, vt), tg, cal=cal)


SHOTS = [
    # 0
    [S(prop(lambda c: whisper(c)), [T("1 BÍ MẬT", 640, 100, 62, GOLD)]),
     S(prop(lambda c: (whisper(c), )), [T("“ĐỪNG KỂ VỚI AI”", 640, 100, 56, WHITE)])],
    # 1
    [SC_(102, 21, 10, "102 NGƯỜI BIẾT"), SC_(234, 25, 14, "CẢ 25 LỚP")],
    # 2
    [SC_(630, 25, 37, "CHỈ 1/5 NGHE ĐÚNG", "VÀNG: BẢN ĐÚNG • ĐỎ: BẢN BỊ SAI", 0.224),
     D("CHUYỆN GÌ ĐÃ XẢY RA?", w=0.7)],
    # 3
    [D("THÍ NGHIỆM HOANG ĐẢO", "SẼ RA SAO NẾU…"), S(school(0, 1), [T("HÒN ĐẢO HÔM NAY: 1 NGÔI TRƯỜNG", 640, 110, 46, YELLOW)])],
    # 4
    [S(school(0, 1), [T("1.000 HỌC SINH • 25 LỚP", 640, 110, 52, YELLOW)]),
     S(prop(lambda c: (crowd(c, 250, 1030, 520, 660, 8, 66, random.Random(4), "GZ", "smile", 0.0))), [T("6 BẠN CÙNG LỚP + 2 BẠN LỚP KHÁC", 640, 100, 44, YELLOW)])],
    # 5
    [S(prop(lambda c: (one(c, "GZ", 420, 680, 120, "flat", 20), one(c, "GZ", 860, 680, 120, "smile", 21), bubble(c, 980, 300, 0.8))), [T("GIỮ KÍN", 420, 110, 50, BLUE), T("NGỨA MIỆNG", 860, 210, 50, RED, WHITE, 3)]),
     B("4/10", "NGƯỜI GIỮ KÍN")],
    # 6
    [B("3 NGÀY", "MỖI NGÀY KỂ CHO 1 NGƯỜI BẠN")],
    # 7
    [B("1/10", "KHẢ NĂNG BỊ THÊM THẮT MỖI LẦN KỂ"), D("TAM SAO THẤT BẢN", w=0.8)],
    # 8
    [S(prop(lambda c: one(c, "GZ", 640, 680, 140, "smile", VY)), [T("VY – BẠN THÂN NHẤT", 640, 100, 54, GOLD)]),
     S(prop(lambda c: one(c, "GZ", 640, 680, 140, "smile", VY)), [T("“MÌNH HỨA!”", 640, 100, 56, WHITE)])],
    # 9
    [S(prop(lambda c: whisper(c)), [T("BẠN → VY", 640, 100, 60, GOLD)], cal="0")],
    # 10
    [S(prop(lambda c: (one(c, "GZ", 470, 680, 130, "smile", VY), one(c, "GZ", 810, 680, 130, "smile", 30), bubble(c, 600, 300))), [T("VY NGỨA MIỆNG", 640, 100, 56, RED, WHITE)], cal=1),
     SC_(5, 1, 2, "5 NGƯỜI • 1 LỚP")],
    # 11
    [SC_(8, 2, 3, "8 NGƯỜI • 2 LỚP", "1 NGƯỜI NGHE BẢN BỊ SAI", 0.875)],
    # 12
    [SC_(13, 5, 4, "13 NGƯỜI • 5 LỚP"), B("2 → 5", "LỚP, CHỈ TRONG 1 NGÀY")],
    # 13
    [S(prop(lambda c: (crowd(c, 120, 520, 520, 660, 6, 60, random.Random(5), "GZ"), crowd(c, 760, 1160, 520, 660, 6, 60, random.Random(6), "GZ"), bubble(c, 640, 300, 0.9))), [T("NHỮNG CÂY CẦU", 640, 100, 58, GOLD)])],
    # 14
    [SC_(19, 6, 5, "19"), SC_(28, 7, 6, "28"), SC_(42, 9, 7, "42", "GẦN GẤP RƯỠI MỖI NGÀY")],
    # 15
    [SC_(57, 16, 8, "57 NGƯỜI • 16 LỚP"), SC_(57, 16, 8, "37/100 NGHE ĐÚNG", None, 0.368)],
    # 16
    [D("NGÀY 9", "CHUYỆN KỲ LẠ", w=0.6), S(prop(lambda c: whisper(c, seeds=(31, YOU))), [T("BÍ MẬT QUAY VỀ BẠN", 640, 100, 54, GOLD)], cal=9)],
    # 17
    [B("6 LẦN KỂ", "RỒI QUAY LẠI TAI BẠN"), S(prop(lambda c: whisper(c, seeds=(31, YOU), mood=("smile", "sad"))), [T("ĐÃ KHÁC ĐI", 640, 100, 58, RED, WHITE)], cal=9)],
    # 18
    [D("ĐÍNH CHÍNH HAY IM LẶNG?", "GIỮ CÂU TRẢ LỜI NHÉ")],
    # 19
    [SC_(102, 21, 10, "102 NGƯỜI • 21 LỚP", "1/10 NGÔI TRƯỜNG")],
    # 20
    [SC_(234, 25, 14, "234 NGƯỜI • 25/25 LỚP")],
    # 21
    [SC_(131, 21, 11, "131"), SC_(195, 24, 13, "195", "THÊM KHOẢNG 30 NGƯỜI MỖI NGÀY"), SC_(279, 25, 15, "279"), SC_(448, 25, 20, "448", "MỖI NƠI KỂ MỘT KIỂU", 0.266)],
    # 22
    [B("69 NGƯỜI", "CÙNG NGỨA MIỆNG – NGÀY 16")],
    # 23
    [SC_(504, 25, 22, "504/1.000", "QUÁ NỬA TRƯỜNG")],
    # 24
    [B("19 LẦN", "TRUYỀN TAY ĐẾN NGƯỜI XA NHẤT")],
    # 25
    [D("ĐÁNG SỢ NHẤT", "LÀ HỌ BIẾT CÁI GÌ", col=RED)],
    # 26
    [B("123", "PHIÊN BẢN CỦA CÙNG 1 BÍ MẬT")],
    # 27
    [SC_(630, 25, 37, "22% NGHE ĐÚNG", "78% NGHE BẢN ĐÃ BỊ THÊM THẮT", 0.224)],
    # 28
    [D("KHÔNG AI CỐ Ý NÓI DỐI", "CÁI SAI NHỎ CỘNG DỒN LẠI")],
    # 29
    [S(prop(lambda c: crowd(c, 200, 1080, 520, 680, 10, 64, random.Random(12), "GZ", "flat", 0.0)), [T("BÍ MẬT NGUỘI DẦN", 640, 100, 56, BLUE)])],
    # 30
    [SC_(630, 25, 37, "630 BIẾT • 370 KHÔNG"), ],
    # 31
    [D("CHỈ LÀ MỘT LẦN CHẠY", w=0.7)],
    # 32
    [D("CHẠY LẠI 60 LẦN", "CÙNG TRƯỜNG • CÙNG LUẬT")],
    # 33
    [B("27/60", "LẦN BÍ MẬT DỪNG Ở VY"), B("+7", "LẦN LAN CHƯA TỚI 100 NGƯỜI")],
    # 34
    [S(prop(lambda c: one(c, "GZ", 640, 680, 140, "smile", VY)), [T("TẤT CẢ NẰM Ở NGƯỜI ĐẦU TIÊN", 640, 100, 48, GOLD)])],
    # 35
    [B("26/60", "LẦN LAN TỚI ÍT NHẤT 100 NGƯỜI"), B("622", "NGƯỜI BIẾT (TRUNG VỊ)")],
    # 36
    [B("21/60", "LẦN BÍ MẬT QUAY LẠI TAI BẠN")],
    # 37
    [B("40/60", "NẾU KỂ CHO 2 NGƯỜI"), B("51/60", "NẾU KỂ CHO 3 NGƯỜI")],
    # 38
    [B("23 vs 26", "KỂ CHO BẠN LỚP KHÁC vs CÙNG LỚP"), D("KỂ CHO BAO NHIÊU NGƯỜI", "MỚI LÀ ĐIỀU QUAN TRỌNG")],
    # 39
    [D("THAY ĐỔI 1 CON SỐ", "TỈ LỆ NGƯỜI GIỮ KÍN")],
    # 40
    [B("934", "NGƯỜI BIẾT NẾU KHÔNG AI GIỮ KÍN")],
    # 41
    [B("41/60", "2/10 GIỮ KÍN → LAN NỬA TRƯỜNG")],
    # 42
    [B("24/60", "4/10 GIỮ KÍN")],
    # 43
    [B("0/60", "5/10 GIỮ KÍN → KHÔNG LẦN NÀO LAN NỬA TRƯỜNG")],
    # 44
    [B("0/60", "NGỨA MIỆNG 1 NGÀY → KHÔNG LẦN NÀO TỚI 100")],
    # 45
    [D("ĐIỂM TỚI HẠN", "NHỎ THAY ĐỔI, LỚN KHÁC BIỆT", col=GOLD)],
    # 46
    [B("~2", "LẦN KỂ TIẾP MỖI NGƯỜI (LUẬT CHÍNH)"), D("DƯỚI 1 NGƯỜI MỚI", "BÍ MẬT TẮT DẦN")],
    # 47
    [B("102", "NGƯỜI BIẾT SAU 10 NGÀY"), B("22%", "NGHE ĐÚNG SỰ THẬT"), B("0/60", "NẾU MỘT NỬA GIỮ KÍN")],
    # 48
    [D("MÔ PHỎNG GIẢ ĐỊNH", "GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI")],
    # 49
    [S(prop(lambda c: whisper(c)), [T("NGƯỜI ĐẦU TIÊN BẠN KỂ", 640, 100, 52, GOLD)]), D("KHÔNG KỂ LẠI", "LÀ GIÚP NÓ DỪNG LẠI")],
    # 50
    [S(prop(lambda c: one(c, "GZ", 640, 680, 150, "smile", YOU)), [T("ĐÍNH CHÍNH HAY IM LẶNG?", 640, 100, 52, GOLD), T("BÌNH LUẬN NGAY", 640, 210, 44, RED, WHITE, 3)])],
]
assert len(SHOTS) == 51, len(SHOTS)

ANCH = {0: [None, "và dặn"], 1: [None, "Hai tuần"], 2: [None, "Chuyện đó"], 3: [None, "Hôm nay"], 4: [None, "Mỗi người có"],
        5: [None, "Trong thí nghiệm"], 7: [None, "Ông bà"], 8: [None, "Bạn tin"], 10: [None, "Ngày thứ hai"], 12: [None, "Hãy để ý"],
        14: [None, "Ngày thứ sáu", "Ngày thứ bảy"], 15: [None, "Lúc này"], 16: [None, "Có người"], 17: [None, "Và nó"],
        21: [None, "Ngày 13", "Ngày 15", "Ngày 20"], 33: [None, "Thêm 7"], 35: [None, "Và trong"], 37: [None, "Nếu kể cho 3"],
        38: [None, "Điều quan trọng"], 46: [None, "Khi một nửa"], 47: [None, "Hai:", "Ba:"], 49: [None, "Và mỗi lần"]}
for g in SHOTS:
    for sh in g:
        sh['tags'] = [t for t in sh['tags'] if t['text']]
        if sh['cal'] is not None:
            for t in sh['tags']:
                if t['x'] > 800 and t['y'] < 300:
                    t['x'] = 830
for k, v in ANCH.items():
    assert len(v) == len(SHOTS[k]), k
