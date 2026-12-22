"""Danh sách cảnh cho tập 2 (người tiền sử vs người hiện đại), khớp 50 câu lời đọc.
Một cảnh = (hàm vẽ nền cairo, danh sách nhãn, năm trên thẻ lịch, số lớn)."""
import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "render"))
from art import *
from props import *
import props

BLUE = (80, 200, 240); ORANGE = (250, 140, 60); YELLOW = (255, 205, 60); RED = (235, 80, 80)
GREEN = (110, 210, 110); WHITE = (255, 255, 255); PURPLE = (170, 140, 240); BROWN = (200, 140, 80)
TSC, HDC = BROWN, BLUE          # màu nhãn: tiền sử (bờ tây), hiện đại (bờ đông)
props.COLW, props.COLE = (0.80, 0.55, 0.30), (0.30, 0.70, 0.95)   # chấm trên bản đồ cùng màu
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85)


def T(text, x, y, size=46, bg=YELLOW, fg=(40, 30, 30), angle=-3):
    return dict(text=text, x=x, y=y, size=size, bg=bg, fg=fg, angle=angle)


def skyf(c, skyk):
    if skyk == "day": sky(c); sun(c, 1120, 110, 50); cloud(c, 160, 110, 30)
    elif skyk == "sunset": sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65)); sun(c, 1120, 120, 55)
    elif skyk == "storm": sky(c, (0.40, 0.44, 0.50), (0.58, 0.62, 0.66))
    elif skyk == "dry": sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72)); sun(c, 1100, 120, 70)
    elif skyk == "night": sky(c, (0.10, 0.14, 0.30), (0.22, 0.26, 0.45))


def beach_crowd(kind="TS", mood="smile", skyk="day", n=50, seed=1, hats=0.0):
    def f(c):
        skyf(c, skyk)
        sea(c, 380); beach(c, 470)
        palm(c, 90, 500, 230, -0.15); palm(c, 1190, 520, 260, 0.12)
        if kind == "TS": campfire(c, 1040, 470, 0.6)
        crowd(c, 170, 1110, 470, 640, n, 62, random.Random(seed), kind, mood, hats)
    return f


def village(kind="HD", mood="smile", skyk="sunset", n=30, seed=5, fire=False):
    def f(c):
        skyf(c, skyk)
        hill(c, 900, 470, 900, 260); hill(c, 300, 470, 700, 180, (0.40, 0.70, 0.36))
        beach(c, 470)
        hut(c, 200, 520, 1.0); hut(c, 1100, 510, 0.85)
        if fire: campfire(c, 640, 470, 0.7)
        if n:
            crowd(c, 380, 1000, 480, 640, n, 66, random.Random(seed), kind, mood, 0.15)
    return f


def split(nl=26, nr=26, moodl="smile", moodr="smile", skyk="day"):
    def f(c):
        skyf(c, skyk)
        sea(c, 400); beach(c, 480)
        c.set_source_rgb(*OUT); c.set_line_width(6); c.move_to(W / 2, 0); c.line_to(W / 2, H); c.stroke()
        if nl: crowd(c, 60, 580, 490, 640, nl, 58, random.Random(11), "TS", moodl)
        if nr: crowd(c, 700, 1220, 490, 640, nr, 58, random.Random(12), "HD", moodr, 0.2)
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


def duo(c, x=640, y=640, kinds=("TS", "HD"), mood="smile", s=110, gap=110, seeds=(21, 22)):
    person(c, x - gap, y, s, random.Random(seeds[0]), kinds[0], mood, None)
    person(c, x + gap, y, s, random.Random(seeds[1]), kinds[1], mood, None)


def one(c, kind, x=640, y=660, s=130, mood="smile", seed=40):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def teach(c):
    net(c, 640, 400, 0.8)
    person(c, 380, 680, 125, random.Random(31), "TS", "smile", None)
    for i, x in enumerate((820, 960, 1100)):
        person(c, x, 680, 100, random.Random(33 + i), "HD", "flat", None)


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)


SHOTS = [
    # 0 mở đầu
    [S(beach_crowd("TS", seed=1), [T("100 NGƯỜI TIỀN SỬ", 640, 95, 60, TSC), T("BỜ TÂY", 1040, 230, 36, WHITE, angle=4)]),
     S(beach_crowd("HD", seed=2, hats=0.2), [T("100 NGƯỜI HIỆN ĐẠI", 640, 95, 60, HDC), T("BỜ ĐÔNG", 1040, 230, 36, WHITE, angle=4)]),
     S(prop(lambda c: duo(c, mood="flat"), "night"), [T("KHÔNG ĐIỆN", 330, 150, 46, RED, WHITE), T("KHÔNG AI ĐẾN CỨU", 900, 260, 40, RED, WHITE, 4)])],
    # 1
    [S(prop(lambda c: (net(c, 330, 330, 0.8), pot(c, 640, 470), board(c, 960, 330))), [T("HIỆN ĐẠI: LƯỚI, GỐM, CHỮ VIẾT…", 640, 90, 44, HDC)]),
     S(plain(DARK), [T("TIỀN SỬ: ĐÚNG 1 PHÁT MINH", 640, 360, 56, TSC)])],
    # 2
    [S(plain(DARK), [T("CHẠY 60 LẦN", 640, 300, 70, YELLOW)], w=0.8),
     S(plain(CREAM), [], big=("53/60", "LẦN: DÒNG MÁU TIỀN SỬ CHIẾM ĐA SỐ")),
     S(plain(DARK), [T("CHUYỆN GÌ ĐÃ XẢY RA?", 640, 360, 60, YELLOW)])],
    # 3 luật chơi
    [S(plain(CREAM), [T("LUẬT CHƠI", 640, 340, 80, YELLOW)], w=0.6),
     S(beach_crowd("TS", seed=3, n=36), [T("TIỀN SỬ: 16–40 TUỔI", 640, 95, 50, TSC)], w=1.0),
     S(village("TS", skyk="day", seed=6, fire=True), [T("SĂN BẮT", 230, 120, 42, GREEN), T("ĐÁNH CÁ", 640, 90, 42, BLUE, angle=3), T("DỰNG LỀU", 1050, 130, 42, YELLOW), T("ĐOÀN KẾT", 640, 230, 40, WHITE)], w=1.4)],
    # 4
    [S(prop(lambda c: book(c, 640, 300, 1.2), "day"), [T("KHOA HỌC: GẦN NHƯ 0", 640, 90, 50, RED, WHITE)]),
     S(beach_crowd("HD", seed=7, n=36, hats=0.2), [T("HIỆN ĐẠI: 20–45 TUỔI", 640, 95, 50, HDC)]),
     S(prop(lambda c: (book(c, 400, 280, 1.0), one(c, "HD", 900, 660, 120, "flat", 44)), "day"), [T("KIẾN THỨC: CAO", 330, 110, 44, GREEN), T("SINH TỒN: KÉM", 930, 200, 44, RED, WHITE, 4)])],
    # 5
    [S(prop(lambda c: (hill(c, 640, 520, 1400, 300), palm(c, 300, 520, 200), palm(c, 950, 520, 240, 0.1)), "day"), [T("RỪNG", 300, 130, 44, GREEN), T("BIỂN", 640, 90, 44, BLUE, angle=3), T("ĐẤT TRỒNG", 980, 140, 44, YELLOW)]),
     S(prop(lambda c: (fish(c, 450, 300, 1.4), leaf(c, 820, 300, 1.8))), [T("TỰ HỒI PHỤC", 640, 110, 48, GREEN), T("1 SUẤT ĂN / NGƯỜI / NĂM", 640, 230, 38, WHITE, angle=3)])],
    # 6
    [S(prop(lambda c: book(c, 640, 280, 1.1)), [T("ĐIỂM NGHIÊN CỨU = NGƯỜI × HIỂU BIẾT", 640, 90, 38, YELLOW)]),
     S(prop(lambda c: (storm_cloud(c, 400, 230), virus(c, 950, 300, 0.9)), "storm"), [T("BÃO", 300, 90, 44, WHITE), T("HẠN HÁN", 640, 90, 44, YELLOW, angle=3), T("DỊCH BỆNH", 980, 90, 44, RED, WHITE)]),
     S(mapf(1), [T("KHÔNG DÀN DỰNG", 640, 80, 54, WHITE)])],
    # 7
    [S(village("TS", skyk="sunset", n=16, seed=8, fire=True), [T("THEO DÕI TỪNG NGƯỜI", 640, 100, 50, PURPLE, WHITE)])],
    # 8 Đá và Minh
    [S(prop(lambda c: (campfire(c, 330, 560, 0.8), one(c, "TS", 640, 660, 150, "smile", 50))), [T("ĐÁ, 23 TUỔI", 640, 100, 56, TSC)]),
     S(prop(lambda c: (book(c, 330, 330, 0.9), one(c, "HD", 640, 660, 150, "smile", 54))), [T("MINH, 23 TUỔI", 640, 100, 56, HDC)]),
     S(prop(lambda c: duo(c, s=130, gap=200, seeds=(50, 54))), [T("AI ĐỂ LẠI NHIỀU CON CHÁU HƠN?", 640, 100, 44, YELLOW)])],
    # 9 năm 1
    [S(prop(lambda c: duo(c, s=120)), [T("EM BÉ ĐẦU TIÊN", 640, 110, 50, PURPLE, WHITE)], cal=1),
     S(split(24, 24), [T("110 NGƯỜI", 330, 110, 48, TSC), T("111 NGƯỜI", 960, 110, 48, HDC)], cal=1)],
    # 10
    [S(prop(lambda c: grave(c, 640, 560, 1.2), "sunset"), [T("BÉ ĐẦU TIÊN BỜ ĐÔNG: 4 TUỔI", 640, 90, 44, HDC)], cal=5),
     S(beach_crowd("TS", seed=9, n=30), [T("BÉ ĐẦU TIÊN BỜ TÂY: 80 TUỔI", 640, 95, 44, TSC), T("10 NGƯỜI CON", 640, 210, 42, WHITE, angle=3)])],
    # 11 phát minh
    [S(prop(lambda c: net(c, 640, 330, 1.3)), [T("BẪY CÁ, LƯỚI ĐAN", 640, 90, 52, HDC)], cal=5),
     S(prop(lambda c: rack(c, 640, 560)), [T("PHƠI KHÔ, XÔNG KHÓI", 640, 90, 50, HDC)], cal=8),
     S(prop(lambda c: pot(c, 640, 520)), [T("THUỐC THẢO DƯỢC", 640, 90, 50, HDC)], cal=10)],
    # 12
    [S(village("TS", "flat", "day", 20, 10, fire=True), [T("TIỀN SỬ: 0 PHÁT MINH", 640, 100, 50, TSC)]),
     S(split(34, 22), [T("189", 330, 110, 64, TSC), T("138", 960, 110, 64, HDC)], cal=10)],
    # 13
    [S(prop(lambda c: (net(c, 400, 330, 0.8), one(c, "HD", 900, 660, 120, "sad", 60))), [T("LÝ THUYẾT KHÔNG LÀM NO", 640, 90, 48, RED, WHITE)]),
     S(prop(lambda c: (palm(c, 250, 520, 220), fish(c, 1000, 320, 1.2), one(c, "TS", 640, 660, 130, "smile", 61))), [T("RA RỪNG LÀ CÓ ĂN", 640, 90, 52, GREEN)])],
    # 14
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("BÃO NĂM 11 VÀ 13", 640, 470, 50, WHITE)], cal=13),
     S(prop(lambda c: virus(c, 640, 300, 1.2), "storm"), [T("DỊCH BỆNH", 640, 90, 56, RED, WHITE)], cal=18),
     S(split(22, 22, "sad", "smile"), [T("189 → 144", 330, 110, 56, TSC), T("137", 960, 110, 56, HDC)], cal=20)],
    # 15 chạm mặt
    [S(prop(lambda c: (palm(c, 640, 560, 300), duo(c, gap=330, s=110, mood="flat"))), [T("CHẠM MẶT LẦN ĐẦU", 640, 90, 52, YELLOW)], cal=13),
     S(prop(lambda c: duo(c, gap=250, s=130, mood="flat")), [T("BẠN HAY THÙ?", 640, 100, 60, RED, WHITE)])],
    # 16
    [S(prop(lambda c: pot(c, 640, 520)), [T("ĐỒ GỐM", 640, 90, 56, HDC)], cal=20),
     S(plain(DARK), [T("ĐIỀU KHÔNG NGỜ TỚI…", 640, 360, 62, YELLOW)], cal=23)],
    # 17 dạy nghề
    [S(prop(teach), [T("TIỀN SỬ DẠY NGHỀ CHO HIỆN ĐẠI", 640, 90, 46, TSC)], cal=23, w=1.4),
     S(prop(lambda c: (book(c, 330, 330, 0.8), one(c, "HD", 830, 660, 130, "flat", 62))), [T("CỬ NHÂN HỌC ĐI RỪNG", 640, 100, 50, YELLOW)])],
    # 18
    [S(prop(lambda c: pot(c, 640, 520)), [T("TIỀN SỬ HỌC LÀM GỐM", 640, 90, 50, TSC)], cal=26),
     S(prop(lambda c: field(c, 430)), [T("KHOAI MÔN VÀ KÊ", 640, 90, 52, GREEN)], cal=30)],
    # 19
    [S(prop(lambda c: (net(c, 640, 330, 1.2), one(c, "TS", 1000, 660, 110, "smile", 63))), [T("PHÁT MINH DUY NHẤT", 640, 90, 50, TSC), T("MUỘN 27 NĂM", 640, 200, 44, RED, WHITE, 3)], cal=32)],
    # 20 Lúa và Khang
    [S(prop(lambda c: (duo(c, gap=95, s=120, seeds=(42, 46)), heart(c, 640, 330, 1.3))), [T("ĐÁM CƯỚI GIỮA HAI LÀNG", 640, 90, 50, PURPLE, WHITE)], cal=30),
     S(prop(lambda c: (one(c, "TS", 420, 660, 120, "smile", 42), one(c, "TS", 230, 660, 135, "smile", 50))), [T("LÚA, 17 TUỔI", 420, 100, 46, TSC), T("CON GÁI CỦA ĐÁ", 420, 200, 36, WHITE, angle=3)]),
     S(prop(lambda c: (one(c, "HD", 860, 660, 125, "smile", 46))), [T("KHANG, 18 TUỔI", 860, 100, 46, HDC)])],
    # 21
    [S(village("TS", "smile", "sunset", 14, 12, fire=True), [T("KHANG SANG BỜ TÂY", 640, 100, 50, HDC)]),
     S(prop(lambda c: (duo(c, gap=130, s=120, seeds=(42, 46)), person(c, 640, 660, 70, random.Random(72), "HD", "smile", None))), [T("SÓC: ĐỨA TRẺ LAI ĐẦU TIÊN", 640, 90, 46, PURPLE, WHITE)], cal=31)],
    # 22
    [S(beach_crowd("TS", "smile", "sunset", 40, 13), [T("SẮP HÒA LÀM MỘT?", 640, 100, 52, GREEN)]),
     S(prop(lambda c: clash(c, 640, 520), "storm"), [T("XUNG ĐỘT VÌ LƯƠNG THỰC", 640, 90, 48, RED, WHITE)], cal=35)],
    # 23
    [S(split(20, 16, "sad", "sad", "sunset"), [T("TÂY MẤT 9", 330, 110, 52, TSC), T("ĐÔNG MẤT 13", 960, 110, 52, HDC)], cal=35),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("LÚA, 22 TUỔI", 640, 90, 56, WHITE)], cal=35)],
    # 24
    [S(village("HD", "sad", "sunset", 14, 14), [T("LÀNG HIỆN ĐẠI LỤI DẦN", 640, 100, 50, HDC)]),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("ĐÁ QUA ĐỜI, 65 TUỔI", 640, 90, 50, TSC), T("9 CON • 42 CHÁU", 640, 200, 44, WHITE, angle=3)], cal=42)],
    # 25
    [S(prop(lambda c: phone(c, 640, 330, 1.2), "night", False), [T("CHỈ CÒN LÀ CHUYỆN KỂ", 640, 90, 50, YELLOW)], cal=43)],
    # 26
    [S(split(18, 14, "sad", "sad", "dry"), [T("72%", 330, 110, 60, TSC), T("67%", 960, 110, 60, HDC)], cal=45),
     S(prop(lambda c: clash(c, 640, 520), "storm"), [T("TÂY MẤT 2 • ĐÔNG MẤT 5", 640, 90, 48, RED, WHITE)], cal=45)],
    # 27
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("MINH QUA ĐỜI, 68 TUỔI", 640, 90, 48, HDC), T("7 CON • 15 CHÁU", 640, 200, 44, WHITE, angle=3)], cal=45),
     S(plain(CREAM), [], big=("42 vs 15", "SỐ CHÁU CỦA ĐÁ VÀ MINH"))],
    # 28
    [S(prop(lambda c: clash(c, 640, 520), "storm"), [T("XUNG ĐỘT LẦN 3", 640, 90, 52, RED, WHITE)], cal=54),
     S(split(34, 10, "smile", "sad"), [T("254", 330, 110, 64, TSC), T("88", 960, 110, 64, HDC)], cal=54)],
    # 29
    [S(plain(CREAM), [], big=("28%", "DÒNG MÁU HIỆN ĐẠI NĂM 54")),
     S(plain(DARK), [T("NHƯNG TÔI KHÔNG DỪNG LẠI", 640, 360, 58, YELLOW)])],
    # 30
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("NGƯỜI ĐỔ BỘ CUỐI CÙNG", 640, 90, 50, WHITE)], cal=63)],
    # 31 hồi sinh
    [S(plain(DARK), [T("CHƯA KẾT THÚC", 640, 360, 66, YELLOW)], w=0.6),
     S(prop(lambda c: (sea(c, 380), boat(c, 640, 470, 1.4))), [T("THUYỀN ĐỘC MỘC", 640, 90, 52, HDC)], cal=68, w=1.4)],
    # 32
    [S(mapf(70), [T("500 NGƯỜI", 640, 80, 56, YELLOW)], cal=70),
     S(prop(lambda c: (duo(c, gap=95, s=120, seeds=(80, 81)), heart(c, 640, 330, 1.2))), [T("CHỒNG VỀ LÀNG VỢ", 640, 90, 52, PURPLE, WHITE)])],
    # 33
    [S(mapf(90), [T("NĂM 90: 603 vs 208", 640, 80, 52, YELLOW)], cal=90),
     S(mapf(125), [T("NĂM 125: 498 vs 557", 640, 80, 52, GREEN)], cal=125)],
    # 34
    [S(prop(lambda c: board(c, 640, 330)), [T("CHỮ VIẾT", 640, 90, 56, HDC)], cal=114),
     S(plain(DARK), [T("BƯỚC NGOẶT", 640, 360, 70, YELLOW)])],
    # 35
    [S(mapf(117), [T("1.000 NGƯỜI", 640, 80, 56, YELLOW)], cal=117),
     S(mapf(133), [T("HỢP NHẤT", 640, 80, 60, GREEN)], cal=133)],
    # 36
    [S(prop(lambda c: grave(c, 640, 560, 1.2), "sunset"), [T("SÓC, 36 TUỔI", 640, 90, 52, PURPLE, WHITE), T("4 CON • 18 CHÁU", 640, 200, 44, WHITE, angle=3)], cal=67),
     S(prop(lambda c: one(c, "HD", 640, 660, 140, "smile", 46)), [T("KHANG: 74 TUỔI", 640, 100, 52, HDC)])],
    # 37
    [S(prop(lambda c: terraces(c, 640, 600), "day", False), [T("THỦY LỢI", 640, 90, 56, BLUE)], cal=161),
     S(prop(lambda c: (field(c, 430))), [T("LỊCH MÙA VỤ", 640, 90, 56, GREEN)], cal=173),
     S(mapf(190), [T("2.000 NGƯỜI", 640, 80, 56, YELLOW)], cal=190)],
    # 38
    [S(mapf(199), [T("ĐỈNH: 2.607 NGƯỜI", 640, 80, 54, RED, WHITE)], cal=199),
     S(prop(lambda c: leaf(c, 640, 300, 2.4)), [T("TRỒNG LẠI RỪNG", 640, 90, 52, GREEN), T("QUÁ MUỘN", 900, 480, 48, RED, WHITE, 6)], cal=199),
     S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("RỪNG CÒN DƯỚI 15%", 640, 90, 52, RED, WHITE)], cal=202)],
    # 39
    [S(prop(lambda c: school(c, 640, 560)), [T("TRƯỜNG HỌC", 640, 90, 56, GREEN)], cal=217),
     S(prop(lambda c: (sea(c, 380), boat(c, 640, 520, 1.2, sail=True))), [T("THUYỀN BUỒM", 640, 90, 54, BLUE)], cal=248),
     S(prop(lambda c: (sea(c, 300), boat(c, 400, 500, 0.9, True), boat(c, 850, 560, 1.0, True)), "sunset", False), [T("35 NGƯỜI RỜI ĐẢO", 640, 90, 52, YELLOW)], cal=277)],
    # 40
    [S(prop(lambda c: clash(c, 640, 520), "night"), [T("NỘI CHIẾN: 73 NGƯỜI", 640, 90, 50, RED, WHITE)], cal=352),
     S(prop(lambda c: clash(c, 640, 520), "storm"), [T("THÊM 55 NGƯỜI", 640, 90, 52, RED, WHITE)], cal=366)],
    # 41
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("61 CƠN BÃO", 300, 470, 44, WHITE), T("29 HẠN HÁN", 640, 545, 44, YELLOW, angle=3), T("25 TRẬN DỊCH", 980, 470, 44, RED, WHITE)]),
     S(prop(lambda c: (sea(c, 300), boat(c, 300, 480, 0.7, True), boat(c, 640, 520, 0.8, True), boat(c, 980, 470, 0.7, True)), "day", False), [T("5 NỘI CHIẾN • 4 ĐOÀN THUYỀN", 640, 90, 46, BLUE)])],
    # 42 cú lật
    [S(plain(DARK), [T("ĐIỀU THÚ VỊ NHẤT", 640, 360, 62, YELLOW)], w=0.6),
     S(prop(lambda c: (book(c, 400, 300, 0.9), net(c, 900, 330, 0.8))), [T("HIỂU BIẾT ≈ NGƯỜI HIỆN ĐẠI", 640, 90, 44, HDC), T("SINH TỒN > NGƯỜI TIỀN SỬ", 640, 200, 44, TSC, angle=3)], cal=300, w=1.4)],
    # 43
    [S(beach_crowd("HD", "smile", "sunset", 24, 20, 0.1), [T("ĐÔI TAY TIỀN SỬ", 400, 110, 48, TSC), T("CÁI ĐẦU HIỆN ĐẠI", 900, 210, 48, HDC, angle=4)])],
    # 44
    [S(mapf(1000), [T("NĂM 1.000: 2.071 NGƯỜI", 640, 80, 50, YELLOW)], cal=1000),
     S(plain(CREAM), [], big=("54% / 46%", "DÒNG MÁU TIỀN SỬ / HIỆN ĐẠI"))],
    # 45 60 lần
    [S(plain(DARK), [T("CHẠY THÊM 60 LẦN", 640, 360, 66, YELLOW)]),
     S(plain(CREAM), [], big=("60/60", "LẦN HAI LÀNG HỢP NHẤT"))],
    # 46
    [S(prop(teach), [T("58 LẦN: TIỀN SỬ DẠY NGHỀ", 640, 90, 48, TSC)]),
     S(plain(CREAM), [], big=("53/60", "LẦN TIỀN SỬ CHIẾM ĐA SỐ DÒNG MÁU"))],
    # 47
    [S(plain(CREAM), [], big=("94% ↔ 12%", "DÒNG MÁU HIỆN ĐẠI: CAO NHẤT ↔ THẤP NHẤT")),
     S(plain(CREAM), [], big=("35%", "TRUNG VỊ CỦA NGƯỜI HIỆN ĐẠI"))],
    # 48
    [S(prop(lambda c: book(c, 640, 280, 1.1)), [T("KIẾN THỨC = TƯƠNG LAI", 640, 90, 50, HDC)]),
     S(village("TS", "smile", "sunset", 20, 15, fire=True), [T("SỐNG SÓT = HÔM NAY", 640, 100, 50, TSC)])],
    # 49
    [S(prop(lambda c: duo(c, s=140, gap=220, seeds=(50, 54))), [T("THEO ĐÁ HAY MINH?", 640, 100, 58, YELLOW), T("BÌNH LUẬN NGAY", 640, 215, 44, RED, WHITE, 3)])],
]
assert len(SHOTS) == 50, len(SHOTS)

ANCH = {0: [None, "100 người hiện đại", "Không điện"], 1: [None, "Người tiền sử,"], 2: [None, "có tới 53", "Chuyện gì"],
        3: [None, "Nhóm người tiền sử", "Họ cực giỏi"], 4: [None, "Nhóm người hiện đại", "Họ biết nhiều"],
        5: [None, "Rừng và cá"], 6: [None, "Bão,", "Mọi sự kiện"], 8: [None, "Ở bờ đông", "Hai người cùng"],
        9: [None, "Làng tiền sử có"], 10: [None, "Còn bé gái"], 11: [None, "Năm thứ 8", "Năm thứ 10"],
        12: [None, "Vậy ai đông"], 13: [None, "Người tiền sử ra rừng"], 14: [None, "rồi năm 18", "Từ năm 10"],
        15: [None, "Không ai biết"], 16: [None, "Rồi năm 23"], 17: [None, "Những người từng"], 18: [None, "rồi trồng"],
        20: [None, "Một cô dâu", "Chú rể"], 21: [None, "Năm 31"], 22: [None, "Nhưng năm 35"], 23: [None, "Và một trong"],
        24: [None, "Năm 42"], 26: [None, "Lại một trận"], 27: [None, "chưa bằng"], 28: [None, "Làng hiện đại chỉ"],
        29: [None, "Nếu dừng"], 31: [None, "Năm 68"], 32: [None, "Theo luật"], 33: [None, "còn bờ đông tăng"],
        34: [None, "Từ đây"], 35: [None, "Năm 133"], 36: [None, "Khang, cha"], 37: [None, "lịch mùa vụ", "Năm 190, đảo"],
        38: [None, "Cùng năm đó", "Năm 202"], 39: [None, "Năm 248", "và năm 277"], 40: [None, "Chỉ 14 năm"],
        41: [None, "5 cuộc nội chiến"], 42: [None, "Đến năm 300"], 44: [None, "Trong lần chạy"], 45: [None, "Không lần nào"],
        46: [None, "Và 53"], 47: [None, "Tính trung vị"], 48: [None, "Nhưng để có"]}
for k, v in ANCH.items():
    assert len(v) == len(SHOTS[k]), k
