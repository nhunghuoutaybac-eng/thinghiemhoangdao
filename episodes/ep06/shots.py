"""Danh sách cảnh cho tập mẫu "Sẽ ra sao nếu bạn…" (100 người cuối cùng), khớp 50 câu lời đọc.
Một cảnh = (hàm vẽ nền cairo, danh sách nhãn, năm trên thẻ lịch, số lớn)."""
import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "render"))
from art import *
from props import *
import props

BLUE = (80, 200, 240); ORANGE = (250, 140, 60); YELLOW = (255, 205, 60); RED = (235, 80, 80)
GREEN = (110, 210, 110); WHITE = (255, 255, 255); PURPLE = (170, 140, 240); PINK = (255, 110, 170)
NDC, VPC = (255, 205, 60), (110, 170, 245)      # màu nhãn: trại tây (của bạn), trại đông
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


def beach_crowd(kind="HD", mood="smile", skyk="day", n=50, seed=1):
    def f(c):
        skyf(c, skyk)
        sea(c, 380); beach(c, 470)
        palm(c, 90, 500, 230, -0.15); palm(c, 1190, 520, 260, 0.12)
        crowd(c, 170, 1110, 470, 640, n, 62, random.Random(seed), kind, mood, 0.0)
    return f


def village(kind="HD", mood="smile", skyk="sunset", n=30, seed=5, store=None, party=False):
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
        if nl: crowd(c, 60, 580, 490, 640, nl, 58, random.Random(11), "HD", moodl)
        if nr: crowd(c, 700, 1220, 490, 640, nr, 58, random.Random(12), "HD", moodr)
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


def duo(c, x=640, y=640, kinds=("HD", "HD"), mood="smile", s=110, gap=110, seeds=(21, 22)):
    person(c, x - gap, y, s, random.Random(seeds[0]), kinds[0], mood, None)
    person(c, x + gap, y, s, random.Random(seeds[1]), kinds[1], mood, None)


def one(c, kind, x=640, y=660, s=130, mood="smile", seed=40):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def party(c):
    feast(c, 640, 560, 1.0)
    for i, x in enumerate((250, 400, 880, 1030)):
        person(c, x, 690, 95, random.Random(70 + i), "HD", "smile", None)


def family(c, kind, n, seed, x0=200, x1=1080):
    """Hàng con cháu: n người nhỏ."""
    rnd = random.Random(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        person(c, x, 610 - (i % 2) * 25, 72, rnd, kind, "smile", None)


YOU, MAM = 7, 33   # seed vẽ cố định: "bạn" và Mầm


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)




def thinkers(c, n=6, seed=3):
    """Dân văn phòng: ngồi nghĩ, có sách."""
    rnd = random.Random(seed)
    for i in range(n):
        x = 160 + i * (960 / max(1, n - 1)); y = 600 + (i % 2) * 40
        person(c, x, y, 78, rnd, "HD", "smile", None)
    book(c, 640, 330, 1.2)


def farmers(c, n=8, seed=8):
    """Nông dân bên ruộng."""
    field(c, 430)
    crowd(c, 200, 1080, 560, 680, n, 64, random.Random(seed), "HD", "smile", 0.0)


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


def lineage(n, k, label_year=None):
    """Lưới 100 người nhỏ; số người phát sáng vàng = tỉ lệ k/n (ít nhất 1 nếu k>0) = con cháu của 'bạn'."""
    def f(c):
        c.set_source_rgb(0.16, 0.20, 0.30); c.paint()
        tot = 100
        hl = 0 if k == 0 else max(1, round(tot * k / n))
        rnd = random.Random(5)
        idx = list(range(tot)); random.Random(11).shuffle(idx)
        lit = set(idx[:hl])
        for i in range(tot):
            r_, col = divmod(i, 20)
            x = 110 + col * 55; y = 300 + r_ * 85
            if i in lit:
                c.set_source_rgba(1.0, 0.80, 0.15, 0.85); c.arc(x, y - 30, 26, 0, 6.2832); c.fill()
            person(c, x, y, 30, rnd, "HD", "smile", None)
    return f


def you_mark(c, x=640, y=680, s=150, mood="smile"):
    person(c, x, y, s, random.Random(YOU), "HD", mood, None)
    c.set_source_rgb(1.0, 0.80, 0.15); c.set_line_width(8)
    c.arc(x, y - s * 1.55, s * 0.95, 0, 6.2832); c.stroke()


def L(n, k, cal=None, big_text=None, sub=None):
    tg = [T(big_text or f"{k:,}/{n:,}".replace(",", "."), 640, 110, 60, GOLD)]
    if sub:
        tg.append(T(sub, 640, 205, 40, WHITE, angle=3))
    return S(lineage(n, k), tg, cal=cal)


SHOTS = [
    # 0
    [S(beach_crowd("HD", seed=1, n=60), [T("100 NGƯỜI CUỐI CÙNG", 640, 95, 58, YELLOW), T("TRÊN TRÁI ĐẤT", 1000, 210, 40, WHITE, angle=4)]),
     S(prop(lambda c: you_mark(c)), [T("BẠN", 640, 110, 70, GOLD)])],
    # 1
    [S(prop(lambda c: (you_mark(c, 480, 680, 130), baby(c, 820, 620, 1.4))), [T("1 ĐỨA CON", 640, 100, 58, GOLD)]),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("MẤT NĂM 48 TUỔI", 640, 90, 54, GOLD)]),
     L(122, 1, None, "CHỈ CÒN 1 NGƯỜI", "MANG DÒNG MÁU CỦA BẠN")],
    # 2
    [L(2279, 2279, 311, "2.279/2.279", "ĐỀU LÀ CON CHÁU BẠN"),
     D("CHUYỆN GÌ ĐÃ XẢY RA?", w=0.7)],
    # 3
    [D("MÔ PHỎNG 1.000 NĂM", "TỪNG NGƯỜI • TỪNG NĂM")],
    # 4
    [S(split(22, 22), [T("50 • TRẠI TÂY", 330, 110, 52, NDC), T("50 • TRẠI ĐÔNG", 960, 110, 52, VPC), T("CÓ BẠN Ở ĐÂY", 330, 210, 40, WHITE, angle=3)])],
    # 5
    [S(prop(thinkers), [T("BIẾT ĐỌC • BIẾT VIẾT", 640, 90, 52, YELLOW)]),
     S(prop(lambda c: (field(c, 470), one(c, "HD", 640, 680, 120, "flat", 12))), [T("CHƯA TỪNG LÀM RUỘNG", 640, 90, 52, WHITE)])],
    # 6
    [S(prop(lambda c: (net(c, 330, 330, 0.8), fish(c, 640, 330, 1.2), palm(c, 950, 520, 220))), [T("1 NGƯỜI = 1 SUẤT / NĂM", 640, 90, 50, YELLOW)]),
     S(prop(lambda c: (storm_cloud(c, 330, 220, 0.8), virus(c, 900, 300, 1.0)), "storm"), [T("THIÊN TAI NGẪU NHIÊN", 640, 90, 50, WHITE)])],
    # 7
    [S(prop(lambda c: you_mark(c)), [T("BẠN, 22 TUỔI", 640, 100, 60, GOLD)], cal=1),
     D("1.000 NĂM SAU", "CÒN LẠI GÌ CỦA BẠN?", col=GOLD)],
    # 8
    [S(prop(lambda c: (you_mark(c, 520, 680, 120), one(c, "HD", 800, 680, 120, "smile", 18), heart(c, 660, 330, 1.2))), [T("NGƯỜI BẠN ĐỜI", 640, 90, 54, PINK, WHITE)], cal=1),
     S(prop(lambda c: (baby(c, 470, 600, 1.5), baby(c, 810, 600, 1.5))), [T("EM BÉ ĐẦU TIÊN", 640, 90, 54, YELLOW)], cal=1)],
    # 9
    [S(prop(lambda c: baby(c, 640, 600, 1.9)), [T("MẦM", 640, 100, 64, GOLD)], cal=5),
     S(prop(lambda c: (you_mark(c, 480, 680, 130), baby(c, 820, 620, 1.4))), [T("ĐỨA CON DUY NHẤT", 640, 100, 54, GOLD)], cal=5)],
    # 10
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("BÃO LỚN", 640, 470, 58, WHITE)], cal=9),
     S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("LẠI BÃO", 640, 470, 58, WHITE)], cal=15),
     S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("HẠN HÁN", 640, 90, 60, RED, WHITE)], cal=17),
     S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("BÃO NỮA", 640, 470, 58, WHITE)], cal=19)],
    # 11
    [S(prop(lambda c: net(c, 640, 330, 1.2)), [T("BẪY CÁ, LƯỚI ĐAN", 640, 90, 52, YELLOW)], cal=10),
     S(prop(lambda c: rack(c, 640, 560)), [T("PHƠI KHÔ, XÔNG KHÓI", 640, 90, 52, YELLOW)], cal=19),
     D("10 NĂM", "MỚI ĐAN ĐƯỢC MỘT TẤM LƯỚI")],
    # 12
    [D("BẠN LÀM GÌ TRƯỚC?", "DỰNG NHÀ • TÌM NƯỚC • TÌM ĂN")],
    # 13
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("NGƯỜI BẠN ĐỜI: 53 TUỔI", 640, 90, 50, PINK, WHITE)], cal=20),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("BẠN: 48 TUỔI", 640, 90, 56, GOLD)], cal=26)],
    # 14
    [D("KHOẢNH KHẮC MONG MANH NHẤT", w=0.6),
     L(122, 1, 26, "1/122", "MẦM, 21 TUỔI")],
    # 15
    [D("NẾU MẦM KHÔNG CÓ CON…", "MỌI DẤU VẾT CỦA BẠN BIẾN MẤT", col=RED)],
    # 16
    [S(prop(lambda c: (palm(c, 640, 560, 300), duo(c, gap=330, s=110, mood="flat"))), [T("HAI TRẠI CHẠM MẶT", 640, 90, 52, YELLOW)], cal=26)],
    # 17
    [S(prop(lambda c: (one(c, "HD", 640, 680, 140, "flat", MAM))), [T("TẤT CẢ TRÔNG VÀO MẦM", 640, 100, 52, GOLD)])],
    # 18
    [S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("HẠN HÁN", 640, 90, 60, RED, WHITE)], cal=30),
     S(split(20, 16, "flat", "sad", "dry"), [T("TRẠI ĐÔNG: ĐỦ 73%", 880, 320, 46, VPC)], cal=30)],
    # 19
    [S(prop(lambda c: clash(c, 640, 520), "storm"), [T("6 LẦN XUNG ĐỘT", 640, 90, 56, RED, WHITE)], cal=45),
     S(split(16, 14, "sad", "sad", "dry"), [T("TRẠI TÂY: ĐỦ 74%", 330, 110, 46, NDC)], cal=39)],
    # 20
    [B("70 → 33", "TRẠI ĐÔNG, NĂM 5 → 40")],
    # 21
    [ssplit(24, 10, "65", "29", 60),
     B("54 vs 55", "HAI TRẠI SAU NĂM ĐẦU TIÊN")],
    # 22
    [S(prop(lambda c: family(c, "HD", 6, MAM)), [T("MẦM: 6 NGƯỜI CON", 640, 100, 54, GOLD)]),
     S(prop(lambda c: graves(c, 3, 400, 880), "night"), [T("3 BÉ MẤT KHI CÒN NHỎ", 640, 90, 50, WHITE)])],
    # 23
    [S(prop(lambda c: family(c, "HD", 3, 77, 380, 900)), [T("3 NGƯỜI LỚN LÊN", 640, 100, 54, GOLD)])],
    # 24
    [L(81, 4, 44, "4/81", "TREO TRÊN SỢI CHỈ")],
    # 25
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("MẦM QUA ĐỜI, 56 TUỔI", 640, 90, 52, GOLD)], cal=61),
     L(91, 5, 61, "5/91", "MANG DÒNG MÁU CỦA BẠN")],
    # 26
    [S(prop(lambda c: pot(c, 640, 560)), [T("ĐỒ GỐM", 640, 90, 56, YELLOW)], cal=58),
     S(prop(lambda c: field(c, 430)), [T("KHOAI MÔN VÀ KÊ", 640, 90, 52, GREEN)], cal=91),
     S(prop(lambda c: (field(c, 430), duo(c, gap=300, s=100))), [T("TRẠI ĐÔNG HỌC THEO", 640, 90, 52, VPC)], cal=101)],
    # 27
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("NGƯỜI ĐỔ BỘ CUỐI CÙNG", 640, 90, 50, WHITE)], cal=104),
     L(200, 29, 104, "29/200", "CON CHÁU CỦA BẠN")],
    # 28
    [S(prop(lambda c: (duo(c, gap=95, s=120, seeds=(60, 61)), heart(c, 640, 330, 1.3))), [T("ĐÁM CƯỚI GIỮA HAI TRẠI", 640, 90, 50, PURPLE, WHITE)], cal=108)],
    # 29
    [S(mapf(139), [T("HỢP NHẤT", 640, 80, 60, GREEN)], cal=139),
     L(463, 141, 139, "141/463", "GẦN MỘT PHẦN BA")],
    # 30
    [S(prop(lambda c: board(c, 640, 330)), [T("CHỮ VIẾT QUAY LẠI", 640, 90, 54, YELLOW)], cal=146),
     D("100 NGƯỜI BIẾT CHỮ", "146 NĂM MỚI CÓ LẠI CHỮ VIẾT")],
    # 31
    [L(1001, 471, 166, "471/1.001"),
     L(2037, 1355, 189, "1.355/2.037")],
    # 32
    [S(mapf(200), [T("ĐỈNH: 2.614 NGƯỜI", 640, 80, 54, RED, WHITE)], cal=200),
     L(2614, 1976, 200, "1.976/2.614", "BA PHẦN TƯ HÒN ĐẢO")],
    # 33
    [S(prop(lambda c: terraces(c, 640, 600), "day", False), [T("THỦY LỢI", 640, 90, 56, BLUE)], cal=161),
     S(prop(lambda c: board(c, 640, 330)), [T("LỊCH MÙA VỤ", 640, 90, 56, YELLOW)], cal=172),
     S(prop(lambda c: [palm(c, 200 + i * 220, 560, 200 + (i % 2) * 40) for i in range(5)]), [T("TRỒNG LẠI RỪNG", 640, 90, 56, GREEN)], cal=194)],
    # 34
    [S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("RỪNG CÒN DƯỚI 15%", 640, 90, 54, RED, WHITE)], cal=204),
     S(village("HD", "sad", "dry", 24, 9), [T("CHỈ ĐỦ 43% LƯƠNG THỰC", 640, 90, 48, RED, WHITE)], cal=206)],
    # 35
    [S(prop(lambda c: clash(c, 640, 520), "storm"), [T("NỘI CHIẾN: 120 NGƯỜI", 640, 90, 52, RED, WHITE)], cal=206)],
    # 36
    [S(prop(lambda c: school(c, 640, 560)), [T("TRƯỜNG HỌC", 640, 90, 56, GREEN)], cal=208),
     S(prop(lambda c: (sea(c, 380), boat(c, 640, 520, 1.2, sail=True))), [T("THUYỀN BUỒM", 640, 90, 54, BLUE)], cal=232),
     S(prop(lambda c: (sea(c, 300), boat(c, 400, 500, 0.9, True), boat(c, 850, 560, 1.0, True)), "sunset", False), [T("54 NGƯỜI RỜI ĐẢO", 640, 90, 52, YELLOW)], cal=258)],
    # 37
    [L(2279, 2279, 311, "2.279/2.279", "KHÔNG SÓT MỘT AI")],
    # 38
    [B("< 1%", "DÒNG MÁU CỦA BẠN TRONG MỖI NGƯỜI")],
    # 39
    [D("2 → 4 → 8 → 16…", "HÀNG NGHÌN TỔ TIÊN")],
    # 40
    [S(mapf(1000), [T("NĂM 1.000: 2.287 NGƯỜI", 640, 80, 50, YELLOW)], cal=1000),
     L(2287, 2287, 1000, "TẤT CẢ", "VẪN LÀ CON CHÁU BẠN")],
    # 41
    [D("CHỈ LÀ MỘT LẦN CHẠY", w=0.6),
     D("CHẠY LẠI 60 LẦN", "BẠN VẪN 22 TUỔI, TRẠI TÂY")],
    # 42
    [B("0/60", "LẦN LOÀI NGƯỜI TUYỆT CHỦNG")],
    # 43
    [B("10/60", "LẦN BẠN KHÔNG CÓ CON"),
     B("11/60", "LẦN DÒNG MÁU TẮT DẦN")],
    # 44
    [S(prop(lambda c: family(c, "HD", 4, 15, 300, 980)), [T("73 TUỔI • 4 NGƯỜI CON", 640, 100, 52, GOLD)]),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("DÒNG MÁU TẮT", 640, 90, 56, RED, WHITE)], cal=49)],
    # 45
    [B("39/60", "LẦN CẢ ĐẢO LÀ CON CHÁU BẠN"),
     B("NĂM 279", "TRUNG VỊ: AI CŨNG LÀ CON CHÁU BẠN")],
    # 46
    [D("TẤT CẢ", "HOẶC KHÔNG MỘT AI", col=GOLD)],
    # 47
    [D("SỐ CON", "KHÔNG QUYẾT ĐỊNH TẤT CẢ"),
     L(122, 1, None, "1 ĐỨA CON", "VẪN PHỦ KÍN CẢ ĐẢO"),
     D("VÀI CHỤC NĂM ĐẦU", "LÀ TẤT CẢ", col=GOLD)],
    # 48
    [D("MÔ PHỎNG GIẢ ĐỊNH", "GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI")],
    # 49
    [S(prop(lambda c: you_mark(c)), [T("BẠN LÀM GÌ ĐẦU TIÊN?", 640, 100, 54, GOLD), T("BÌNH LUẬN NGAY", 640, 210, 44, RED, WHITE, 3)])],
]
assert len(SHOTS) == 50, len(SHOTS)

ANCH = {0: [None, "và bạn là"], 1: [None, "Bạn mất", "Có lúc"], 2: [None, "Chuyện đó"], 5: [None, "nhưng chưa ai"],
        6: [None, "Bão, hạn hán"], 7: [None, "Và câu hỏi"], 8: [None, "Cũng năm đó"], 9: [None, "Bạn chưa biết"],
        10: [None, "Năm 15", "Năm 17", "Năm 19"], 11: [None, "Năm 19", "Hãy nghĩ"], 13: [None, "Năm 26"],
        14: [None, "Cuối năm 26"], 18: [None, "Trại phía đông"], 19: [None, "Năm 39"], 21: [None, "Hai trại xuất phát"],
        22: [None, "Nhưng 3 bé"], 25: [None, "Cả đời"], 26: [None, "Năm 91", "Năm 101"], 27: [None, "Lúc đó"],
        29: [None, "Đảo có 463"], 30: [None, "100 người biết chữ"], 31: [None, "Năm 189"], 32: [None, "Trong số đó"],
        33: [None, "Năm 172", "Năm 194"], 34: [None, "Năm 206"], 36: [None, "Năm 232", "Năm 258"], 40: [None, "Năm 1.000, đảo còn"],
        41: [None, "Tôi chạy lại"], 43: [None, "Ở 11 lần"], 44: [None, "Năm 49"], 45: [None, "Trung vị"],
        47: [None, "Có lần, như", "Điều quyết định"]}
for g in SHOTS:
    for sh in g:
        sh['tags'] = [t for t in sh['tags'] if t['text']]
        if sh['cal']:
            for t in sh['tags']:
                if t['x'] > 800 and t['y'] < 300:
                    t['x'] = 830
for k, v in ANCH.items():
    assert len(v) == len(SHOTS[k]), k
