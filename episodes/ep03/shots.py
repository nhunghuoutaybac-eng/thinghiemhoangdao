"""Danh sách cảnh cho tập 3 (người tiết kiệm vs người tiêu hoang), khớp 48 câu lời đọc.
Một cảnh = (hàm vẽ nền cairo, danh sách nhãn, năm trên thẻ lịch, số lớn)."""
import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "render"))
from art import *
from props import *
import props

BLUE = (80, 200, 240); ORANGE = (250, 140, 60); YELLOW = (255, 205, 60); RED = (235, 80, 80)
GREEN = (110, 210, 110); WHITE = (255, 255, 255); PURPLE = (170, 140, 240); PINK = (255, 110, 170)
TKC, THC = (120, 190, 140), PINK      # màu nhãn: tiết kiệm (bờ tây), tiêu hoang (bờ đông)
props.COLW, props.COLE = (0.40, 0.70, 0.50), (1.0, 0.45, 0.70)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85)


def T(text, x, y, size=46, bg=YELLOW, fg=(40, 30, 30), angle=-3):
    return dict(text=text, x=x, y=y, size=size, bg=bg, fg=fg, angle=angle)


def skyf(c, skyk):
    if skyk == "day": sky(c); sun(c, 1120, 110, 50); cloud(c, 160, 110, 30)
    elif skyk == "sunset": sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65)); sun(c, 1120, 120, 55)
    elif skyk == "storm": sky(c, (0.40, 0.44, 0.50), (0.58, 0.62, 0.66))
    elif skyk == "dry": sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72)); sun(c, 1100, 120, 70)
    elif skyk == "night": sky(c, (0.10, 0.14, 0.30), (0.22, 0.26, 0.45))


def beach_crowd(kind="TK", mood="smile", skyk="day", n=50, seed=1):
    def f(c):
        skyf(c, skyk)
        sea(c, 380); beach(c, 470)
        palm(c, 90, 500, 230, -0.15); palm(c, 1190, 520, 260, 0.12)
        crowd(c, 170, 1110, 470, 640, n, 62, random.Random(seed), kind, mood, 0.0)
    return f


def village(kind="TK", mood="smile", skyk="sunset", n=30, seed=5, store=None, party=False):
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
        if nl: crowd(c, 60, 580, 490, 640, nl, 58, random.Random(11), "TK", moodl)
        if nr: crowd(c, 700, 1220, 490, 640, nr, 58, random.Random(12), "TH", moodr)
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


def duo(c, x=640, y=640, kinds=("TK", "TH"), mood="smile", s=110, gap=110, seeds=(21, 22)):
    person(c, x - gap, y, s, random.Random(seeds[0]), kinds[0], mood, None)
    person(c, x + gap, y, s, random.Random(seeds[1]), kinds[1], mood, None)


def one(c, kind, x=640, y=660, s=130, mood="smile", seed=40):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def party(c):
    feast(c, 640, 560, 1.0)
    for i, x in enumerate((250, 400, 880, 1030)):
        person(c, x, 690, 95, random.Random(70 + i), "TH", "smile", None)


def family(c, kind, n, seed, x0=200, x1=1080):
    """Hàng con cháu: n người nhỏ."""
    rnd = random.Random(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        person(c, x, 610 - (i % 2) * 25, 72, rnd, kind, "smile", None)


CHAT, DANH, PHONG = 4, 89, 177   # seed vẽ cố định cho nhân vật


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)


SHOTS = [
    # 0 mở đầu
    [S(beach_crowd("TK", seed=1), [T("100 NGƯỜI TIẾT KIỆM", 640, 95, 58, TKC), T("BỜ TÂY", 1040, 230, 36, WHITE, angle=4)]),
     S(beach_crowd("TH", seed=2), [T("100 NGƯỜI TIÊU HOANG", 640, 95, 58, THC), T("BỜ ĐÔNG", 1040, 230, 36, WHITE, angle=4)]),
     S(prop(lambda c: (sacks(c, 330, 600, 6, 1.0), feast(c, 930, 600, 0.9))), [T("CẤT ĐI", 330, 150, 52, TKC), T("HAY ĂN LUÔN?", 930, 150, 52, THC, angle=3)])],
    # 1
    [S(stores(1.0, 0.0), [T("KHO ĐẦY", 330, 90, 52, TKC), T("ĐÓI TRƯỚC", 950, 90, 52, RED, WHITE, 3)])],
    # 2
    [S(plain(CREAM), [], big=("713 vs 407", "NĂM 83: TIÊU HOANG vs TIẾT KIỆM"), w=1.4),
     S(plain(DARK), [T("CHUYỆN GÌ ĐÃ XẢY RA?", 640, 360, 60, YELLOW)])],
    # 3 luật chơi
    [S(plain(CREAM), [T("LUẬT CHƠI", 640, 340, 80, YELLOW)], w=0.6),
     S(split(24, 24), [T("18–40 TUỔI", 330, 110, 50, TKC), T("18–40 TUỔI", 960, 110, 50, THC)], w=1.0),
     S(prop(lambda c: (net(c, 330, 330, 0.8), fish(c, 640, 330, 1.2), palm(c, 950, 520, 220))), [T("TAY NGHỀ NHƯ NHAU", 640, 90, 52, YELLOW)], w=1.2)],
    # 4
    [S(prop(lambda c: (one(c, "TK", 640, 660, 130, "smile", 7), fish(c, 900, 360, 1.0))), [T("1 NGƯỜI = 1 SUẤT / NĂM", 640, 90, 50, YELLOW)]),
     S(prop(lambda c: (sacks(c, 330, 600, 3, 1.0), feast(c, 930, 600, 0.9))), [T("CẤT VÀO KHO", 330, 150, 46, TKC), T("ĂN NGAY", 930, 150, 46, THC, angle=3)])],
    # 5
    [S(village("TK", "smile", "day", 16, 8, store=1.0), [T("CẤT GẦN HẾT PHẦN DƯ", 640, 100, 50, TKC)]),
     S(prop(party), [T("CẤT CHƯA TỚI 40%", 640, 90, 50, THC), T("CÒN LẠI: ĂN!", 640, 200, 44, YELLOW, angle=3)])],
    # 6
    [S(prop(lambda c: (one(c, "TH", 500, 660, 130, "smile", 9), baby(c, 760, 640, 1.4), baby(c, 900, 650, 1.2))), [T("ĂN NO → SINH NHIỀU CON", 640, 90, 48, THC), T("TỐI ĐA +40%", 640, 200, 46, YELLOW, angle=3)])],
    # 7
    [S(prop(lambda c: granary(c, 640, 620, 1.1, 1.0)), [T("KHO CHO NĂM MẤT MÙA", 640, 90, 50, TKC)]),
     S(prop(lambda c: granary(c, 640, 620, 1.1, 0.5), "sunset"), [T("MỖI NĂM HỎNG HƠN MỘT NỬA", 640, 90, 46, RED, WHITE)]),
     S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("BÃO: MẤT 70% KHO", 640, 470, 52, WHITE)])],
    # 8
    [S(split(22, 22, "flat", "smile"), [T("DÈ DẶT", 330, 110, 50, TKC), T("DỄ KẾT BẠN", 960, 110, 50, THC)]),
     S(prop(lambda c: (storm_cloud(c, 330, 220, 0.8), virus(c, 900, 300, 1.0)), "storm"), [T("THIÊN TAI NGẪU NHIÊN", 640, 90, 50, WHITE)]),
     S(plain(DARK), [T("KẾT QUẢ MÔ PHỎNG", 640, 320, 60, YELLOW), T("KHÔNG VIẾT SẴN", 640, 430, 46, WHITE, angle=3)])],
    # 9 nhân vật
    [S(prop(lambda c: (one(c, "TK", 420, 660, 120, "smile", CHAT), one(c, "TK", 230, 660, 135, "smile", DANH))), [T("CHẮT, 19 TUỔI", 430, 100, 46, TKC), T("DÀNH, 31 TUỔI", 230, 210, 40, WHITE, angle=3)]),
     S(prop(lambda c: one(c, "TH", 860, 660, 135, "smile", PHONG)), [T("PHÓNG, 18 TUỔI", 860, 100, 50, THC)]),
     S(plain(DARK), [T("NHỚ 3 CÁI TÊN NÀY", 640, 360, 62, YELLOW)], w=0.6)],
    # 10 năm 1
    [S(prop(lambda c: (baby(c, 470, 600, 1.5), baby(c, 810, 600, 1.5))), [T("114", 470, 120, 64, TKC), T("120", 810, 120, 64, THC)], cal=1)],
    # 11
    [S(stores(0.6, 0.2), [T("31 SUẤT", 330, 90, 56, TKC), T("12 SUẤT", 950, 90, 56, THC)], cal=1),
     S(prop(party), [T("PHẦN CÒN LẠI: ĂN HẾT", 640, 90, 50, THC)], cal=1)],
    # 12
    [S(prop(lambda c: (grave(c, 640, 560, 1.2)), "night"), [T("EM BÉ ĐẦU TIÊN BỜ ĐÔNG", 640, 90, 46, THC), T("SỐNG 2 NĂM", 640, 200, 44, WHITE, angle=3)], cal=3),
     S(prop(lambda c: (one(c, "TK", 640, 660, 130, "smile", 201))), [T("BÉ GÁI BỜ TÂY: 67 TUỔI", 640, 90, 46, TKC), T("10 NGƯỜI CON", 640, 200, 44, WHITE, angle=3)])],
    # 13
    [S(stores(0.2, 0.0, "sunset"), [T("KHO HỎNG DẦN", 640, 90, 52, RED, WHITE)]),
     S(stores(0.0, 0.0, "sunset"), [T("NĂM 8: CẢ HAI KHO TRỐNG", 640, 90, 48, YELLOW)], cal=8),
     S(prop(lambda c: (net(c, 640, 330, 1.2))), [T("BẪY CÁ VÀ LƯỚI ĐAN", 640, 90, 50, GREEN)], cal=8)],
    # 14
    [S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("HẠN HÁN", 640, 90, 60, RED, WHITE)], cal=13),
     S(split(18, 18, "flat", "sad", "dry"), [T("75%", 330, 110, 64, TKC), T("72%: ĐÓI", 960, 110, 60, THC)], cal=13)],
    # 15
    [S(plain(DARK), [T("TIẾT KIỆM THẮNG VÁN ĐẦU?", 640, 360, 56, YELLOW)], w=0.8),
     S(split(24, 24), [T("160", 330, 110, 64, TKC), T("158", 960, 110, 64, THC)], cal=15)],
    # 16
    [S(prop(rack_scene := (lambda c: rack(c, 640, 560))), [T("PHƠI KHÔ, XÔNG KHÓI", 640, 90, 52, TKC)], cal=15),
     S(prop(rack_scene), [T("BỜ ĐÔNG: 1 NĂM SAU", 640, 90, 50, THC)], cal=16)],
    # 17
    [S(stores(1.0, 0.2), [T("89 SUẤT", 330, 90, 58, TKC), T("20 SUẤT", 950, 90, 58, THC)], cal=26)],
    # 18
    [S(prop(lambda c: (storm_cloud(c, 640, 210, 1.1), granary(c, 640, 660, 0.8, 0.35)), "storm", False), [T("89 → 29", 640, 470, 64, WHITE)], cal=27),
     S(prop(lambda c: (storm_cloud(c, 640, 210, 1.1), granary(c, 640, 660, 0.8, 0.1)), "storm", False), [T("CÒN 10 SUẤT", 640, 470, 60, RED, WHITE)], cal=29)],
    # 19
    [S(prop(lambda c: granary(c, 640, 620, 1.1, 0.0), "storm"), [T("CẢ CHỤC NĂM DÀNH DỤM", 640, 90, 48, TKC)]),
     S(prop(lambda c: (family(c, "TH", 9, 5), heart(c, 640, 300, 1.2))), [T("BỮA ĂN NO → NHỮNG ĐỨA TRẺ", 640, 90, 46, THC)])],
    # 20
    [S(split(20, 24), [T("200", 330, 110, 64, TKC), T("217", 960, 110, 64, THC)], cal=30)],
    # 21 chạm mặt
    [S(prop(lambda c: (palm(c, 640, 560, 300), duo(c, gap=330, s=110, mood="flat"))), [T("CHẠM MẶT LẦN ĐẦU", 640, 90, 52, YELLOW)], cal=31),
     S(prop(lambda c: (sacks(c, 300, 600, 6, 0.9), family(c, "TH", 6, 9, 700, 1200))), [T("MỘT BÊN CÓ KHO", 300, 120, 44, TKC), T("MỘT BÊN CÓ NGƯỜI", 950, 200, 44, THC, angle=3)])],
    # 22
    [S(stores(0.0, 0.0, "dry"), [T("KHO TIẾT KIỆM CẠN SẠCH", 640, 90, 48, RED, WHITE)], cal=37),
     S(split(18, 22, "sad", "flat", "dry"), [T("87% → 83%", 330, 110, 54, TKC), T("~95%", 960, 110, 60, THC)], cal=39)],
    # 23
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("BÃO LỚN, CẢ ĐẢO THIẾU ĂN", 640, 470, 46, WHITE)], cal=40),
     S(prop(lambda c: clash(c, 640, 520), "storm"), [T("TÂY MẤT 19 • ĐÔNG MẤT 17", 640, 90, 48, RED, WHITE)], cal=40)],
    # 24
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("PHÓNG QUA ĐỜI, 59 TUỔI", 640, 90, 48, THC)], cal=41),
     S(prop(lambda c: family(c, "TH", 10, 177)), [T("10 CON • 34 CHÁU", 640, 100, 54, THC)], cal=41)],
    # 25
    [S(prop(lambda c: virus(c, 640, 300, 1.2), "storm"), [T("DỊCH BỆNH", 640, 90, 56, RED, WHITE)], cal=50),
     S(split(14, 26, "sad", "smile"), [T("184", 330, 110, 64, TKC), T("270", 960, 110, 64, THC)], cal=50)],
    # 26 Chắt và Dành
    [S(plain(DARK), [T("CÒN BỜ TÂY?", 640, 360, 62, YELLOW)], w=0.5),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("DÀNH QUA ĐỜI, 88 TUỔI", 640, 90, 48, TKC), T("THỌ NHẤT BỜ TÂY", 640, 200, 42, WHITE, angle=3)], cal=57)],
    # 27
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("CHẮT, 78 TUỔI", 640, 90, 52, TKC)], cal=59),
     S(prop(lambda c: family(c, "TK", 7, 4)), [T("7 CON • 26 CHÁU", 640, 100, 54, TKC)]),
     S(plain(CREAM), [], big=("26 vs 34", "SỐ CHÁU: CHẮT & DÀNH vs PHÓNG"))],
    # 28
    [S(prop(lambda c: field(c, 430)), [T("KHOAI MÔN VÀ KÊ", 640, 90, 52, GREEN)], cal=51),
     S(mapf(55), [T("500 NGƯỜI", 640, 80, 56, YELLOW)], cal=55)],
    # 29
    [S(prop(lambda c: (duo(c, gap=95, s=120, seeds=(60, 61)), heart(c, 640, 330, 1.3))), [T("ĐÁM CƯỚI GIỮA HAI LÀNG", 640, 90, 50, PURPLE, WHITE)], cal=60),
     S(prop(lambda c: grave(c, 640, 560, 1.1), "night"), [T("EM BÉ LAI ĐẦU TIÊN", 640, 90, 48, PURPLE, WHITE), T("SỐNG 2 NĂM", 640, 200, 44, WHITE, angle=3)], cal=63)],
    # 30
    [S(stores(0.6, 0.2), [T("51 SUẤT", 330, 90, 58, TKC)], cal=62),
     S(prop(lambda c: (storm_cloud(c, 640, 210, 1.1)), "storm"), [T("CẢ HAI KHO VỀ 0", 640, 470, 58, RED, WHITE)], cal=63)],
    # 31
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("NGƯỜI TIÊU HOANG ĐỔ BỘ CUỐI CÙNG", 640, 90, 44, THC)], cal=65),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("NGƯỜI TIẾT KIỆM ĐỔ BỘ CUỐI CÙNG", 640, 90, 44, TKC)], cal=69)],
    # 32 cú lật
    [S(prop(lambda c: (sea(c, 380), boat(c, 640, 470, 1.4))), [T("THUYỀN ĐỘC MỘC", 640, 90, 52, THC)], cal=72),
     S(prop(lambda c: (sea(c, 380), boat(c, 640, 470, 1.4))), [T("BỜ TÂY HỌC THEO", 640, 90, 52, TKC)], cal=74)],
    # 33
    [S(stores(1.0, 0.0), [T("207 SUẤT", 330, 90, 60, TKC), T("CHƯA TỚI 2", 950, 90, 54, THC)], cal=82)],
    # 34
    [S(plain(DARK), [T("NHƯNG HÃY NHÌN SỐ NGƯỜI", 640, 360, 58, YELLOW)], w=0.8),
     S(mapf(83), [T("407", 300, 80, 64, TKC), T("713", 980, 80, 64, THC)], cal=83, w=1.4)],
    # 35
    [S(prop(lambda c: (sacks(c, 330, 600, 6, 1.0), family(c, "TH", 5, 35, 760, 1180))), [T("KHO ĐẦY ≠ CON CHÁU", 640, 90, 52, YELLOW)])],
    # 36
    [S(mapf(84), [T("HỢP NHẤT", 640, 80, 60, GREEN)], cal=84),
     S(plain(CREAM), [], big=("59%", "DÒNG MÁU TIÊU HOANG NĂM 84"))],
    # 37
    [S(prop(lambda c: clash(c, 640, 520), "night"), [T("NỘI CHIẾN: 52 RỒI 60 NGƯỜI", 640, 90, 48, RED, WHITE)], cal=93)],
    # 38
    [S(prop(lambda c: board(c, 640, 330)), [T("CHỮ VIẾT", 640, 90, 56, YELLOW)], cal=96),
     S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("ĐÓI: CHỈ ĐỦ 44%", 640, 90, 52, RED, WHITE)], cal=108)],
    # 39
    [S(prop(lambda c: terraces(c, 640, 600), "day", False), [T("THỦY LỢI", 640, 90, 56, BLUE)], cal=115),
     S(prop(lambda c: field(c, 430)), [T("LỊCH MÙA VỤ", 640, 90, 56, GREEN)], cal=128),
     S(mapf(149), [T("ĐỈNH: 2.775 NGƯỜI", 640, 80, 54, RED, WHITE)], cal=149)],
    # 40
    [S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("RỪNG CÒN DƯỚI 15%", 640, 90, 52, RED, WHITE)], cal=151),
     S(prop(lambda c: clash(c, 640, 520), "storm"), [T("NỘI CHIẾN: 104 NGƯỜI", 640, 90, 50, RED, WHITE)], cal=151),
     S(prop(lambda c: leaf(c, 640, 300, 2.4)), [T("TRỒNG LẠI RỪNG", 640, 90, 52, GREEN)], cal=155)],
    # 41
    [S(prop(lambda c: school(c, 640, 560)), [T("TRƯỜNG HỌC", 640, 90, 56, GREEN)], cal=174),
     S(prop(lambda c: (sea(c, 380), boat(c, 640, 520, 1.2, sail=True))), [T("THUYỀN BUỒM", 640, 90, 54, BLUE)], cal=205),
     S(prop(lambda c: (sea(c, 300), boat(c, 400, 500, 0.9, True), boat(c, 850, 560, 1.0, True)), "sunset", False), [T("47 NGƯỜI RỜI ĐẢO", 640, 90, 52, YELLOW)], cal=812)],
    # 42
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("50 CƠN BÃO", 300, 470, 44, WHITE), T("22 HẠN HÁN", 640, 545, 44, YELLOW, angle=3), T("27 TRẬN DỊCH", 980, 470, 44, RED, WHITE)]),
     S(mapf(1000), [T("NĂM 1.000: 2.330 NGƯỜI", 640, 80, 50, YELLOW)], cal=1000),
     S(plain(CREAM), [], big=("59%", "DÒNG MÁU TIÊU HOANG NĂM 1.000"))],
    # 43 60 lần
    [S(plain(DARK), [T("MỘT TRONG NHỮNG LẦN CHÊNH NHẤT", 640, 360, 50, YELLOW)]),
     S(plain(DARK), [T("CHẠY THÊM 60 LẦN", 640, 360, 66, YELLOW)]),
     S(plain(CREAM), [], big=("60/60", "LẦN HAI LÀNG HỢP NHẤT"))],
    # 44
    [S(split(20, 20, "flat", "sad", "dry"), [T("ĐÓI: 33 LẦN", 330, 110, 52, TKC), T("ĐÓI: 44 LẦN", 960, 110, 52, THC)]),
     S(prop(lambda c: granary(c, 640, 620, 1.1, 1.0)), [T("TIẾT KIỆM GIÚP BỚT ĐÓI", 640, 90, 50, TKC)])],
    # 45
    [S(plain(CREAM), [], big=("40/60", "LẦN TIÊU HOANG ĐÔNG HƠN Ở NĂM 50")),
     S(plain(CREAM), [], big=("35/60", "LẦN DÒNG MÁU TIÊU HOANG CHIẾM ĐA SỐ")),
     S(plain(CREAM), [], big=("51%", "TRUNG VỊ: GẦN NHƯ HÒA"))],
    # 46
    [S(prop(lambda c: granary(c, 640, 620, 1.1, 1.0)), [T("KHO ĐẦY: SỐNG QUA NĂM ĐÓI", 640, 90, 46, TKC)]),
     S(prop(party), [T("ĂN NO: CÓ NGƯỜI SỐNG TIẾP", 640, 90, 46, THC)]),
     S(prop(lambda c: duo(c, s=130, gap=200, seeds=(CHAT, PHONG))), [T("CẢ HAI ĐỀU CẦN", 640, 100, 58, YELLOW)])],
    # 47
    [S(prop(lambda c: duo(c, s=140, gap=220, seeds=(CHAT, PHONG))), [T("CHẮT HAY PHÓNG?", 640, 100, 58, YELLOW), T("BÌNH LUẬN NGAY", 640, 215, 44, RED, WHITE, 3)])],
]
assert len(SHOTS) == 48, len(SHOTS)

ANCH = {0: [None, "100 người tiêu hoang", "Khác nhau"], 2: [None, "Chuyện gì"], 3: [None, "Cả hai nhóm", "biết săn"],
        4: [None, "Năm nào"], 5: [None, "Người tiêu hoang"], 7: [None, "Nhưng kho", "Và một cơn"],
        8: [None, "Bão,", "Mọi sự kiện"], 9: [None, "Ở bờ đông", "Hãy nhớ"], 11: [None, "Phần còn lại"], 12: [None, "Còn bé gái"],
        13: [None, "đến năm thứ 8", "Cùng năm đó"], 14: [None, "Làng tiêu hoang gặp"], 15: [None, "Năm 15"],
        16: [None, "Chỉ một năm"], 18: [None, "Hai năm sau"], 19: [None, "Trong khi đó"], 21: [None, "Một bên"],
        22: [None, "Năm 38"], 23: [None, "Hai làng lao"], 24: [None, "Chàng trai"], 25: [None, "Đến cuối"],
        26: [None, "Năm 57"], 27: [None, "Hai người có", "Một gia đình"], 28: [None, "Năm 55"], 29: [None, "Năm 61"],
        30: [None, "Năm 63"], 31: [None, "Năm 69"], 32: [None, "Hai năm sau"], 34: [None, "Năm 83"], 36: [None, "Lúc đó"],
        38: [None, "Năm 108"], 39: [None, "lịch mùa vụ", "Năm 149"], 40: [None, "Cùng năm đó", "Năm 155"],
        41: [None, "Năm 205", "nhưng phải đến"], 42: [None, "Năm 1.000", "và 59%"], 43: [None, "Tôi chạy thêm", "Không lần nào"],
        44: [None, "Vậy là"], 45: [None, "Và đến năm", "Gần như hòa"], 46: [None, "còn ăn no", "Cả hai"]}
# nhãn bên phải ở trên cùng không được đè thẻ lịch (góc phải trên)
for g in SHOTS:
    for sh in g:
        if sh['cal']:
            for t in sh['tags']:
                if t['x'] > 800 and t['y'] < 300:
                    t['x'] = 830
for k, v in ANCH.items():
    assert len(v) == len(SHOTS[k]), k
