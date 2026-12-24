"""Danh sách cảnh cho tập 4 (người hướng nội vs người hướng ngoại), khớp 50 câu lời đọc.
Một cảnh = (hàm vẽ nền cairo, danh sách nhãn, năm trên thẻ lịch, số lớn)."""
import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "render"))
from art import *
from props import *
import props

BLUE = (80, 200, 240); ORANGE = (250, 140, 60); YELLOW = (255, 205, 60); RED = (235, 80, 80)
GREEN = (110, 210, 110); WHITE = (255, 255, 255); PURPLE = (170, 140, 240); PINK = (255, 110, 170)
HNC, HGC = (120, 160, 235), (255, 160, 60)      # màu nhãn: hướng nội (bờ tây), hướng ngoại (bờ đông)
props.COLW, props.COLE = (0.40, 0.55, 0.90), (1.0, 0.60, 0.20)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85)


def T(text, x, y, size=46, bg=YELLOW, fg=(40, 30, 30), angle=-3):
    return dict(text=text, x=x, y=y, size=size, bg=bg, fg=fg, angle=angle)


def skyf(c, skyk):
    if skyk == "day": sky(c); sun(c, 1120, 110, 50); cloud(c, 160, 110, 30)
    elif skyk == "sunset": sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65)); sun(c, 1120, 120, 55)
    elif skyk == "storm": sky(c, (0.40, 0.44, 0.50), (0.58, 0.62, 0.66))
    elif skyk == "dry": sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72)); sun(c, 1100, 120, 70)
    elif skyk == "night": sky(c, (0.10, 0.14, 0.30), (0.22, 0.26, 0.45))


def beach_crowd(kind="HN", mood="smile", skyk="day", n=50, seed=1):
    def f(c):
        skyf(c, skyk)
        sea(c, 380); beach(c, 470)
        palm(c, 90, 500, 230, -0.15); palm(c, 1190, 520, 260, 0.12)
        crowd(c, 170, 1110, 470, 640, n, 62, random.Random(seed), kind, mood, 0.0)
    return f


def village(kind="HN", mood="smile", skyk="sunset", n=30, seed=5, store=None, party=False):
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
        if nl: crowd(c, 60, 580, 490, 640, nl, 58, random.Random(11), "HN", moodl)
        if nr: crowd(c, 700, 1220, 490, 640, nr, 58, random.Random(12), "HG", moodr)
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


def duo(c, x=640, y=640, kinds=("HN", "HG"), mood="smile", s=110, gap=110, seeds=(21, 22)):
    person(c, x - gap, y, s, random.Random(seeds[0]), kinds[0], mood, None)
    person(c, x + gap, y, s, random.Random(seeds[1]), kinds[1], mood, None)


def one(c, kind, x=640, y=660, s=130, mood="smile", seed=40):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def party(c):
    feast(c, 640, 560, 1.0)
    for i, x in enumerate((250, 400, 880, 1030)):
        person(c, x, 690, 95, random.Random(70 + i), "HG", "smile", None)


def family(c, kind, n, seed, x0=200, x1=1080):
    """Hàng con cháu: n người nhỏ."""
    rnd = random.Random(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        person(c, x, 610 - (i % 2) * 25, 72, rnd, kind, "smile", None)


LANG, RON, NANG = 5, 177, 31   # seed vẽ cố định cho nhân vật


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)




def loners(c, n=6, seed=3):
    """Người hướng nội: đứng rải rác, mỗi người một chỗ, có sách."""
    rnd = random.Random(seed)
    for i in range(n):
        x = 160 + i * (960 / max(1, n - 1)); y = 600 + (i % 2) * 40
        person(c, x, y, 78, rnd, "HN", "smile", None)
    book(c, 640, 330, 1.2)


def party_hg(c, n=12, seed=8):
    """Người hướng ngoại tụ tập quanh đống lửa."""
    campfire(c, 640, 560, 0.9)
    crowd(c, 250, 1030, 520, 660, n, 64, random.Random(seed), "HG", "smile", 0.0)


def epi_split(nl, nr, tl, tr, cal):
    return S(split(nl, nr, "sad", "sad", "storm"), [T(tl, 330, 110, 54, HNC), T(tr, 960, 110, 54, HGC)], cal=cal)


def graves(c, n, x0=260, x1=1020):
    for i in range(n):
        grave(c, x0 + (x1 - x0) * i / max(1, n - 1), 560 + (i % 2) * 40, 0.9)


SHOTS = [
    # 0 mở đầu
    [S(beach_crowd("HN", seed=1), [T("100 NGƯỜI HƯỚNG NỘI", 640, 95, 58, HNC), T("BỜ TÂY", 1040, 230, 36, WHITE, angle=4)]),
     S(beach_crowd("HG", seed=2), [T("100 NGƯỜI HƯỚNG NGOẠI", 640, 95, 58, HGC), T("BỜ ĐÔNG", 1040, 230, 36, WHITE, angle=4)]),
     S(prop(lambda c: (one(c, "HN", 330, 660, 120, "smile", 7), party_hg(c, 6, 9))), [T("MỘT MÌNH", 330, 150, 50, HNC), T("HAY TỤ TẬP?", 930, 150, 50, HGC, angle=3)])],
    # 1
    [S(split(20, 26, "flat", "smile"), [T("178", 330, 110, 64, HNC), T("205", 960, 110, 64, HGC)], cal=30)],
    # 2
    [S(prop(lambda c: virus(c, 640, 300, 1.3), "storm"), [T("4 TRẬN DỊCH", 640, 90, 60, RED, WHITE)]),
     S(plain(CREAM), [], big=("53%", "DÒNG MÁU HƯỚNG NỘI NĂM 58"), w=1.2),
     S(plain(DARK), [T("CHUYỆN GÌ ĐÃ XẢY RA?", 640, 360, 60, YELLOW)], w=0.8)],
    # 3 luật chơi
    [S(plain(CREAM), [T("LUẬT CHƠI", 640, 340, 80, YELLOW)], w=0.6),
     S(split(24, 24), [T("18–40 TUỔI", 330, 110, 50, HNC), T("18–40 TUỔI", 960, 110, 50, HGC)], w=1.0),
     S(prop(lambda c: (net(c, 330, 330, 0.8), fish(c, 640, 330, 1.2), palm(c, 950, 520, 220))), [T("1 NGƯỜI = 1 SUẤT / NĂM", 640, 90, 50, YELLOW)], w=1.2)],
    # 4
    [S(prop(party_hg), [T("THÍCH GẶP GỠ", 640, 90, 54, HGC)]),
     S(prop(lambda c: (palm(c, 640, 560, 300), duo(c, gap=330, s=110, mood="smile"))), [T("GHÉP ĐÔI NHANH • HAY THÁM HIỂM", 640, 90, 44, HGC)])],
    # 5
    [S(prop(loners), [T("ÍT TỤ TẬP", 640, 90, 54, HNC)]),
     S(prop(lambda c: (one(c, "HN", 480, 660, 125, "smile", 12), net(c, 820, 360, 0.9))), [T("PHÁT MINH NHANH HƠN", 640, 90, 52, HNC)])],
    # 6
    [S(prop(lambda c: (party_hg(c), virus(c, 640, 250, 0.9)), "storm"), [T("ĐÔNG NGƯỜI = DỊCH LÂY NHANH", 640, 90, 46, RED, WHITE)]),
     S(plain(CREAM), [], big=("x2,5", "HƯỚNG NGOẠI BỊ DỊCH NẶNG HƠN"))],
    # 7
    [S(prop(lambda c: (storm_cloud(c, 330, 220, 0.8), virus(c, 900, 300, 1.0)), "storm"), [T("THIÊN TAI NGẪU NHIÊN", 640, 90, 50, WHITE)]),
     S(plain(DARK), [T("KẾT QUẢ MÔ PHỎNG", 640, 320, 60, YELLOW), T("KHÔNG VIẾT SẴN", 640, 430, 46, WHITE, angle=3)])],
    # 8 nhân vật
    [S(prop(lambda c: (one(c, "HN", 400, 660, 135, "smile", LANG), book(c, 620, 470, 0.8))), [T("LẶNG, 21 TUỔI", 400, 100, 50, HNC)]),
     S(prop(lambda c: one(c, "HG", 860, 660, 135, "smile", RON)), [T("RỘN, 26 TUỔI", 860, 100, 50, HGC)]),
     S(plain(DARK), [T("NHỚ 2 CÁI TÊN NÀY", 640, 360, 62, YELLOW)], w=0.6)],
    # 9
    [S(prop(lambda c: (duo(c, 330, 640, ("HN", "HN"), s=95, gap=80, seeds=(30, 31)), duo(c, 950, 640, ("HG", "HG"), s=95, gap=80, seeds=(32, 33)), heart(c, 330, 330, 1.0), heart(c, 950, 330, 1.0))),
       [T("48/50 CÓ ĐÔI", 330, 110, 50, HNC), T("50/50 CÓ ĐÔI", 960, 110, 50, HGC)], cal=1)],
    # 10
    [S(prop(lambda c: (baby(c, 470, 600, 1.5), baby(c, 810, 600, 1.5))), [T("EM BÉ ĐẦU TIÊN", 640, 90, 54, YELLOW)], cal=1),
     S(prop(lambda c: one(c, "HG", 640, 660, 130, "smile", NANG)), [T("NẮNG: 66 TUỔI", 640, 90, 50, HGC), T("10 NGƯỜI CON", 640, 200, 44, WHITE, angle=3)]),
     S(prop(lambda c: grave(c, 640, 560, 1.2), "night"), [T("BÉ ĐẦU TIÊN BỜ TÂY", 640, 90, 46, HNC), T("SỐNG 3 NĂM", 640, 200, 44, WHITE, angle=3)], cal=4)],
    # 11
    [S(prop(lambda c: net(c, 640, 330, 1.2)), [T("BẪY CÁ: BỜ TÂY", 640, 90, 52, HNC)], cal=6),
     S(prop(lambda c: net(c, 640, 330, 1.2)), [T("BỜ ĐÔNG: NĂM 9", 640, 90, 52, HGC)], cal=9)],
    # 12
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("BÃO LỚN", 640, 470, 58, WHITE)], cal=10),
     S(prop(lambda c: rack(c, 640, 560)), [T("PHƠI KHÔ, XÔNG KHÓI", 640, 90, 52, HNC)], cal=10),
     S(plain(CREAM), [], big=("+7 NĂM", "BỜ ĐÔNG MỚI LÀM ĐƯỢC"))],
    # 13
    [S(prop(lambda c: (palm(c, 640, 560, 300), duo(c, gap=330, s=110, mood="flat"))), [T("CHẠM MẶT LẦN ĐẦU", 640, 90, 52, YELLOW)], cal=11),
     S(prop(lambda c: (pot(c, 640, 560), leaf(c, 420, 380, 1.4), leaf(c, 860, 380, 1.4))), [T("THẢO DƯỢC • ĐUN SÔI NƯỚC", 640, 90, 48, HNC)], cal=13)],
    # 14
    [S(prop(lambda c: (loners(c, 4, 5))), [T("PHÁT MINH ≠ EM BÉ", 640, 90, 54, YELLOW)]),
     S(prop(lambda c: (baby(c, 380, 600, 1.4), baby(c, 900, 600, 1.4))), [T("161 BÉ", 380, 110, 60, HNC), T("179 BÉ", 900, 110, 60, HGC)])],
    # 15
    [S(split(20, 24), [T("151", 330, 110, 64, HNC), T("169", 960, 110, 64, HGC)], cal=20),
     S(split(20, 26, "flat", "smile"), [T("178", 330, 110, 64, HNC), T("205", 960, 110, 64, HGC)], cal=30),
     S(plain(DARK), [T("HƯỚNG NGOẠI ĐANG THẮNG", 640, 360, 58, HGC)])],
    # 16
    [S(prop(lambda c: pot(c, 640, 560)), [T("ĐỒ GỐM: BỜ TÂY", 640, 90, 54, HNC)], cal=23),
     S(prop(lambda c: (pot(c, 640, 560), duo(c, gap=300, s=100))), [T("BỜ ĐÔNG HỌC NGAY", 640, 90, 54, HGC)], cal=23)],
    # 17
    [S(prop(lambda c: (duo(c, gap=95, s=120, seeds=(60, 61)), heart(c, 640, 330, 1.3))), [T("ĐÁM CƯỚI GIỮA HAI LÀNG", 640, 90, 50, PURPLE, WHITE)], cal=30),
     S(prop(lambda c: grave(c, 640, 560, 1.1), "night"), [T("EM BÉ LAI ĐẦU TIÊN", 640, 90, 48, PURPLE, WHITE), T("SỐNG 4 NĂM", 640, 200, 44, WHITE, angle=3)], cal=35)],
    # 18
    [S(prop(lambda c: grave(c, 640, 560, 1.2), "night"), [T("NGƯỜI CHA: MẤT NĂM 34", 640, 90, 48, HGC)], cal=34),
     S(prop(lambda c: clash(c, 640, 520), "storm"), [T("NGƯỜI MẸ: NĂM 45", 640, 90, 50, HNC)], cal=45)],
    # 19
    [S(prop(lambda c: virus(c, 640, 300, 1.3), "storm"), [T("DỊCH BỆNH", 640, 90, 60, RED, WHITE)], cal=32),
     epi_split(18, 24, "-10 / 186", "-37 / 209", 32)],
    # 20
    [S(plain(DARK), [T("LỢI THẾ 30 NĂM BIẾN MẤT", 640, 360, 56, YELLOW)], w=0.8),
     S(split(24, 20), [T("199", 330, 110, 64, HNC), T("187", 960, 110, 64, HGC)], cal=33)],
    # 21
    [S(prop(party_hg), [T("TỤ TẬP → ĐÔNG NGƯỜI", 640, 90, 52, HGC)]),
     S(prop(lambda c: (party_hg(c), virus(c, 400, 260, 0.8), virus(c, 880, 240, 0.7)), "storm"), [T("TỤ TẬP → DỊCH LAN NHANH", 640, 90, 48, RED, WHITE)])],
    # 22
    [S(prop(lambda c: field(c, 430)), [T("KHOAI MÔN VÀ KÊ", 640, 90, 52, GREEN)], cal=36),
     S(prop(lambda c: (field(c, 430), duo(c, gap=300, s=100))), [T("BỜ ĐÔNG HỌC THEO", 640, 90, 52, HGC)], cal=36)],
    # 23
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("2 CƠN BÃO LIÊN TIẾP", 640, 470, 52, WHITE)], cal=40),
     S(split(22, 22), [T("186", 330, 110, 64, HNC), T("191", 960, 110, 64, HGC)], cal=40)],
    # 24
    [S(plain(DARK), [T("NĂM TỒI TỆ NHẤT", 640, 360, 64, RED, WHITE)], w=0.6),
     S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("HẠN HÁN", 640, 90, 60, RED, WHITE)], cal=45),
     S(split(18, 18, "sad", "sad", "dry"), [T("ĐỦ 60%", 330, 110, 58, HNC), T("ĐỦ 66%", 960, 110, 58, HGC)], cal=45)],
    # 25
    [epi_split(18, 18, "-28", "-41", 45)],
    # 26
    [S(prop(lambda c: clash(c, 640, 520), "storm"), [T("TÂY MẤT 8 • ĐÔNG MẤT 11", 640, 90, 50, RED, WHITE)], cal=45)],
    # 27
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("RỘN QUA ĐỜI, 71 TUỔI", 640, 90, 50, HGC)], cal=45),
     S(prop(lambda c: family(c, "HG", 9, RON)), [T("9 CON • 16 CHÁU", 640, 100, 54, HGC)], cal=45)],
    # 28
    [S(split(22, 16, "flat", "sad"), [T("157", 330, 110, 64, HNC), T("126", 960, 110, 64, HGC)], cal=45),
     S(plain(CREAM), [], big=("174 → 126", "LÀNG HƯỚNG NGOẠI, NĂM 44 → 45"))],
    # 29
    [epi_split(18, 16, "-8", "-15", 49),
     epi_split(20, 18, "-10", "-20", 56)],
    # 30
    [S(plain(CREAM), [], big=("56 vs 113", "MẤT TRONG 4 NĂM CÓ DỊCH: NỘI vs NGOẠI"), w=1.2)],
    # 31
    [S(mapf(58), [T("HỢP NHẤT", 640, 80, 60, GREEN)], cal=58),
     S(plain(CREAM), [], big=("53%", "DÒNG MÁU HƯỚNG NỘI • 358 NGƯỜI"))],
    # 32 Lặng
    [S(plain(DARK), [T("CÒN LẶNG?", 640, 360, 62, YELLOW)], w=0.5),
     S(prop(lambda c: family(c, "HN", 8, LANG)), [T("LẶNG: 86 TUỔI", 640, 90, 54, HNC), T("8 CON • 22 CHÁU", 640, 200, 46, WHITE, angle=3)])],
    # 33
    [S(plain(CREAM), [], big=("238 vs 224", "SỐ CON: 100 HƯỚNG NGOẠI vs 100 HƯỚNG NỘI")),
     S(prop(lambda c: graves(c, 5), "night"), [T("SINH NHIỀU HƠN, MẤT NHIỀU HƠN", 640, 90, 46, HGC)])],
    # 34
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("NGƯỜI HƯỚNG NGOẠI ĐỔ BỘ CUỐI CÙNG", 640, 90, 42, HGC)], cal=62),
     S(prop(lambda c: (one(c, "HN", 640, 660, 130, "smile", LANG))), [T("LẶNG: NGƯỜI CUỐI CÙNG", 640, 90, 50, HNC), T("TRONG 200 NGƯỜI ĐỔ BỘ", 640, 200, 42, WHITE, angle=3)], cal=65)],
    # 35
    [S(prop(lambda c: family(c, "HG", 10, NANG)), [T("NẮNG: 30 CHÁU", 640, 90, 54, HGC)], cal=67),
     S(prop(lambda c: duo(c, s=120, gap=180, seeds=(LANG, NANG))), [T("CHUNG MỘT LÀNG", 640, 100, 56, PURPLE, WHITE)])],
    # 36
    [S(prop(lambda c: virus(c, 640, 300, 1.3), "storm"), [T("NĂM 67–95: THÊM 6 TRẬN DỊCH", 640, 90, 46, RED, WHITE)]),
     S(mapf(95), [T("NĂM 95: MẤT 75/722", 640, 80, 54, RED, WHITE)], cal=95)],
    # 37
    [S(prop(lambda c: board(c, 640, 330)), [T("CHỮ VIẾT", 640, 90, 56, YELLOW)], cal=86),
     S(prop(lambda c: terraces(c, 640, 600), "day", False), [T("THỦY LỢI", 640, 90, 56, BLUE)], cal=105),
     S(mapf(109), [T("1.000 NGƯỜI", 640, 80, 56, YELLOW)], cal=109)],
    # 38
    [S(mapf(131), [T("2.000 NGƯỜI", 640, 80, 56, YELLOW)], cal=131),
     S(mapf(145), [T("ĐỈNH: 2.620 NGƯỜI", 640, 80, 54, RED, WHITE)], cal=145),
     S(prop(lambda c: school(c, 640, 560)), [T("TRƯỜNG HỌC", 640, 90, 56, GREEN)], cal=160)],
    # 39
    [S(prop(lambda c: (sea(c, 380), boat(c, 640, 520, 1.2, sail=True))), [T("THUYỀN BUỒM", 640, 90, 54, BLUE)], cal=190),
     S(prop(lambda c: (sea(c, 300), boat(c, 400, 500, 0.9, True), boat(c, 850, 560, 1.0, True)), "sunset", False), [T("46 NGƯỜI RỜI ĐẢO", 640, 90, 52, YELLOW)], cal=257),
     S(plain(CREAM), [], big=("7", "ĐOÀN THUYỀN RA ĐI"))],
    # 40
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("55 CƠN BÃO", 300, 470, 44, WHITE), T("25 HẠN HÁN", 640, 545, 44, YELLOW, angle=3), T("29 TRẬN DỊCH", 980, 470, 44, RED, WHITE)]),
     S(mapf(1000), [T("NĂM 1.000: 2.292 NGƯỜI", 640, 80, 50, YELLOW)], cal=1000),
     S(plain(CREAM), [], big=("52%", "DÒNG MÁU HƯỚNG NỘI NĂM 1.000"))],
    # 41 60 lần
    [S(plain(DARK), [T("CHỈ LÀ MỘT LẦN CHẠY", 640, 360, 58, YELLOW)], w=0.6),
     S(plain(DARK), [T("CHẠY THÊM 60 LẦN", 640, 360, 66, YELLOW)]),
     S(plain(CREAM), [], big=("60/60", "LẦN HAI LÀNG HỢP NHẤT"))],
    # 42
    [S(plain(CREAM), [], big=("60/60", "LẦN HƯỚNG NỘI PHÁT MINH NHIỀU HƠN")),
     S(plain(CREAM), [], big=("6 vs 3", "PHÁT MINH TRƯỚC HỢP NHẤT (TRUNG VỊ)"))],
    # 43
    [S(plain(CREAM), [], big=("48/50", "LẦN HƯỚNG NGOẠI MẤT NHIỀU HƠN KHI CÓ DỊCH"))],
    # 44
    [S(plain(DARK), [T("NẾU KHÔNG CÓ DỊCH?", 640, 360, 62, YELLOW)], w=0.6),
     S(plain(CREAM), [], big=("7/10", "LẦN DÒNG MÁU HƯỚNG NGOẠI ĐA SỐ")),
     S(prop(lambda c: virus(c, 640, 300, 1.3), "storm"), [T("DỊCH BỆNH QUYẾT ĐỊNH", 640, 90, 54, RED, WHITE)])],
    # 45
    [S(plain(CREAM), [], big=("19/60", "LẦN HƯỚNG NGOẠI DẪN TRƯỚC Ở NĂM 30"))],
    # 46
    [S(plain(CREAM), [], big=("42/60", "LẦN DÒNG MÁU HƯỚNG NỘI ĐA SỐ")),
     S(plain(CREAM), [], big=("54%", "TRUNG VỊ DÒNG MÁU HƯỚNG NỘI"))],
    # 47
    [S(prop(party_hg), [T("GẶP GỠ: ĐÔNG NHANH", 640, 90, 52, HGC)]),
     S(prop(loners), [T("YÊN TĨNH: MỘT TẤM KHIÊN", 640, 90, 50, HNC)])],
    # 48
    [S(plain(DARK), [T("MÔ PHỎNG GIẢ ĐỊNH", 640, 320, 60, YELLOW), T("ĐIỂM MẠNH NÀO CŨNG CÓ GIÁ", 640, 440, 44, WHITE, angle=3)])],
    # 49
    [S(prop(lambda c: duo(c, s=140, gap=220, kinds=("HN", "HG"), seeds=(LANG, RON))), [T("LẶNG HAY RỘN?", 640, 100, 58, YELLOW), T("BÌNH LUẬN NGAY", 640, 215, 44, RED, WHITE, 3)])],
]
assert len(SHOTS) == 50, len(SHOTS)

ANCH = {0: [None, "100 người hướng ngoại", "Khác nhau"], 2: [None, "Năm 58", "Chuyện gì"], 3: [None, "Cả hai nhóm", "Mỗi người"],
        4: [None, "Họ ghép"], 5: [None, "nhưng có"], 6: [None, "Khi dịch"], 7: [None, "Mọi con số"],
        8: [None, "Ở bờ đông", "Hãy nhớ"], 10: [None, "Bé trai", "Còn bé"], 11: [None, "Người hướng ngoại"],
        12: [None, "Cùng năm", "Người hướng ngoại chậm"], 13: [None, "Năm 13"], 14: [None, "Trong 30"],
        15: [None, "Đến năm 30", "Nếu câu"], 16: [None, "Lần này"], 17: [None, "Năm 31"], 18: [None, "Người mẹ"],
        19: [None, "Trong năm"], 20: [None, "Năm 33"], 21: [None, "Và cũng"], 22: [None, "Người hướng ngoại"],
        23: [None, "Năm 40,"], 24: [None, "Hạn hán", "Cả hai"], 27: [None, "Chàng trai"], 28: [None, "Chỉ một năm"],
        29: [None, "Năm 56"], 31: [None, "Lúc đó"], 32: [None, "Cô gái"], 33: [None, "Người hướng ngoại sinh"],
        34: [None, "Lặng còn"], 35: [None, "Con cháu"], 36: [None, "Riêng năm"], 37: [None, "Năm 105", "Năm 109"],
        38: [None, "và năm 145", "Năm 160"], 39: [None, "Năm 257", "Tổng cộng"], 40: [None, "Năm 1.000", "và 52%"],
        41: [None, "Tôi chạy thêm", "Không lần nào"], 42: [None, "Trung vị"], 44: [None, "Trong 10 lần", "Vậy kẻ"],
        46: [None, "trung vị"], 47: [None, "Nhưng trên"]}
# nhãn bên phải ở trên cùng không được đè thẻ lịch (góc phải trên)
for g in SHOTS:
    for sh in g:
        if sh['cal']:
            for t in sh['tags']:
                if t['x'] > 800 and t['y'] < 300:
                    t['x'] = 830
for k, v in ANCH.items():
    assert len(v) == len(SHOTS[k]), k
