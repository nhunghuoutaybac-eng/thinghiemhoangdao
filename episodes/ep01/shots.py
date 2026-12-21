"""Danh sách cảnh cho tập 1, khớp 34 câu lời đọc. Mỗi câu -> 1-3 cảnh.
Một cảnh = (hàm vẽ nền cairo, danh sách nhãn, năm trên thẻ lịch, số lớn)."""
import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "render"))
from art import *
from props import *

BLUE = (80, 200, 240); ORANGE = (250, 140, 60); YELLOW = (255, 205, 60); RED = (235, 80, 80)
GREEN = (110, 210, 110); WHITE = (255, 255, 255); PURPLE = (170, 140, 240)


def T(text, x, y, size=46, bg=YELLOW, fg=(40, 30, 30), angle=-3):
    return dict(text=text, x=x, y=y, size=size, bg=bg, fg=fg, angle=angle)


# ---------- các nền ----------
def beach_crowd(kind="GZ", mood="smile", skyk="day", n=60, seed=1, hats=0.2):
    def f(c):
        if skyk == "day": sky(c); sun(c, 1120, 110, 50); cloud(c, 160, 110, 30)
        elif skyk == "sunset": sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65)); sun(c, 1120, 120, 55)
        elif skyk == "storm": sky(c, (0.40, 0.44, 0.50), (0.58, 0.62, 0.66))
        elif skyk == "dry": sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72)); sun(c, 1100, 120, 70)
        sea(c, 380); beach(c, 470)
        palm(c, 90, 500, 230, -0.15); palm(c, 1190, 520, 260, 0.12)
        crowd(c, 170, 1110, 470, 640, n, 62, random.Random(seed), kind, mood, hats)
    return f


def village(kind="8X", mood="smile", skyk="sunset", n=40, seed=5, hats=0.5):
    def f(c):
        if skyk == "sunset": sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65)); sun(c, 180, 120, 55)
        elif skyk == "day": sky(c); sun(c, 180, 110, 50)
        elif skyk == "dry": sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72)); sun(c, 180, 120, 70)
        elif skyk == "night": sky(c, (0.10, 0.14, 0.30), (0.22, 0.26, 0.45))
        hill(c, 900, 470, 900, 260); hill(c, 300, 470, 700, 180, (0.40, 0.70, 0.36))
        beach(c, 470)
        hut(c, 200, 520, 1.0); hut(c, 1100, 510, 0.85)
        if n:
            crowd(c, 380, 1000, 480, 640, n, 66, random.Random(seed), kind, mood, hats)
    return f


def split(nl=30, nr=30, moodl="smile", moodr="smile", skyk="day"):
    def f(c):
        sky(c) if skyk == "day" else sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65))
        sea(c, 400); beach(c, 480)
        c.set_source_rgb(*OUT); c.set_line_width(6); c.move_to(W / 2, 0); c.line_to(W / 2, H); c.stroke()
        if nl: crowd(c, 60, 580, 490, 640, nl, 58, random.Random(11), "GZ", moodl, 0.2)
        if nr: crowd(c, 700, 1220, 490, 640, nr, 58, random.Random(12), "8X", moodr, 0.5)
    return f


def mapf(year):
    def f(c):
        island_map(c, year)
    return f


def prop(fn, skyk="day", ground=True, extra=None):
    def f(c):
        if skyk == "day": sky(c); sun(c, 1120, 110, 50); cloud(c, 140, 100, 28)
        elif skyk == "sunset": sky(c, (0.98, 0.72, 0.45), (1.0, 0.88, 0.65))
        elif skyk == "night": sky(c, (0.10, 0.14, 0.30), (0.22, 0.26, 0.45))
        elif skyk == "storm": sky(c, (0.40, 0.44, 0.50), (0.58, 0.62, 0.66))
        elif skyk == "dry": sky(c, (0.98, 0.82, 0.55), (1.0, 0.92, 0.72)); sun(c, 1100, 120, 70)
        if ground:
            hill(c, 1000, 520, 800, 200); beach(c, 520)
        fn(c)
        if extra: extra(c)
    return f


def plain(rgb):
    def f(c):
        c.set_source_rgb(*rgb); c.paint()
    return f


def two_people(c, x=640, y=640, kinds=("GZ", "8X"), mood="smile", s=110, gap=110):
    person(c, x - gap, y, s, random.Random(21), kinds[0], mood, None)
    person(c, x + gap, y, s, random.Random(22), kinds[1], mood, "non" if kinds[1] == "8X" else None)


def teach(c):
    rack_free = lambda: None
    net(c, 640, 420, 0.9)
    person(c, 380, 680, 120, random.Random(31), "8X", "smile", "non")
    person(c, 900, 680, 110, random.Random(32), "GZ", "smile", None)


# ---------- shot list: mỗi phần tử là danh sách cảnh cho một câu ----------
def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)


SHOTS = [
    # 0 mở đầu
    [S(beach_crowd("GZ", seed=1), [T("100 GEN Z", 640, 95, 64, BLUE), T("BỜ TÂY", 1040, 230, 36, WHITE, angle=4)]),
     S(village("8X", skyk="day", seed=2), [T("100 NGƯỜI 8X", 640, 95, 64, ORANGE), T("BỜ ĐÔNG", 1040, 230, 36, WHITE, angle=4)]),
     S(prop(lambda c: None, "night", True, lambda c: two_people(c, mood="flat")), [T("KHÔNG ĐIỆN", 330, 150, 46, RED, WHITE), T("KHÔNG ĐIỆN THOẠI", 900, 260, 40, RED, WHITE, 4)])],
    # 1
    [S(mapf(1), [T("MÔ PHỎNG 1.000 NĂM", 640, 80, 56, YELLOW)]),
     S(plain((0.12, 0.10, 0.12)), [T("1 LÀNG BIẾN MẤT", 640, 330, 62, RED, WHITE, -4)], cal=44)],
    # 2
    [S(mapf(400), [T("NĂM 400", 640, 80, 56, YELLOW)]),
     S(plain((0.98, 0.94, 0.85)), [], big=("100%", "MANG DÒNG MÁU LÀNG ĐÃ MẤT")),
     S(plain((0.12, 0.10, 0.12)), [T("CHUYỆN GÌ ĐÃ XẢY RA?", 640, 360, 60, YELLOW)])],
    # 3 luật chơi
    [S(plain((0.98, 0.94, 0.85)), [T("LUẬT CHƠI", 640, 340, 80, YELLOW)], w=0.6),
     S(split(28, 28), [T("GEN Z: 16–29 TUỔI", 330, 110, 40, BLUE), T("8X: 37–46 TUỔI", 960, 110, 40, ORANGE)], w=1.4),
     S(village("8X", skyk="day", seed=6), [T("ĐI RỪNG", 230, 120, 42, GREEN), T("ĐÁNH CÁ", 640, 90, 42, BLUE, angle=3), T("DỰNG NHÀ", 1050, 130, 42, YELLOW), T("BIẾT ĐỂ DÀNH", 640, 230, 40, WHITE)], w=1.4)],
    # 4
    [S(beach_crowd("GZ", seed=7, n=40), [T("KỸ NĂNG: THẤP HƠN", 400, 110, 42, RED, WHITE), T("HỌC: NHANH HƠN", 880, 200, 42, GREEN, angle=4)]),
     S(prop(lambda c: (hill(c, 640, 520, 1400, 300), palm(c, 300, 520, 200), palm(c, 950, 520, 240, 0.1)), "day", True), [T("RỪNG", 300, 130, 44, GREEN), T("BIỂN", 640, 90, 44, BLUE, angle=3), T("ĐẤT TRỒNG", 980, 140, 44, YELLOW)])],
    # 5
    [S(prop(lambda c: (fish(c, 450, 300, 1.4), leaf(c, 820, 300, 1.8))), [T("TỰ HỒI PHỤC", 640, 110, 48, GREEN)]),
     S(prop(lambda c: (storm_cloud(c, 400, 230), virus(c, 950, 300, 0.9)), "storm"), [T("BÃO", 300, 90, 44, WHITE), T("HẠN HÁN", 640, 90, 44, YELLOW, angle=3), T("DỊCH BỆNH", 980, 90, 44, RED, WHITE)])],
    # 6
    [S(mapf(1), [T("KHÔNG DÀN DỰNG", 640, 80, 54, WHITE)])],
    # 7 năm 1-6
    [S(prop(lambda c: two_people(c, mood="smile", s=120)), [T("EM BÉ ĐẦU TIÊN", 640, 110, 50, PURPLE, WHITE)], cal=1),
     S(split(30, 26), [T("116 NGƯỜI", 330, 110, 48, BLUE), T("101 NGƯỜI", 960, 110, 48, ORANGE)]),
     S(prop(lambda c: virus(c, 640, 300, 1.2), "storm", True), [T("DỊCH BỆNH", 640, 90, 56, RED, WHITE)], cal=6)],
    # 8
    [S(beach_crowd("GZ", "sad", "dry", n=40, seed=8), [T("LƯƠNG THỰC: 64%", 640, 100, 52, RED, WHITE)], cal=6),
     S(plain((0.98, 0.94, 0.85)), [], big=("250 → 194", "DÂN SỐ CẢ ĐẢO TRONG MỘT NĂM"))],
    # 9
    [S(prop(lambda c: net(c, 640, 330, 1.3)), [T("LƯỚI VÀ BẪY CÁ", 640, 90, 52, BLUE)]),
     S(prop(lambda c: (palm(c, 640, 560, 300), two_people(c, gap=330, s=110)), "day", True), [T("CHẠM MẶT LẦN ĐẦU", 640, 90, 52, YELLOW)], cal=6)],
    # 10
    [S(prop(lambda c: two_people(c, gap=200, s=120)), [T("TRAO ĐỔI", 640, 100, 56, GREEN)]),
     S(prop(lambda c: rack(c, 640, 560)), [T("PHƠI KHÔ, XÔNG KHÓI", 640, 90, 48, YELLOW)], cal=12)],
    # 11
    [S(prop(lambda c: pot(c, 640, 520)), [T("THUỐC THẢO DƯỢC", 640, 90, 50, GREEN)], cal=16),
     S(prop(lambda c: pot(c, 640, 520)), [T("GEN Z CŨNG LÀM ĐƯỢC", 640, 90, 48, BLUE)], cal=17)],
    # 12
    [S(prop(teach), [T("8X DẠY NGHỀ CHO GEN Z", 640, 90, 50, ORANGE)], cal=17, w=1.5)],
    # 13
    [S(village("8X", skyk="sunset", n=20, seed=9), [T("BÀI HỌC SỐNG LÂU HƠN HỌ", 640, 100, 44, WHITE)])],
    # 14 làng 8x lụi tàn
    [S(village("8X", "flat", "sunset", 30, 10), [T("KHÔNG THIẾU KỸ NĂNG", 640, 100, 46, WHITE)]),
     S(plain((0.12, 0.10, 0.12)), [T("THUA VÌ THỜI GIAN", 640, 360, 64, RED, WHITE)]),
     S(village("8X", "flat", "sunset", 16, 11, 0.6), [T("PHỤ NỮ: TỪ 37 TUỔI", 640, 100, 46, ORANGE), T("RẤT ÍT EM BÉ", 640, 200, 42, WHITE, angle=3)])],
    # 15
    [S(split(32, 18, "smile", "sad"), [T("123", 330, 110, 60, BLUE), T("64", 960, 110, 60, ORANGE)], cal=20),
     S(village("8X", "sad", "dry", 14, 12), [T("LƯƠNG THỰC: 62%", 640, 100, 52, RED, WHITE)], cal=27)],
    # 16
    [S(prop(lambda c: (two_people(c, gap=95, s=120), heart(c, 640, 330, 1.3))), [T("ĐÁM CƯỚI ĐẦU TIÊN", 640, 90, 52, PURPLE, WHITE)], cal=27),
     S(village("8X", "sad", "sunset", 9, 13), [T("CÒN 9 NGƯỜI", 640, 100, 56, RED, WHITE)], cal=40)],
    # 17
    [S(prop(lambda c: grave(c, 640, 560, 1.3), "sunset"), [T("NGƯỜI 8X CUỐI CÙNG", 640, 90, 48, ORANGE)], cal=44),
     S(village("8X", n=0, skyk="night"), [T("BỜ ĐÔNG BỎ TRỐNG", 640, 100, 50, WHITE)])],
    # 18
    [S(plain((0.98, 0.94, 0.85)), [], big=("7 NGƯỜI", "MANG DÒNG MÁU 8X"))],
    # 19
    [S(prop(lambda c: field(c, 430)), [T("KHOAI MÔN VÀ KÊ", 640, 90, 50, GREEN)], cal=42),
     S(prop(lambda c: (sea(c, 380), boat(c, 640, 470, 1.4))), [T("THUYỀN ĐỘC MỘC", 640, 90, 50, BLUE)], cal=63),
     S(prop(lambda c: grave(c, 640, 560, 1.3), "night"), [T("NGƯỜI GEN Z CUỐI CÙNG", 640, 90, 46, BLUE)], cal=63)],
    # 20
    [S(plain((0.12, 0.10, 0.12)), [T("KHÔNG AI CÒN NHỚ ĐIỆN THOẠI", 640, 360, 52, YELLOW)]),
     S(prop(lambda c: board(c, 640, 330)), [T("CHỮ VIẾT", 640, 90, 56, YELLOW)], cal=84),
     S(mapf(86), [T("500 NGƯỜI", 640, 80, 56, YELLOW)], cal=86)],
    # 21
    [S(prop(lambda c: terraces(c, 640, 600), "day", False), [T("THỦY LỢI", 640, 90, 56, BLUE)], cal=100),
     S(mapf(111), [T("1.000 NGƯỜI", 640, 80, 56, YELLOW)], cal=111)],
    # 22 bùng nổ
    [S(mapf(136), [T("2.000 NGƯỜI", 640, 80, 56, YELLOW)], cal=136),
     S(prop(lambda c: (school(c, 640, 560))), [T("TRƯỜNG HỌC", 640, 90, 54, GREEN)], cal=148),
     S(mapf(148), [T("ĐỈNH: 2.733 NGƯỜI", 640, 80, 54, RED, WHITE)], cal=148)],
    # 23
    [S(prop(lambda c: (leaf(c, 640, 300, 2.4))), [T("TRỒNG LẠI RỪNG", 640, 90, 52, GREEN), T("QUÁ MUỘN", 900, 480, 48, RED, WHITE, 6)], cal=135),
     S(prop(clash_scene := (lambda c: clash(c, 640, 520)), "storm"), [T("NỘI CHIẾN: 62 NGƯỜI", 640, 90, 50, RED, WHITE)], cal=151)],
    # 24
    [S(prop(lambda c: [stump(c, 200 + i * 130, 560 + (i % 2) * 40, 1.0) for i in range(8)], "dry"), [T("RỪNG CÒN DƯỚI 15%", 640, 90, 52, RED, WHITE)], cal=153),
     S(prop(lambda c: (sea(c, 380), boat(c, 640, 520, 1.2, sail=True))), [T("THUYỀN BUỒM", 640, 90, 54, BLUE)], cal=171)],
    # 25
    [S(prop(lambda c: (sea(c, 300), boat(c, 400, 500, 0.9, True), boat(c, 850, 560, 1.0, True)), "sunset", False), [T("64 NGƯỜI RỜI ĐẢO", 640, 90, 52, YELLOW)], cal=216)],
    # 26
    [S(mapf(500), [T("~2.300 NGƯỜI", 640, 80, 54, YELLOW)]),
     S(prop(lambda c: (sea(c, 300), boat(c, 300, 480, 0.7, True), boat(c, 640, 520, 0.8, True), boat(c, 980, 470, 0.7, True)), "day", False), [T("5 ĐOÀN THUYỀN", 640, 90, 54, BLUE)])],
    # 27
    [S(prop(lambda c: storm_cloud(c, 640, 230, 1.1), "storm"), [T("58 CƠN BÃO", 300, 470, 44, WHITE), T("23 HẠN HÁN", 640, 545, 44, YELLOW, angle=3), T("22 TRẬN DỊCH", 980, 470, 44, RED, WHITE)]),
     S(prop(lambda c: clash(c, 640, 520), "night"), [T("NĂM 972: 116 NGƯỜI", 640, 90, 50, RED, WHITE)], cal=972)],
    # 28 cú lật
    [S(plain((0.12, 0.10, 0.12)), [T("ĐIỀU THÚ VỊ NHẤT", 640, 360, 62, YELLOW)], w=0.6),
     S(plain((0.98, 0.94, 0.85)), [], big=("7 → 14% → 79%", "NĂM 44 → 100 → 200")),
     S(plain((0.98, 0.94, 0.85)), [], big=("100%", "NĂM 400: AI CŨNG CÓ TỔ TIÊN 8X"), w=1.3)],
    # 29
    [S(mapf(1000), [T("NĂM 1.000: 2.303 NGƯỜI", 640, 80, 50, YELLOW)], cal=1000),
     S(plain((0.98, 0.94, 0.85)), [], big=("3,8%", "DÒNG MÁU 8X TRONG MỖI NGƯỜI"))],
    # 30
    [S(plain((0.12, 0.10, 0.12)), [T("CHẠY 60 LẦN", 640, 360, 70, YELLOW)]),
     S(split(30, 8, "smile", "sad"), [T("GEN Z: 0 LẦN TUYỆT DIỆT", 330, 110, 34, BLUE), T("8X: 45 LẦN", 960, 110, 40, ORANGE)])],
    # 31
    [S(plain((0.98, 0.94, 0.85)), [], big=("18/60", "DÒNG MÁU 8X CÒN ĐẾN NĂM 1.000")),
     S(mapf(300), [T("HỢP NHẤT: ~2.300 NGƯỜI", 640, 80, 50, GREEN)])],
    # 32
    [S(split(14, 10), [T("TÁCH BIỆT: ~1.200", 640, 100, 52, RED, WHITE)]),
     S(beach_crowd("8X", "smile", "sunset", 60, 40, 0.3), [T("NGƯỜI THẮNG: AI CHỊU SỐNG CHUNG", 640, 100, 40, YELLOW)], w=1.3)],
    # 33
    [S(beach_crowd("GZ", "smile", "day", 50, 41), [T("BÌNH LUẬN CẶP TIẾP THEO!", 640, 100, 48, YELLOW), T("ĐĂNG KÝ KÊNH", 640, 210, 44, RED, WHITE, 3)])],
]
assert len(SHOTS) == 34

# điểm neo: cảnh thứ j bắt đầu khi lời đọc tới cụm chữ này
ANCH = {0: [None, "100 người 8x", "Không điện"], 1: [None, "Đến năm 44"], 2: [None, "mọi người", "Chuyện gì"],
        3: [None, "Nhóm Gen Z", "Người 8x giỏi"], 4: [None, "Hòn đảo có"], 5: [None, "Bão"],
        7: [None, "Làng Gen Z lên", "Nhưng năm thứ 6"], 8: [None, "Dân số cả đảo"], 9: [None, "Và trong lúc"],
        10: [None, "Năm 12"], 11: [None, "Một năm sau"], 14: [None, "Họ thua", "Khi đổ bộ"], 15: [None, "Năm 27"],
        16: [None, "Năm 40"], 17: [None, "Bờ đông"], 19: [None, "Năm 63, họ", "Cũng năm 63"], 20: [None, "Năm 84", "Năm 86"],
        21: [None, "Năm 111"], 22: [None, "Năm 148", "đạt đỉnh"], 23: [None, "Năm 151"], 24: [None, "Năm 171"],
        26: [None, "Tổng cộng"], 27: [None, "Cuộc nội chiến đẫm"], 28: [None, "Năm 44", "Đến năm 400"], 29: [None, "Mỗi người"],
        30: [None, "Làng 8x tuyệt"], 31: [None, "Nhưng có"], 32: [None, "Vậy nên"]}
for k, v in ANCH.items():
    assert len(v) == len(SHOTS[k]), k
