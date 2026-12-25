"""Danh sách cảnh cho tập 5 (nông dân vs dân văn phòng), khớp 49 câu lời đọc.
Một cảnh = (hàm vẽ nền cairo, danh sách nhãn, năm trên thẻ lịch, số lớn)."""
import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "render"))
from art import *
from props import *
import props

BLUE = (80, 200, 240); ORANGE = (250, 140, 60); YELLOW = (255, 205, 60); RED = (235, 80, 80)
GREEN = (110, 210, 110); WHITE = (255, 255, 255); PURPLE = (170, 140, 240); PINK = (255, 110, 170)
NDC, VPC = (120, 200, 90), (110, 170, 245)      # màu nhãn: nông dân (bờ tây), văn phòng (bờ đông)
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


def beach_crowd(kind="ND", mood="smile", skyk="day", n=50, seed=1):
    def f(c):
        skyf(c, skyk)
        sea(c, 380); beach(c, 470)
        palm(c, 90, 500, 230, -0.15); palm(c, 1190, 520, 260, 0.12)
        crowd(c, 170, 1110, 470, 640, n, 62, random.Random(seed), kind, mood, 0.0)
    return f


def village(kind="ND", mood="smile", skyk="sunset", n=30, seed=5, store=None, party=False):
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
        if nl: crowd(c, 60, 580, 490, 640, nl, 58, random.Random(11), "ND", moodl)
        if nr: crowd(c, 700, 1220, 490, 640, nr, 58, random.Random(12), "VP", moodr)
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


def duo(c, x=640, y=640, kinds=("ND", "VP"), mood="smile", s=110, gap=110, seeds=(21, 22)):
    person(c, x - gap, y, s, random.Random(seeds[0]), kinds[0], mood, None)
    person(c, x + gap, y, s, random.Random(seeds[1]), kinds[1], mood, None)


def one(c, kind, x=640, y=660, s=130, mood="smile", seed=40):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def party(c):
    feast(c, 640, 560, 1.0)
    for i, x in enumerate((250, 400, 880, 1030)):
        person(c, x, 690, 95, random.Random(70 + i), "VP", "smile", None)


def family(c, kind, n, seed, x0=200, x1=1080):
    """Hàng con cháu: n người nhỏ."""
    rnd = random.Random(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        person(c, x, 610 - (i % 2) * 25, 72, rnd, kind, "smile", None)


CAY, PHONG, HOA = 4, 117, 56   # seed vẽ cố định cho nhân vật


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)




def thinkers(c, n=6, seed=3):
    """Dân văn phòng: ngồi nghĩ, có sách."""
    rnd = random.Random(seed)
    for i in range(n):
        x = 160 + i * (960 / max(1, n - 1)); y = 600 + (i % 2) * 40
        person(c, x, y, 78, rnd, "VP", "smile", None)
    book(c, 640, 330, 1.2)


def farmers(c, n=8, seed=8):
    """Nông dân bên ruộng."""
    field(c, 430)
    crowd(c, 200, 1080, 560, 680, n, 64, random.Random(seed), "ND", "smile", 0.0)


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


SHOTS = [
    # 0
    [S(beach_crowd("ND", seed=1), [T("100 NÔNG DÂN", 640, 95, 58, NDC), T("BỜ TÂY", 1040, 230, 36, WHITE, angle=4)]),
     S(beach_crowd("VP", seed=2), [T("100 DÂN VĂN PHÒNG", 640, 95, 58, VPC), T("BỜ ĐÔNG", 1040, 230, 36, WHITE, angle=4)]),
     S(prop(lambda c: (field(c, 470), net(c, 300, 330, 0.8), rack(c, 560, 520))), [T("KHOAI • LƯỚI • PHƠI KHÔ", 640, 90, 50, NDC)]),
     S(prop(lambda c: board(c, 640, 330)), [T("CHỈ CÓ CHỮ VIẾT VÀ LỊCH", 640, 90, 50, VPC)])],
    # 1
    [ssplit(24, 20, "0 NĂM ĐÓI", "19 NĂM ĐÓI", None, "smile", "sad", size=54)],
    # 2
    [ssplit(18, 26, "130", "202", 61, "flat", "smile"),
     D("CHUYỆN GÌ ĐÃ XẢY RA?", w=0.8)],
    # 3 luật chơi
    [D("LUẬT CHƠI", w=0.6),
     ssplit(24, 24, "20–45 TUỔI", "20–45 TUỔI", size=50),
     S(prop(lambda c: (net(c, 330, 330, 0.8), fish(c, 640, 330, 1.2), palm(c, 950, 520, 220))), [T("1 NGƯỜI = 1 SUẤT / NĂM", 640, 90, 50, YELLOW)], w=1.2)],
    # 4
    [S(prop(farmers), [T("GIỎI TAY NGHỀ", 640, 90, 56, NDC)]),
     S(prop(lambda c: (one(c, "ND", 640, 660, 130, "flat", 12), book(c, 900, 420, 0.8))), [T("ÍT ĐỌC • HỌC CHẬM HƠN", 640, 90, 50, NDC)])],
    # 5
    [S(prop(thinkers), [T("HIỂU RỘNG • HỌC NHANH", 640, 90, 52, VPC)]),
     S(prop(lambda c: (board(c, 640, 330), one(c, "VP", 1000, 680, 110, "sad", 14))), [T("TRỒNG TRỌT: CHỈ BIẾT TRÊN GIẤY", 640, 90, 44, VPC)])],
    # 6
    [D("LUẬT MỚI", "MANG THEO KIẾN THỨC", w=0.8),
     S(prop(lambda c: (field(c, 470), net(c, 300, 330, 0.8), rack(c, 560, 520))), [T("NÔNG DÂN: 3 NGHỀ CÓ SẴN", 640, 90, 48, NDC)]),
     S(prop(lambda c: board(c, 640, 330)), [T("CHỮ VIẾT: KHÔNG BỊ QUÊN", 640, 90, 48, VPC)])],
    # 7
    [S(prop(lambda c: (storm_cloud(c, 330, 220, 0.8), virus(c, 900, 300, 1.0)), "storm"), [T("THIÊN TAI NGẪU NHIÊN", 640, 90, 50, WHITE)]),
     D("KẾT QUẢ MÔ PHỎNG", "KHÔNG VIẾT SẴN")],
    # 8 nhân vật
    [S(prop(lambda c: (field(c, 470), one(c, "ND", 400, 680, 135, "smile", CAY))), [T("CẤY, 24 TUỔI", 400, 100, 52, NDC)]),
     S(prop(lambda c: (one(c, "VP", 860, 680, 135, "smile", PHONG), book(c, 560, 470, 0.8))), [T("PHONG, 33 TUỔI", 860, 100, 52, VPC)]),
     D("NHỚ 2 CÁI TÊN NÀY", w=0.6)],
    # 9
    [S(prop(lambda c: (baby(c, 470, 600, 1.5), baby(c, 810, 600, 1.5))), [T("EM BÉ ĐẦU TIÊN", 640, 90, 54, YELLOW)], cal=1),
     ssplit(22, 22, "DƯ 69%", "DƯ 14%", 1, "smile", "flat", size=56)],
    # 10
    [S(prop(lambda c: (palm(c, 640, 560, 300), duo(c, gap=330, s=110, mood="flat", kinds=("ND", "VP")))), [T("CHẠM MẶT LẦN ĐẦU", 640, 90, 52, YELLOW)], cal=3),
     S(prop(lambda c: (palm(c, 640, 560, 300), duo(c, gap=330, s=110, mood="flat", kinds=("ND", "VP")))), [T("CHƯA AI DẠY AI", 640, 90, 54, WHITE)], cal=3)],
    # 11
    [ssplit(20, 28, "126", "152", 4),
     ssplit(20, 28, "ĐỦ ĂN", "CHỈ ĐỦ 95%", 4, "smile", "sad", size=54)],
    # 12
    [S(prop(thinkers), [T("NGỒI NGHĨ", 640, 90, 58, VPC)]),
     S(prop(lambda c: net(c, 640, 330, 1.2)), [T("BẪY CÁ: TỰ LÀM", 640, 90, 52, VPC)], cal=5),
     S(prop(lambda c: rack(c, 640, 560)), [T("PHƠI KHÔ: TỰ HỌC", 640, 90, 52, VPC)], cal=8),
     S(prop(farmers), [T("NÔNG DÂN BIẾT SẴN", 640, 90, 52, NDC)])],
    # 13
    [S(prop(lambda c: virus(c, 640, 300, 1.3), "storm"), [T("DỊCH BỆNH", 640, 90, 60, RED, WHITE)], cal=8),
     ssplit(18, 18, "136 → 116", "150 → 119", 8, "sad", "sad", "storm", 52)],
    # 14
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("BÃO LỚN", 640, 470, 58, WHITE)], cal=10),
     ssplit(20, 18, "", "CHỈ ĐỦ 82%", 10, "flat", "sad", "storm", 54)],
    # 15
    [S(prop(lambda c: clash(c, 640, 520), "storm"), [T("TÂY MẤT 5 • ĐÔNG MẤT 6", 640, 90, 50, RED, WHITE)], cal=10)],
    # 16
    [S(prop(lambda c: (pot(c, 640, 560), leaf(c, 420, 380, 1.4), leaf(c, 860, 380, 1.4))), [T("THẢO DƯỢC • ĐUN SÔI NƯỚC", 640, 90, 48, VPC)], cal=11),
     S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("LẠI BÃO", 640, 470, 58, WHITE)], cal=12),
     S(prop(lambda c: clash(c, 640, 520), "storm"), [T("TÂY MẤT 7 • ĐÔNG MẤT 8", 640, 90, 50, RED, WHITE)], cal=12)],
    # 17
    [ssplit(20, 14, "108", "96", 16, "smile", "sad"),
     B("152 → 96", "LÀNG VĂN PHÒNG, NĂM 4 → 16"),
     D("NÔNG DÂN ĐANG THẮNG", col=NDC)],
    # 18
    [D("LẶNG LẼ THAY ĐỔI", w=0.7),
     B("0,36 → 0,52", "TAY NGHỀ DÂN VĂN PHÒNG, NĂM 1 → 20")],
    # 19
    [S(prop(lambda c: pot(c, 640, 560)), [T("ĐỒ GỐM: BỜ ĐÔNG", 640, 90, 54, VPC)], cal=22),
     B("4 vs 0", "PHÁT MINH TỰ NGHĨ RA: VĂN PHÒNG vs NÔNG DÂN")],
    # 20
    [S(prop(lambda c: (field(c, 470), one(c, "ND", 640, 680, 130, "smile", CAY))), [T("CẤY VẪN LÀM RUỘNG", 640, 90, 52, NDC)]),
     S(prop(lambda c: family(c, "ND", 7, CAY)), [T("7 CON • 28 CHÁU", 640, 100, 54, NDC)])],
    # 21
    [ssplit(22, 22, "105", "104", 25),
     ssplit(22, 22, "106", "107", 28)],
    # 22
    [S(prop(lambda c: (pot(c, 640, 560), leaf(c, 420, 380, 1.4), leaf(c, 860, 380, 1.4))), [T("PHÁT MINH ĐẦU TIÊN", 640, 90, 52, NDC), T("CỦA NÔNG DÂN", 640, 200, 44, WHITE, angle=3)], cal=28),
     B("17 NĂM", "DÂN VĂN PHÒNG ĐÃ CÓ TRƯỚC")],
    # 23
    [D("CHUYỆN KHÓ TIN NHẤT", w=0.6),
     S(prop(lambda c: (field(c, 430), crowd(c, 250, 1030, 560, 680, 8, 64, random.Random(9), "VP", "smile", 0.0))), [T("VĂN PHÒNG TỰ TRỒNG KHOAI", 640, 90, 48, VPC)], cal=36),
     B("0,64", "TAY NGHỀ DÂN VĂN PHÒNG, NĂM 36")],
    # 24
    [S(prop(lambda c: (field(c, 470), duo(c, gap=150, s=115, kinds=("ND", "VP"), seeds=(40, 41)))), [T("NÔNG DÂN DẠY NGHỀ", 640, 90, 54, NDC)], cal=37),
     S(prop(lambda c: (board(c, 640, 330), pot(c, 1000, 600))), [T("ĐỔI LẠI: LỊCH • GỐM • CHỮ", 640, 90, 48, VPC)], cal=40)],
    # 25
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("CẤY QUA ĐỜI, 68 TUỔI", 640, 90, 50, NDC)], cal=44),
     S(prop(lambda c: (duo(c, gap=95, s=120, kinds=("ND", "VP"), seeds=(60, 61)), heart(c, 640, 330, 1.3))), [T("ĐÁM CƯỚI GIỮA HAI LÀNG", 640, 90, 50, PURPLE, WHITE)], cal=45)],
    # 26
    [S(prop(lambda c: baby(c, 640, 600, 1.8)), [T("HÒA: BÉ ĐẦU TIÊN", 640, 90, 52, PURPLE, WHITE), T("CỦA CẢ HAI LÀNG", 640, 200, 44, WHITE, angle=3)], cal=46),
     S(prop(lambda c: (duo(c, gap=200, s=120, kinds=("VP", "ND"), seeds=(62, 63)), baby(c, 640, 640, 1.1))), [T("MẸ: LÀNG VĂN PHÒNG", 400, 110, 40, VPC), T("BỐ: LÀNG NÔNG DÂN", 880, 210, 40, NDC, angle=3)], cal=46)],
    # 27
    [S(prop(lambda c: family(c, "ND", 14, 63, 120, 1160)), [T("BỐ CỦA HÒA: 14 CON", 640, 100, 52, NDC)]),
     S(prop(lambda c: family(c, "VP", 7, HOA)), [T("HÒA: 75 TUỔI", 640, 90, 54, PURPLE, WHITE), T("7 CON • 39 CHÁU", 640, 200, 46, WHITE, angle=3)])],
    # 28
    [ssplit(20, 24, "116", "139", 50),
     B("0,80 vs 0,86", "TAY NGHỀ: VĂN PHÒNG vs NÔNG DÂN")],
    # 29
    [D("VÌ SAO?", "NÔNG DÂN CHƯA TỪNG ĐÓI", w=0.8),
     ssplit(10, 12, "10 PHỤ NỮ", "12 PHỤ NỮ", 16, size=52)],
    # 30
    [ssplit(16, 24, "22 PHỤ NỮ", "32 PHỤ NỮ", 55, size=52),
     B("206 vs 150", "SỐ CON: 100 VĂN PHÒNG vs 100 NÔNG DÂN")],
    # 31
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("PHONG QUA ĐỜI, 86 TUỔI", 640, 90, 50, VPC)], cal=53),
     S(prop(lambda c: family(c, "VP", 6, PHONG)), [T("6 CON • 8 CHÁU", 640, 100, 54, VPC)], cal=53),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("VĂN PHÒNG ĐỔ BỘ: NGƯỜI CUỐI", 640, 90, 44, VPC)], cal=55)],
    # 32
    [S(prop(lambda c: (sea(c, 380), boat(c, 640, 520, 1.2))), [T("THUYỀN ĐỘC MỘC: BỜ ĐÔNG", 640, 90, 48, VPC)], cal=59),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("NÔNG DÂN ĐỔ BỘ: NGƯỜI CUỐI", 640, 90, 44, NDC)], cal=60)],
    # 33
    [ssplit(16, 26, "130", "202", 61, "flat", "smile"),
     D("ĐÓI 19 NĂM", "VẪN ĐÔNG GẤP RƯỠI", col=VPC)],
    # 34
    [S(mapf(62), [T("HỢP NHẤT", 640, 80, 60, GREEN)], cal=62),
     B("55%", "DÒNG MÁU VĂN PHÒNG • 333 NGƯỜI")],
    # 35
    [S(mapf(78), [T("500 NGƯỜI", 640, 80, 56, YELLOW)], cal=78),
     S(prop(lambda c: terraces(c, 640, 600), "day", False), [T("THỦY LỢI", 640, 90, 56, BLUE)], cal=100),
     S(mapf(102), [T("1.000 NGƯỜI", 640, 80, 56, YELLOW)], cal=102)],
    # 36
    [S(mapf(125), [T("2.000 NGƯỜI", 640, 80, 56, YELLOW)], cal=125),
     S(mapf(139), [T("ĐỈNH: 2.802 NGƯỜI", 640, 80, 54, RED, WHITE)], cal=139),
     S(prop(lambda c: school(c, 640, 560)), [T("TRƯỜNG HỌC", 640, 90, 56, GREEN)], cal=141)],
    # 37
    [S(prop(lambda c: clash(c, 640, 520), "storm"), [T("NỘI CHIẾN: 63 NGƯỜI", 640, 90, 52, RED, WHITE)], cal=142),
     S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("RỪNG CÒN DƯỚI 15%", 640, 90, 54, RED, WHITE)], cal=144)],
    # 38
    [S(prop(lambda c: (sea(c, 380), boat(c, 640, 520, 1.2, sail=True))), [T("THUYỀN BUỒM", 640, 90, 54, BLUE)], cal=165),
     S(prop(lambda c: (sea(c, 300), boat(c, 400, 500, 0.9, True), boat(c, 850, 560, 1.0, True)), "sunset", False), [T("68 NGƯỜI RỜI ĐẢO", 640, 90, 52, YELLOW)], cal=237),
     B("6", "ĐOÀN THUYỀN RA ĐI")],
    # 39
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("53 CƠN BÃO", 300, 470, 44, WHITE), T("30 HẠN HÁN", 640, 545, 44, YELLOW, angle=3), T("18 TRẬN DỊCH", 980, 470, 44, RED, WHITE)]),
     S(mapf(1000), [T("NĂM 1.000: 2.190 NGƯỜI", 640, 80, 50, YELLOW)], cal=1000),
     B("61%", "DÒNG MÁU VĂN PHÒNG NĂM 1.000")],
    # 40
    [D("CHỈ LÀ MỘT LẦN CHẠY", w=0.6),
     D("LẦN VĂN PHÒNG", "THẮNG ĐẬM NHẤT", col=VPC),
     B("60/60", "LẦN HAI LÀNG HỢP NHẤT")],
    # 41
    [B("60/60", "LẦN VĂN PHÒNG PHÁT MINH NHIỀU HƠN"),
     B("6 vs 1", "PHÁT MINH TRƯỚC HỢP NHẤT (TRUNG VỊ)")],
    # 42
    [B("33/60", "LẦN VĂN PHÒNG TỰ NGHĨ RA TRỒNG TRỌT")],
    # 43
    [B("35 vs 24", "LẦN GẶP NẠN ĐÓI: VĂN PHÒNG vs NÔNG DÂN")],
    # 44
    [B("44/60", "LẦN NÔNG DÂN ĐÔNG HƠN Ở NĂM 30"),
     B("37/60", "NÔNG DÂN ĐÔNG HƠN TRƯỚC HỢP NHẤT")],
    # 45
    [B("40/60", "LẦN DÒNG MÁU NÔNG DÂN ĐA SỐ"),
     B("49%", "TRUNG VỊ DÒNG MÁU VĂN PHÒNG")],
    # 46
    [S(prop(farmers), [T("BIẾT SẴN MỘT NGHỀ", 640, 90, 54, NDC)]),
     S(prop(thinkers), [T("BIẾT CÁCH HỌC", 640, 90, 56, VPC)]),
     S(prop(lambda c: (duo(c, gap=95, s=120, kinds=("ND", "VP"), seeds=(60, 61)), heart(c, 640, 330, 1.3))), [T("HAI BÊN CẦN NHAU", 640, 90, 54, PURPLE, WHITE)])],
    # 47
    [D("MÔ PHỎNG GIẢ ĐỊNH", "TỐC ĐỘ HỌC LÀ LỢI THẾ")],
    # 48
    [S(prop(lambda c: duo(c, s=140, gap=220, kinds=("ND", "VP"), seeds=(CAY, PHONG))), [T("NÔNG DÂN HAY VĂN PHÒNG?", 640, 100, 52, YELLOW), T("BÌNH LUẬN NGAY", 640, 215, 44, RED, WHITE, 3)])],
]
assert len(SHOTS) == 49, len(SHOTS)

ANCH = {0: [None, "100 dân văn phòng", "Nông dân mang", "Dân văn phòng chỉ"], 2: [None, "Chuyện gì"], 3: [None, "Cả hai nhóm", "Mỗi người"],
        4: [None, "Nhưng họ"], 5: [None, "Vụng tới"], 6: [None, "Nông dân có", "Dân văn phòng có"], 7: [None, "Mọi con số"],
        8: [None, "Ở bờ đông", "Hãy nhớ"], 9: [None, "Nông dân đủ"], 10: [None, "Nhưng chưa"], 11: [None, "Nhưng nhiều"],
        12: [None, "Năm 5", "Năm 8", "Đó là"], 13: [None, "Làng văn phòng"], 14: [None, "Làng văn phòng"],
        16: [None, "Nhưng năm 12", "và lại"], 17: [None, "Từ 152", "Nếu câu"], 18: [None, "Năm đầu"], 19: [None, "Tính đến"],
        20: [None, "Bà có"], 21: [None, "Năm 28"], 22: [None, "Dân văn phòng đã"], 23: [None, "Dân văn phòng,", "Tay nghề"],
        24: [None, "Đổi lại"], 25: [None, "Năm 45"], 26: [None, "Mẹ Hòa"], 27: [None, "Còn Hòa"], 28: [None, "Lúc này"],
        29: [None, "Năm 16"], 30: [None, "Tính chung"], 31: [None, "Anh để lại", "Năm 55"], 32: [None, "Năm 60"],
        33: [None, "Những người"], 34: [None, "Đảo có"], 35: [None, "Năm 100", "Năm 102"], 36: [None, "và năm 139", "Năm 141"],
        37: [None, "Năm 144"], 38: [None, "Năm 237", "Tổng cộng"], 39: [None, "Năm 1.000", "và 61%"],
        40: [None, "đó là lần", "Tôi chạy thêm"], 41: [None, "Trung vị"], 44: [None, "Ngay trước"], 45: [None, "Dòng máu văn phòng"],
        46: [None, "Nhưng biết", "Và trên"]}
for g in SHOTS:
    for sh in g:
        sh['tags'] = [t for t in sh['tags'] if t['text']]
        if sh['cal']:
            for t in sh['tags']:
                if t['x'] > 800 and t['y'] < 300:
                    t['x'] = 830
for k, v in ANCH.items():
    assert len(v) == len(SHOTS[k]), k
