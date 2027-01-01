"""Danh sách cảnh cho thí nghiệm 14 "Sẽ ra sao nếu bạn BẤT TỬ?", khớp 47 câu lời đọc (seed 1, run.json + stats.json + batch.json)."""
import random, json, math
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "render"))
from art import *
from props import *

BLUE = (80, 200, 240); YELLOW = (255, 205, 60); RED = (235, 80, 80); GREEN = (110, 210, 110)
WHITE = (255, 255, 255); GOLD = (255, 200, 40); PURPLE = (200, 150, 240)
DARK = (0.12, 0.10, 0.12); CREAM = (0.98, 0.94, 0.85); NIGHT = (0.13, 0.11, 0.20)
RUN = json.load(open(os.path.join(HERE, "run.json")))
ST = json.load(open(os.path.join(HERE, "stats.json")))
BT = json.load(open(os.path.join(HERE, "batch.json")))
YRS = RUN["years"]; EV = RUN["events"]
CRI = set(RUN["crisis_years"]); RSK = set(RUN["risk_years"])
FDIE = [e["y"] for e in EV if e["k"] == "friend_dies"]
CAL_LABEL = "NĂM"
C_TXT = (0.82, 0.84, 0.92); C_DIM = (0.55, 0.58, 0.68); C_YOU = (1.0, 0.78, 0.25); C_MED = (0.55, 0.75, 0.95); C_F = (0.95, 0.55, 0.65)


def T(text, x, y, size=46, bg=YELLOW, fg=(40, 30, 30), angle=-3):
    return dict(text=text, x=x, y=y, size=size, bg=bg, fg=fg, angle=angle)


def S(bg, tags=(), cal=None, big=None, w=1.0):
    return dict(bg=bg, tags=list(tags), cal=cal, big=big, w=w)


def plain(rgb):
    def f(c):
        c.set_source_rgb(*rgb); c.paint()
    return f


def B(a, b, w=1.0, cal=None):
    return S(plain(CREAM), [], cal=cal, big=(a, b), w=w)


def D(a, b=None, col=YELLOW, w=1.0):
    tg = [T(a, 640, 340 if b else 360, 54, col)]
    if b:
        tg.append(T(b, 640, 450, 40, WHITE, angle=3))
    return S(plain(DARK), tg, w=w)


def lab(c, text, x, y, col, size=24, center=False, right=False):
    c.select_font_face("Montserrat", 0, 1); c.set_font_size(size)
    ext = c.text_extents(text)
    if center: x -= ext[4] / 2
    if right: x -= ext[4]
    c.set_source_rgb(*col); c.move_to(x, y); c.show_text(text)


def hdr(text, col, sub):
    tg = [T(text, 560, 105, 46, col)]
    if sub: tg.append(T(sub, 560, 180, 34, WHITE, angle=3))
    return tg


# ---------- phong cảnh ----------
def town(fn=None, dusk=False):
    def f(c):
        if dusk: sky(c, (0.35, 0.30, 0.55), (0.95, 0.62, 0.50))
        else: sky(c, (0.60, 0.82, 0.98), (0.90, 0.95, 1.0))
        sun(c, 1120, 110, 50); cloud(c, 170, 110, 30)
        hill(c, 980, 470, 900, 220, (0.55, 0.76, 0.50))
        rr(c, -20, 480, 1320, 260, 0); fill_stroke(c, (0.82, 0.80, 0.76), 0.01)
        for x, s in ((110, 0.8), (1190, 0.9)): hut(c, x, 500, s)
        if fn: fn(c)
    return f


def one(c, seed, x=640, y=690, s=140, mood="smile", kind="HD"):
    person(c, x, y, s, random.Random(seed), kind, mood, None)


def you(c, x=640, y=690, s=140, mood="smile"): one(c, 7, x, y, s, mood, "HD")
def lan(c, x=640, y=690, s=140, mood="smile"): one(c, 21, x, y, s, mood, "TK")
def friend(c, k, x, y, s=110, mood="smile"): one(c, 100 + k, x, y, s, mood, ("GZ", "ND", "VP", "HG", "HN", "TK")[k % 6])


def stone(c, x, y, s=1.0):
    """bia đá trơn (không biểu tượng tôn giáo)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-45, 60); c.line_to(-45, -20); c.arc(0, -20, 45, math.pi, 0); c.line_to(45, 60); c.close_path()
    fill_stroke(c, (0.70, 0.70, 0.76), 5)
    rr(c, -60, 55, 120, 16, 5); fill_stroke(c, (0.55, 0.55, 0.60), 4)
    c.restore()


def coins(c, x, y, n, s=1.0):
    for k in range(n):
        c.save(); c.translate(x, y - k * 14 * s); c.scale(1, 0.35)
        c.arc(0, 0, 44 * s, 0, 6.2832); c.restore(); fill_stroke(c, (1.0, 0.80, 0.25), 3)


def hourglass(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -70, -110, 140, 18, 6); fill_stroke(c, (0.55, 0.38, 0.25), 4)
    rr(c, -70, 92, 140, 18, 6); fill_stroke(c, (0.55, 0.38, 0.25), 4)
    c.move_to(-55, -92); c.line_to(55, -92); c.line_to(8, 0); c.line_to(55, 92); c.line_to(-55, 92); c.line_to(-8, 0); c.close_path()
    fill_stroke(c, (0.85, 0.93, 1.0), 4)
    c.move_to(-30, 92); c.line_to(30, 92); c.line_to(0, 50); c.close_path(); c.set_source_rgb(0.95, 0.80, 0.45); c.fill()
    c.restore()


def ring(n, ages=True, lanon=False):
    """bạn ở giữa, n bạn thân xung quanh"""
    def f(c):
        you(c, 640, 640, 150)
        pos = [(300, 600), (980, 600), (420, 430), (860, 430), (200, 700), (1080, 700)]
        for k in range(n):
            x, y = pos[k]
            if k == 0 and lanon: lan(c, x, y + 60, 110)
            else: friend(c, k, x, y + 60, 105)
            heart(c, x, y - 80, 0.5)
    return f


# ---------- biểu đồ ----------
X0, X1, Y0, Y1 = 150, 1040, 250, 600


def frame(c, y0, y1, title):
    c.set_source_rgb(*NIGHT); c.paint()
    c.set_source_rgb(0.35, 0.38, 0.50); c.set_line_width(3); c.move_to(X0, Y0 - 10); c.line_to(X0, Y1); c.line_to(X1 + 10, Y1); c.stroke()
    lab(c, f"NĂM {y0 + 1}", X0, Y1 + 30, C_DIM, 16); lab(c, f"NĂM {y1}", X1, Y1 + 30, C_DIM, 16, right=True)
    lab(c, title, X0, Y0 - 20, C_DIM, 18)


def wchart(y1, y0=0, marks=True):
    """tài sản (thang log) của bạn vs người ở mức giữa; vạch xám = khủng hoảng, chấm đỏ = rủi ro riêng của bạn"""
    def f(c):
        frame(c, y0, y1, "TÀI SẢN (ĐỒNG VÀNG, THANG LOG)")
        seg = YRS[y0:y1]
        lo, hi = 0.2, max(3.0, max(x['w'] for x in seg) * 1.4, max(x['med'] for x in seg) * 1.4)
        L0, L1 = math.log10(lo), math.log10(hi)
        sx = lambda y: X0 + (X1 - X0) * (y - y0 - 1) / max(y1 - y0 - 1, 1)
        sy = lambda v: Y1 - (Y1 - Y0) * (math.log10(max(v, lo)) - L0) / (L1 - L0)
        for p in range(-1, 5):
            v = 10 ** p
            if lo <= v <= hi:
                c.set_source_rgb(0.25, 0.26, 0.36); c.set_line_width(1); c.move_to(X0, sy(v)); c.line_to(X1, sy(v)); c.stroke()
                lab(c, f"{v:g}".replace(".", ","), X0 - 10, sy(v) + 6, C_DIM, 15, right=True)
        if marks:
            for y in range(y0 + 1, y1 + 1):
                if y in CRI:
                    c.rectangle(sx(y) - 2, Y0, 4, Y1 - Y0); c.set_source_rgba(0.7, 0.7, 0.8, 0.35); c.fill()
        for key, col, lw in (("med", C_MED, 4), ("w", C_YOU, 6)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            for k, x in enumerate(seg):
                (c.move_to if k == 0 else c.line_to)(sx(x['y']), sy(x[key]))
            c.stroke()
        if marks:
            for x in seg:
                if x['y'] in RSK:
                    c.arc(sx(x['y']), sy(x['w']), 9, 0, 6.2832); fill_stroke(c, (0.95, 0.35, 0.35), 3)
        lx = 1065
        for k, (t, col) in enumerate((("BẠN", C_YOU), ("NGƯỜI Ở MỨC GIỮA", C_MED))):
            c.rectangle(lx, 300 + k * 40 - 14, 22, 8); c.set_source_rgb(*col); c.fill(); lab(c, t, lx + 30, 300 + k * 40, C_TXT, 15)
        c.arc(lx + 11, 390, 8, 0, 6.2832); fill_stroke(c, (0.95, 0.35, 0.35), 2); lab(c, "RỦI RO RIÊNG", lx + 30, 396, C_TXT, 15)
        c.rectangle(lx + 8, 420, 6, 24); c.set_source_rgba(0.7, 0.7, 0.8, 0.6); c.fill(); lab(c, "KHỦNG HOẢNG", lx + 30, 438, C_TXT, 15)
        w = seg[-1]['w']
        lab(c, (f"{w:,.0f}".replace(",", ".") if w >= 10 else f"{w:.1f}".replace(".", ",")) + " ĐỒNG", lx, 520, C_YOU, 26)
    return f


def rchart(y1, y0=0):
    """hạng giàu của bạn trong 101 người (1 ở trên cùng)"""
    def f(c):
        frame(c, y0, y1, "HẠNG GIÀU CỦA BẠN (TRÊN 101 NGƯỜI)")
        seg = YRS[y0:y1]
        sx = lambda y: X0 + (X1 - X0) * (y - y0 - 1) / max(y1 - y0 - 1, 1)
        sy = lambda r: Y0 + (Y1 - Y0) * (r - 1) / 100
        for r in (1, 25, 50, 75, 101):
            c.set_source_rgb(0.25, 0.26, 0.36); c.set_line_width(1); c.move_to(X0, sy(r)); c.line_to(X1, sy(r)); c.stroke()
            lab(c, str(r), X0 - 10, sy(r) + 6, C_DIM, 15, right=True)
        c.set_source_rgb(*C_YOU); c.set_line_width(5)
        for k, x in enumerate(seg):
            (c.move_to if k == 0 else c.line_to)(sx(x['y']), sy(x['rank']))
        c.stroke()
        r = seg[-1]['rank']
        c.arc(sx(seg[-1]['y']), sy(r), 11, 0, 6.2832); fill_stroke(c, (1.0, 0.85, 0.35), 3)
        lab(c, f"HẠNG {r}", 1065, 330, C_YOU, 32)
        lab(c, f"NĂM {seg[-1]['y']}", 1065, 380, C_TXT, 22)
    return f


def fchart(y1, y0=0, opn=True):
    """số bạn thân mỗi năm (cột hồng) + độ mở lòng (đường xanh)"""
    def f(c):
        frame(c, y0, y1, "SỐ BẠN THÂN MỖI NĂM" + (" • ĐỘ MỞ LÒNG" if opn else ""))
        seg = YRS[y0:y1]; n = len(seg)
        cw = (X1 - X0) / n
        sy = lambda v: Y1 - (Y1 - Y0) * v / 6
        for v in (0, 2, 4, 6):
            c.set_source_rgb(0.25, 0.26, 0.36); c.set_line_width(1); c.move_to(X0, sy(v)); c.line_to(X1, sy(v)); c.stroke()
            lab(c, str(v), X0 - 10, sy(v) + 6, C_DIM, 15, right=True)
        for k, x in enumerate(seg):
            if x['nf']:
                c.rectangle(X0 + k * cw, sy(x['nf']), max(cw - (1 if cw > 4 else 0), 0.8), Y1 - sy(x['nf'])); c.set_source_rgb(*C_F); c.fill()
            else:
                c.rectangle(X0 + k * cw, Y1 - 6, max(cw, 0.8), 6); c.set_source_rgb(0.40, 0.42, 0.55); c.fill()
        if opn:
            c.set_source_rgb(0.45, 0.85, 0.95); c.set_line_width(4)
            for k, x in enumerate(seg):
                (c.move_to if k == 0 else c.line_to)(X0 + (k + 0.5) * cw, Y1 - (Y1 - Y0) * x['open'])
            c.stroke()
        lx = 1065
        c.rectangle(lx, 300 - 16, 20, 20); c.set_source_rgb(*C_F); c.fill(); lab(c, "BẠN THÂN", lx + 28, 300, C_TXT, 15)
        if opn:
            c.rectangle(lx, 340 - 10, 22, 6); c.set_source_rgb(0.45, 0.85, 0.95); c.fill(); lab(c, "ĐỘ MỞ LÒNG", lx + 30, 340, C_TXT, 15)
        died = sum(1 for d in FDIE if d <= seg[-1]['y'])
        lab(c, f"ĐÃ TIỄN {died}", lx, 420, C_F, 26)
        lab(c, f"MỞ LÒNG {round(seg[-1]['open'] * 100)}%", lx, 460, (0.45, 0.85, 0.95), 20)
    return f


def hbars(items, vmax, fmt, top=265, rh=62, hl=None, x0=430, wmax=520, title=None):
    def f(c):
        c.set_source_rgb(*NIGHT); c.paint()
        if title: lab(c, title, x0, top - 14, C_DIM, 18)
        for k, (name, v) in enumerate(items):
            y = top + k * rh
            on = hl is None or k in hl
            col = (1.0, 0.80, 0.30) if on else (0.40, 0.46, 0.56)
            lab(c, name, x0 - 14, y + rh * 0.62, C_TXT if on else C_DIM, 22, right=True)
            w = wmax * v / vmax
            rr(c, x0, y + 8, max(w, 6), rh - 16, 6); c.set_source_rgb(*col); c.fill()
            lab(c, fmt(v), x0 + max(w, 6) + 12, y + rh * 0.62, col, 22)
    return f


VS = [("GIỮ NGUYÊN", ST['main']), ("CHIA RA 3 NƠI", ST['spread']), ("CẤT TIỀN TRONG NHÀ", ST['safe']), ("ĐỂ DÀNH 30%", ST['save30'])]


def vbars(hl):
    return hbars([(n, s['rank1_end']) for n, s in VS], 60, lambda v: f"{v}/60", hl=hl, title="ĐỨNG ĐẦU THỊ TRẤN NĂM 500 (60 LẦN)")


def cbars(hl):
    return hbars([("100 NĂM ĐẦU", ST['run']['nf_c'][0]), ("100–200", ST['run']['nf_c'][1]), ("200–300", ST['run']['nf_c'][2]), ("300–400", ST['run']['nf_c'][3]),
                  ("100 NĂM CUỐI", ST['run']['nf_c'][4])], 3, lambda v: f"{v:.2f}".replace(".", ",").rstrip("0").rstrip(","), hl=hl, rh=56,
                 title="SỐ BẠN THÂN TRUNG BÌNH")


def obars():
    return hbars([("KHÉP LÒNG: TIỄN", ST['main']['lost']), ("MỞ LÒNG: TIỄN", ST['open']['lost']), ("KHÉP LÒNG: NĂM 1 MÌNH", ST['main']['zero']),
                  ("MỞ LÒNG: NĂM 1 MÌNH", ST['open']['zero'])], 130, lambda v: f"{v:g}".replace(".", ","), x0=500, wmax=460, hl={1, 3},
                 title="TRUNG VỊ 60 LẦN")


def SP(fn, text, cal=None, col=GOLD, sub=None, size=48, dusk=False):
    tg = [T(text, 590 if cal else 640, 100, size, col)]
    if sub: tg.append(T(sub, 640, 195, 38, RED, WHITE, 3))
    return S(town(fn, dusk), tg, cal=cal)


def SW(y1, text, y0=0, col=GOLD, sub=None):
    return S(wchart(y1, y0), hdr(text, col, sub), cal=y1)


def SR(y1, text, y0=0, col=GOLD, sub=None):
    return S(rchart(y1, y0), hdr(text, col, sub), cal=y1)


def SF(y1, text, y0=0, col=GOLD, sub=None):
    return S(fchart(y1, y0), hdr(text, col, sub), cal=y1)


def crowd_t(c, n=12):
    crowd(c, 150, 1130, 600, 700, n, 95, random.Random(9), "GZ", "smile", 0.0)


SHOTS = [
    # 0
    [SP(lambda c: (hourglass(c, 380, 520, 1.2), you(c, 880, 690, 150)), "BẤT TỬ • MÃI MÃI 25 TUỔI", size=44), D("500 NĂM", "TRONG MÁY TÍNH")],
    # 1
    [SR(67, "NĂM 67: GIÀU NHẤT", col=GREEN), SR(90, "NĂM 90: HẠNG 100/101", col=RED)],
    # 2
    [SF(500, "TIỄN 36 BẠN THÂN", col=RED), B("149 NĂM", "KHÔNG CÒN BẠN THÂN NÀO")],
    # 3
    [D("THÍ NGHIỆM HOANG ĐẢO", "SẼ RA SAO NẾU…"), SP(lambda c: (crowd_t(c), you(c, 640, 700, 150)), "100 NGƯỜI + 1 NGƯỜI BẤT TỬ", size=42)],
    # 4
    [SP(lambda c: (coins(c, 420, 560, 6, 1.2), one(c, 3, 860, 690, 150, "smile", "VP")), "LUẬT 1: ĐI LÀM 20–65 TUỔI", size=42),
     B("1 ĐỒNG VÀNG", "= LƯƠNG 1 NĂM CỦA NGƯỜI THƯỜNG")],
    # 5
    [D("TUỔI THỌ KHOẢNG 75", "CON Ở LẠI NHẬN MỘT NỬA", BLUE)],
    # 6
    [D("LUẬT 2: LÃI TB 4%/NĂM", "CÓ NĂM LÃI TO, CÓ NĂM LỖ NẶNG", BLUE), B("2%/NĂM", "KHỦNG HOẢNG: CẢ THỊ TRẤN MẤT MỘT NỬA")],
    # 7
    [B("1%/NĂM", "RỦI RO RIÊNG: MẤT 80%")],
    # 8
    [D("LUẬT 3: GIỐNG HỆT NGƯỜI THƯỜNG", "LƯƠNG NHƯ NHAU • ĐỂ DÀNH 15%"), D("CHỈ KHÁC: LÀM MÃI MÃI", "KHÔNG CHIA TÀI SẢN CHO CON", GREEN)],
    # 9
    [D("LUẬT 4: TỐI ĐA 6 BẠN THÂN", "MẤT 1 BẠN → MỞ LÒNG CÒN 80%", RED)],
    # 10
    [D("GIÀU CÓ", "HAY CÔ ĐƠN?", GOLD)],
    # 11
    [SP(ring(1, lanon=True), "NĂM 1: LAN, 26 TUỔI", 1, size=44), SP(ring(6, lanon=True), "8 NĂM ĐẦU: 6 BẠN THÂN", 8, GREEN, size=44)],
    # 12
    [SF(18, "NĂM 18: BẠN ĐẦU TIÊN RA ĐI", col=RED), SF(36, "25 • 30 • 34 • 36", col=RED, sub="BẠN VẪN 25 TUỔI")],
    # 13
    [SP(lambda c: (stone(c, 420, 600, 1.3), heart(c, 420, 420, 0.8), you(c, 880, 690, 150, "sad")), "NĂM 44: LAN RA ĐI", 44, RED, dusk=True),
     B("43 NĂM", "LÀM BẠN VỚI LAN", cal=46)],
    # 14
    [SF(46, "46 NĂM: TIỄN 9 BẠN", col=RED), B("100% → 17%", "ĐỘ MỞ LÒNG", cal=46)],
    # 15
    [SW(44, "TIỀN CỨ LỚN DẦN", col=GREEN, sub="NĂM 44: HẠNG 6")],
    # 16
    [SW(63, "NĂM 63: KHỦNG HOẢNG", col=RED, sub="VẪN HẠNG 3")],
    # 17
    [SR(67, "NĂM 67: GIÀU NHẤT THỊ TRẤN", col=GREEN), SF(67, "CŨNG NĂM ĐÓ: 0 BẠN THÂN", col=RED)],
    # 18
    [SW(77, "NĂM 77: VẪN NGÔI ĐẦU", col=GREEN), SP(lambda c: (coins(c, 420, 560, 8, 1.2), you(c, 880, 690, 150)), "BẤT TỬ LÀ SẼ GIÀU?", 77, size=46)],
    # 19
    [B("1%/NĂM", "GẶP BAO NHIÊU LẦN?")],
    # 20
    [SW(88, "NĂM 88: 7,5 → 1,4", y0=60, col=RED), SW(90, "NĂM 90: CÒN 0,4", y0=60, col=RED)],
    # 21
    [SR(90, "HẠNG 100/101", col=RED, sub="NGƯỜI TỪNG GIÀU NHẤT")],
    # 22
    [SW(155, "6 RỦI RO TRONG 67 NĂM", y0=60, col=RED, sub="114 • 121 • 138 • 154")],
    # 23
    [B("1% × 500 NĂM", "GẦN NHƯ CHẮC CHẮN XẢY RA")],
    # 24
    [SP(lambda c: (one(c, 44, 420, 690, 145, "smile", "TK"), you(c, 880, 690, 150)), "NĂM 142: CHÚT CỦA LAN", 142, size=46)],
    # 25
    [SP(lambda c: (stone(c, 330, 600, 1.1), stone(c, 560, 610, 1.1), you(c, 940, 690, 150, "sad")), "NĂM 159: TIỄN CẢ CHÚT CỦA LAN", 159, RED, size=40, dusk=True)],
    # 26
    [SF(142, "107–141: 35 NĂM LIỀN", y0=90, col=RED, sub="KHÔNG MỘT BẠN THÂN")],
    # 27
    [SR(200, "NĂM 200: HẠNG 32", col=BLUE), SR(252, "NĂM 252: GIÀU NHẤT LẠI", col=GREEN)],
    # 28
    [SW(283, "NĂM 283: 126 ĐỒNG VÀNG", y0=180, col=GREEN, sub="GẦN GẤP 10 NGƯỜI THƯỜNG")],
    # 29
    [SW(286, "NĂM 284: 126 → 25", y0=180, col=RED, sub="RƠI XUỐNG HẠNG 18")],
    # 30
    [SR(500, "TỪ NĂM 358: LUÔN ĐỨNG ĐẦU", col=GREEN)],
    # 31
    [SW(500, "NĂM 500: 2.740 ĐỒNG VÀNG", col=GREEN), B("×223", "SO VỚI NGƯỜI Ở MỨC GIỮA", cal=500), B("~34", "ĐỒNG VÀNG CỦA CẢ DÒNG HỌ LAN", cal=500)],
    # 32
    [SF(500, "37 BẠN THÂN • TIỄN 36", col=RED), S(cbars({0, 4}), hdr("2,6 → CHƯA TỚI 0,5", RED, None))],
    # 33
    [SP(ring(2, lanon=True), "44 NĂM & 43 NĂM", size=46, sub="2 BẠN LÂU NHẤT: TỪ 8 NĂM ĐẦU")],
    # 34
    [B("149 NĂM", "KHÔNG MỘT BẠN THÂN"), SP(lambda c: (coins(c, 330, 560, 9, 1.2), coins(c, 470, 560, 7, 1.2), you(c, 900, 690, 150, "sad")), "GIÀU NHẤT • KHÔNG AI ĐỂ KỂ", 500, size=42, dusk=True)],
    # 35
    [D("CHẠY LẠI 60 LẦN", "MỖI LẦN 500 NĂM • CÙNG 4 LUẬT")],
    # 36
    [B("58/60", "CÓ LÚC GIÀU NHẤT • TRUNG VỊ NĂM 117"), B("34/60", "ĐỨNG ĐẦU NĂM 500")],
    # 37
    [B("5 LẦN", "TRẮNG TAY (TRUNG VỊ) • ÍT NHẤT 1, NHIỀU NHẤT 9"), B("26/60", "TỪNG GIÀU NHẤT → RƠI XUỐNG NỬA NGHÈO")],
    # 38
    [B("44", "BẠN THÂN PHẢI TIỄN (TRUNG VỊ)"), B("58/60", "CÓ ÍT NHẤT 50 NĂM KHÔNG BẠN THÂN")],
    # 39
    [S(vbars({0, 1}), hdr("CHIA RA 3 NƠI", GREEN, "TRẮNG TAY: 5 → 2"))],
    # 40
    [S(vbars({0, 2}), hdr("CẤT TIỀN TRONG NHÀ", RED, "TRUNG VỊ HẠNG 19"))],
    # 41
    [S(vbars({0, 3}), hdr("ĐỂ DÀNH 30%", BLUE, "GIÀU NHẤT TỪ NĂM 51")), B("VẪN 5 LẦN", "TRẮNG TAY (TRUNG VỊ)")],
    # 42
    [S(obars(), hdr("KHÔNG BAO GIỜ KHÉP LÒNG", PURPLE, None))],
    # 43
    [B("1. CHUYỆN HIẾM", "THÀNH CHẮC CHẮN KHI ĐỦ LÂU"), B("2. TIỀN LỚN LÊN", "NHƯNG VẪN CÓ LÚC MẤT TRẮNG"), B("3. KHÓ GIỮ NHẤT", "LÀ NHỮNG NGƯỜI Ở BÊN MÌNH")],
    # 44
    [D("MÔ PHỎNG GIẢ ĐỊNH", "KHÔNG PHẢI DỰ ĐOÁN VỀ NGƯỜI THẬT"), D("GIỌNG ĐỌC VÀ HÌNH CÓ DÙNG AI", w=0.8)],
    # 45
    [D("MỞ LÒNG NHIỀU HƠN", "CHIA TAY NHIỀU HƠN • LÂU NHẤT 7 NĂM 1 MÌNH", PURPLE)],
    # 46
    [SP(lambda c: (hourglass(c, 380, 520, 1.2), you(c, 880, 690, 150)), "BẠN CÓ NHẬN BẤT TỬ?", sub="BÌNH LUẬN NGAY")],
]
assert len(SHOTS) == 47, len(SHOTS)
ANCH = {}
