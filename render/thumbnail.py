"""Vẽ thumbnail 1280x720 cho video dài, cùng phong cách hoạt hình của kênh.
Đọc EP_DIR/thumb.json:
{"style": "chart", "line1": "713 vs 407", "line2": "TIÊU HOANG VẪN ĐÔNG HƠN", "left": "TIÊU HOANG", "right": "TIẾT KIỆM",
 "left_kind": "TH", "right_kind": "TK", "badge": "1.000 NĂM", "left_bg": [...], "right_bg": [...],
 "left_value": 713, "right_value": 407, "winner": "left"}
Bố cục (style) – ĐỔI MỖI TẬP để thumbnail các tập không giống nhau (tránh bị coi là nội dung lặp lại):
  classic : hoàng hôn, hai đám đông, chữ lớn phía trên (tập 1, 2)
  chart   : nền tối, hai cột số liệu cao thấp, nhân vật đứng trên đỉnh cột, chữ bên trái
  duel    : nền chia chéo hai màu, hai nhân vật cận cảnh rất to, số/chữ lớn ở giữa và đáy
  spot    : một nhân vật bên thắng cận cảnh bên trái, khối chữ lớn bên phải, nền một màu đậm có tia sáng
  curve   : nền kem cam, đường trình độ thật từ run.json lên đỉnh rồi rơi, nhân vật đội vương miện trên đỉnh (tập 8; dùng line1, line2, badge, peak_label)
  coin    : nền tím có tia sáng, đồng xu vàng khổng lồ ghi % (coin), nhân vật buồn bên vài đồng xu, chữ lớn bên phải (tập 10; line1, line2, badge, tag)
  portal  : nền đêm xanh lục, cổng xuyên không xoáy nhiều màu bên trái, nhân vật hiện đại bước ra, bát nước + cây kim la bàn khổng lồ
            bên phải dưới, chữ lớn bên phải (tập 11; line1, line2, badge, tag)
  ticket  : nền xanh lá tiền có tia sáng, tiền giấy bay, tờ vé số khổng lồ nghiêng bên trái + mũi tên đỏ chúc xuống, nhân vật buồn
            cầm vài tờ tiền, chữ lớn bên phải (tập 12; line1, line2, badge, tag)
  checklist: nền xanh đêm năm mới (confetti, pháo hoa), tờ danh sách khổng lồ nghiêng bên trái – đa số dòng gạch đỏ, vài dấu tick (kept),
            quả tạ gạch chéo, chữ lớn bên phải (tập 13; line1, line2, badge, tag, items, kept)
  hourglass: nền tím đêm có sao, đồng hồ cát khổng lồ (ngăn trên đồng vàng), hàng bia mộ nhỏ dưới đáy, nhân vật buồn, chữ lớn bên phải
            (tập 14; line1, line2, badge, tag, graves)
  split   : trước/sau – nửa trái xám xanh nhân vật buồn + số lớn (left_big), nửa phải xanh lá bục vàng + vương miện (right_big), dải chữ đáy line2 (tập 9)
  you     : nền xanh đêm, lưới đám đông nhỏ phát sáng vàng phía sau, một nhân vật 'BẠN' có vòng sáng ở giữa-trái, chữ lớn bên phải
            (định dạng 'Sẽ ra sao nếu bạn…'; dùng line1, line2, badge, 'you_label')
Nếu thumb.json không có "style", tự chọn theo số tập (xoay vòng, không trùng tập trước).
Quy tắc: line1 tối đa ~14 ký tự (cú lật), line2 tối đa ~26 ký tự; không lặp nguyên tiêu đề.
Chạy: EP_DIR=../episodes/epNN python3 thumbnail.py  -> EP_DIR/thumbnail.png (và .jpg < 2 MB)
"""
import os, json, random, math, re
import cairocffi as cairo
from PIL import Image, ImageDraw
from art import *

EP = os.environ.get('EP_DIR', '.')
cfg = json.load(open(os.path.join(EP, 'thumb.json')))
STYLES = ["classic", "classic", "chart", "duel", "spot"]   # tập 1, 2 đã dùng classic
m = re.search(r'(\d+)', os.path.basename(os.path.normpath(EP)))
EPN = int(m.group(1)) if m else 1
style = cfg.get('style') or (STYLES[EPN - 1] if EPN <= len(STYLES) else ["chart", "duel", "spot", "classic"][(EPN - 6) % 4])
LB = tuple(cfg.get('left_bg', (80, 200, 240))); RB = tuple(cfg.get('right_bg', (250, 140, 60)))
INK = (30, 22, 22)


def rgb1(c):
    return tuple(v / 255 for v in c)


def big(d, text, x, y, size, fill, maxw=W - 80, anchor="mm", stroke=10):
    f = font(size, "Black")
    while d.textlength(text, font=f) > maxw and size > 36:
        size -= 4; f = font(size, "Black")
    d.text((x + 6, y + 8), text, font=f, fill=INK, anchor=anchor)
    d.text((x, y), text, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=INK)


def badge(d, b, cx, cy, r=80):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(235, 70, 70), outline=INK, width=7)
    d.text((cx, cy - 13), b.split(' ')[0], font=font(int(r * 0.55), "Black"), fill=(255, 255, 255), anchor="mm")
    d.text((cx, cy + 30), ' '.join(b.split(' ')[1:]), font=font(int(r * 0.33), "Black"), fill=(255, 255, 255), anchor="mm")


def rays(c, cx, cy, col, n=18, alpha=0.18):
    c.set_source_rgba(*col, alpha)
    for k in range(n):
        a0 = 2 * math.pi * k / n; a1 = a0 + math.pi / n
        c.move_to(cx, cy); c.line_to(cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0))
        c.line_to(cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1)); c.close_path(); c.fill()


s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
c = cairo.Context(s)
lk, rk = cfg.get('left_kind', 'GZ'), cfg.get('right_kind', '8X')
win = cfg.get('winner', 'left')

if style == "classic":
    sky(c, (0.98, 0.62, 0.35), (1.0, 0.86, 0.55)); sun(c, 640, 330, 120); sea(c, 420)
    c.move_to(80, 720); c.curve_to(250, 430, 1030, 430, 1200, 720); c.close_path()
    fill_stroke(c, (0.96, 0.84, 0.58))
    c.set_source_rgba(0.16, 0.12, 0.13, 0.9); c.set_line_width(8)
    c.move_to(640, 470); c.line_to(640, 720); c.stroke()
    crowd(c, 150, 600, 540, 700, 26, 86, random.Random(3), lk, "smile", 0.2)
    crowd(c, 690, 1140, 540, 700, 26, 86, random.Random(4), rk, "sad", 0.5)
    img = to_pil(s); d = ImageDraw.Draw(img)
    big(d, cfg['line1'], W / 2, 95, 118, (255, 214, 64))
    big(d, cfg['line2'], W / 2, 215, 64, (255, 255, 255))
    tag(img, cfg.get('left', 'NHÓM A'), 330, 500, 50, bg=LB, angle=-5)
    tag(img, cfg.get('right', 'NHÓM B'), 915, 500, 50, bg=RB, angle=5)
    badge(d, cfg.get('badge', '1.000 NĂM'), 1175, 365)

elif style == "chart":
    # nền tối xanh tím, lưới mờ, hai cột so sánh
    c.set_source_rgb(0.13, 0.12, 0.22); c.paint()
    rays(c, 940, 120, (1, 1, 1), 16, 0.05)
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(2)
    for y in range(140, 700, 70):
        c.move_to(560, y); c.line_to(1260, y); c.stroke()
    lv, rv = float(cfg.get('left_value', 2)), float(cfg.get('right_value', 1))
    top, base = 260, 660
    hmax = base - top
    hl, hr = hmax * lv / max(lv, rv), hmax * rv / max(lv, rv)
    for x, h, col in ((760, hl, LB), (1080, hr, RB)):
        rr(c, x - 115, base - h, 230, h + 40, 22); fill_stroke(c, rgb1(col), 8)
    # nhân vật trên đỉnh cột
    person(c, 760, base - hl + 6, 110, random.Random(9), lk, "smile" if win == "left" else "sad", None)
    person(c, 1080, base - hr + 6, 110, random.Random(14), rk, "sad" if win == "left" else "smile", None)
    img = to_pil(s); d = ImageDraw.Draw(img)
    for x, h, v in ((760, hl, lv), (1080, hr, rv)):
        yv = base - h + 120 if h > 260 else base - h + 80
        big(d, f"{int(v)}", x, min(yv + 40, base - 30), 92, (255, 255, 255), maxw=220, stroke=8)
    # khối chữ bên trái
    l1 = cfg.get('chart_line1', cfg['line1'])
    words = cfg['line2'].split()
    half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 290, 255, 92, (255, 214, 64), maxw=520, stroke=9)
    big(d, ' '.join(words[half:]), 290, 365, 92, (255, 214, 64), maxw=520, stroke=9)
    tag(img, cfg.get('left', 'NHÓM A'), 290, 505, 46, bg=LB, angle=-4)
    tag(img, "vs  " + cfg.get('right', 'NHÓM B'), 290, 600, 40, bg=RB, angle=3)
    badge(d, cfg.get('badge', '1.000 NĂM'), 120, 110, 72)

elif style == "duel":
    # nền chia chéo hai màu, tia sáng ở giữa
    c.set_source_rgb(*rgb1(LB)); c.paint()
    c.move_to(760, 0); c.line_to(W, 0); c.line_to(W, H); c.line_to(520, H); c.close_path()
    c.set_source_rgb(*rgb1(RB)); c.fill()
    rays(c, 640, 360, (1, 1, 1), 20, 0.12)
    c.set_source_rgb(*rgb1(INK)); c.set_line_width(14)
    c.move_to(760, 0); c.line_to(520, H); c.stroke()
    person(c, 270, 820, 330, random.Random(5), lk, "smile" if win == "left" else "sad", None)
    person(c, 1010, 820, 330, random.Random(6), rk, "sad" if win == "left" else "smile", None)
    img = to_pil(s); d = ImageDraw.Draw(img)
    big(d, cfg['line1'], W / 2, 510, 140, (255, 230, 70), stroke=12)
    d.rounded_rectangle([0, 600, W, H], 0, fill=INK)
    d.text((W / 2, 660), cfg['line2'], font=font(58, "Black"), fill=(255, 255, 255), anchor="mm")
    tag(img, cfg.get('left', 'NHÓM A'), 270, 70, 48, bg=(255, 255, 255), angle=-4)
    tag(img, cfg.get('right', 'NHÓM B'), 1010, 70, 48, bg=(255, 255, 255), angle=4)
    badge(d, cfg.get('badge', '1.000 NĂM'), 640, 120, 70)

elif style == "you":
    c.set_source_rgb(0.10, 0.13, 0.24); c.paint()
    rnd = random.Random(9)
    for i in range(84):
        r_, col = divmod(i, 14)
        x = 40 + col * 92; y = 130 + r_ * 110
        c.set_source_rgba(1.0, 0.80, 0.15, 0.55); c.arc(x, y - 34, 28, 0, 2 * math.pi); c.fill()
        person(c, x, y, 34, rnd, 'HD', 'smile', None)
    c.set_source_rgba(0.10, 0.13, 0.24, 0.55); c.rectangle(0, 0, W, H); c.fill()
    c.arc(330, 380, 270, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.85, 0.3, 0.35); c.fill()
    person(c, 330, 760, 300, random.Random(7), 'HD', 'smile', None)
    c.set_source_rgb(1.0, 0.80, 0.15); c.set_line_width(14); c.arc(330, 300, 230, 0, 2 * math.pi); c.stroke()
    img = to_pil(s); d = ImageDraw.Draw(img)
    tag(img, cfg.get('you_label', 'BẠN'), 330, 70, 64, bg=(255, 200, 40), angle=-4)
    big(d, cfg['line1'], 920, 250, 150, (255, 214, 64), maxw=640, stroke=12)
    words = cfg['line2'].split(); half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 920, 420, 66, (255, 255, 255), maxw=640)
    big(d, ' '.join(words[half:]), 920, 505, 66, (255, 255, 255), maxw=640)
    badge(d, cfg.get('badge', '1.000 NĂM'), 1180, 640, 72)

elif style == "curve":
    # nền kem cam sáng, đường trình độ thật (run.json) lên đỉnh rồi rơi về chỗ cũ, nhân vật đội vương miện trên đỉnh
    run = json.load(open(os.path.join(EP, 'run.json')))
    ys = [h['s'] for h in run['you']]
    sky(c, (1.0, 0.86, 0.55), (1.0, 0.95, 0.82))
    rays(c, 860, 230, (1, 1, 1), 20, 0.16)
    gx0, gx1, gy0, gy1 = 470, 1240, 330, 650
    top = max(ys) * 1.05
    px = lambda d: gx0 + (gx1 - gx0) * d / len(ys)
    py = lambda v: gy1 - (gy1 - gy0) * (v - 60) / (top - 60)
    c.move_to(px(0), py(100))
    for i, v in enumerate(ys): c.line_to(px(i + 1), py(v))
    c.line_to(px(len(ys)), gy1 + 80); c.line_to(px(0), gy1 + 80); c.close_path()
    c.set_source_rgba(0.95, 0.45, 0.25, 0.25); c.fill()
    c.set_source_rgb(*rgb1(INK)); c.set_line_width(22); c.move_to(px(0), py(100))
    for i, v in enumerate(ys): c.line_to(px(i + 1), py(v))
    c.stroke()
    c.set_source_rgb(0.92, 0.30, 0.30); c.set_line_width(12); c.move_to(px(0), py(100))
    for i, v in enumerate(ys): c.line_to(px(i + 1), py(v))
    c.stroke()
    pk = ys.index(max(ys))
    kx, ky = px(pk + 1), py(ys[pk])
    person(c, kx, ky - 8, 95, random.Random(7), 'GZ', 'smile', None)
    c.save(); c.translate(kx, ky - 8 - 214); c.scale(0.95, 0.95)
    c.move_to(-40, 20); c.line_to(-46, -24); c.line_to(-20, 0); c.line_to(0, -34); c.line_to(20, 0); c.line_to(46, -24); c.line_to(40, 20); c.close_path()
    fill_stroke(c, (1.0, 0.80, 0.15), 6); c.restore()
    person(c, px(len(ys)) - 70, py(100) - 8, 95, random.Random(7), 'GZ', 'sad', None)
    img = to_pil(s); d = ImageDraw.Draw(img)
    big(d, cfg['line1'], 250, 150, 104, (255, 214, 64), maxw=470, stroke=11)
    words = cfg['line2'].split(); half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 250, 300, 70, (255, 255, 255), maxw=470)
    big(d, ' '.join(words[half:]), 250, 385, 70, (255, 255, 255), maxw=470)
    tag(img, cfg.get('peak_label', 'ĐỈNH'), int(kx) - 215, int(ky) - 150, 40, bg=(255, 255, 255), angle=-4)
    badge(d, cfg.get('badge', 'NGÀY 365'), 150, 590, 82)

elif style == "split":
    # trước/sau: nửa trái xám xanh (lúc tệ nhất, nhân vật buồn ở đáy), nửa phải xanh lá (cuối năm, nhân vật trên bục + vương miện)
    c.set_source_rgb(0.36, 0.42, 0.55); c.paint()
    c.move_to(700, 0); c.line_to(W, 0); c.line_to(W, H); c.line_to(580, H); c.close_path()
    c.set_source_rgb(0.30, 0.72, 0.42); c.fill()
    rays(c, 980, 330, (1, 1, 0.7), 20, 0.16)
    c.set_source_rgb(*rgb1(INK)); c.set_line_width(14); c.move_to(700, 0); c.line_to(580, H); c.stroke()
    rr(c, 840, 470, 280, 160, 18); fill_stroke(c, (1.0, 0.80, 0.15), 8)
    person(c, 330, 640, 100, random.Random(7), 'GZ', 'sad', None)
    person(c, 980, 478, 150, random.Random(7), 'GZ', 'smile', None)
    c.save(); c.translate(980, 478 - 335); c.scale(1.3, 1.3)
    c.move_to(-40, 20); c.line_to(-46, -24); c.line_to(-20, 0); c.line_to(0, -34); c.line_to(20, 0); c.line_to(46, -24); c.line_to(40, 20); c.close_path()
    fill_stroke(c, (1.0, 0.80, 0.15), 6); c.restore()
    img = to_pil(s); d = ImageDraw.Draw(img)
    big(d, cfg.get('left_big', '#99'), 320, 215, 150, (255, 255, 255), maxw=480, stroke=11)
    big(d, cfg.get('right_big', '#4'), 980, 555, 120, (255, 255, 255), maxw=260, stroke=9)
    tag(img, cfg.get('left', 'TRƯỚC'), 300, 90, 50, bg=(255, 255, 255), angle=-4)
    tag(img, cfg.get('right', 'SAU'), 1000, 70, 50, bg=(255, 214, 64), angle=4)
    big(d, cfg['line1'], 320, 345, 82, (255, 214, 64), maxw=560, stroke=9)
    d.rectangle([0, 640, W, H], fill=INK)
    d.text((W / 2, 680), cfg['line2'], font=font(52, "Black"), fill=(255, 255, 255), anchor="mm")
    badge(d, cfg.get('badge', '1 NĂM'), 1185, 300, 70)

elif style == "coin":
    # nền tím đậm có tia sáng, đồng xu vàng khổng lồ ghi % bên trái, nhân vật buồn ngồi cạnh vài đồng xu lẻ, chữ lớn bên phải (tập 10)
    c.set_source_rgb(0.24, 0.14, 0.38); c.paint()
    rays(c, 330, 330, (1, 0.85, 0.4), 22, 0.14)
    for k, (x, y, r) in enumerate(((120, 600, 34), (560, 640, 26), (90, 150, 22), (610, 90, 18))):
        c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.80, 0.15), 5)
    c.arc(330, 320, 230, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.80, 0.15), 12)
    c.arc(330, 320, 180, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.35, 0.05, 0.55); c.set_line_width(8); c.stroke()
    person(c, 560, 712, 120, random.Random(7), 'GZ', 'sad', None)
    for k in range(3):
        c.arc(470 + k * 26, 690 - k * 4, 16, 0, 2 * math.pi); fill_stroke(c, (1.0, 0.80, 0.15), 4)
    img = to_pil(s); d = ImageDraw.Draw(img)
    d.text((330, 320), cfg.get('coin', '51%'), font=font(150, "Black"), fill=(120, 70, 10), anchor="mm")
    big(d, cfg['line1'], 960, 230, 150, (255, 214, 64), maxw=560, stroke=11)
    words = cfg['line2'].split(); half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 960, 400, 74, (255, 255, 255), maxw=560)
    big(d, ' '.join(words[half:]), 960, 490, 74, (255, 255, 255), maxw=560)
    tag(img, cfg.get('tag', 'BẠN'), 900, 75, 40, bg=(255, 255, 255), angle=-3)
    badge(d, cfg.get('badge', '1 NĂM'), 1170, 620, 72)

elif style == "ticket":
    # nền xanh lá tiền, tiền giấy bay, vé số khổng lồ nghiêng, mũi tên đỏ chúc xuống, nhân vật buồn (tập 12)
    c.set_source_rgb(0.10, 0.42, 0.24); c.paint()
    rays(c, 300, 300, (0.85, 1, 0.6), 22, 0.12)
    def bill(x, y, a, s_=1.0):
        c.save(); c.translate(x, y); c.rotate(a); c.scale(s_, s_)
        rr(c, -70, -36, 140, 72, 8); fill_stroke(c, (0.55, 0.85, 0.50), 4)
        c.arc(0, 0, 18, 0, 2 * math.pi); c.set_source_rgba(0.15, 0.40, 0.20, 0.8); c.set_line_width(4); c.stroke()
        c.restore()
    for x, y, a, s_ in ((90, 90, 0.4, 0.8), (560, 70, -0.5, 0.7), (640, 620, 0.3, 0.9), (60, 420, -0.2, 0.7), (520, 300, 0.7, 0.6)):
        bill(x, y, a, s_)
    c.save(); c.translate(300, 215); c.rotate(-0.14)
    rr(c, -250, -140, 500, 280, 22); fill_stroke(c, (1.0, 0.90, 0.45), 9)
    c.set_source_rgb(0.85, 0.25, 0.25); c.set_line_width(6); c.set_dash([14, 12]); c.move_to(140, -140); c.line_to(140, 140); c.stroke(); c.set_dash([])
    c.restore()
    # mũi tên đỏ chúc xuống
    c.save(); c.translate(590, 380); c.rotate(0.35)
    c.move_to(-28, -150); c.line_to(28, -150); c.line_to(28, 40); c.line_to(70, 40); c.line_to(0, 140); c.line_to(-70, 40); c.line_to(-28, 40); c.close_path()
    fill_stroke(c, (0.92, 0.25, 0.25), 7); c.restore()
    person(c, 330, 718, 120, random.Random(7), 'VP', 'sad', None)
    bill(470, 650, -0.3, 0.6)
    img = to_pil(s); d = ImageDraw.Draw(img)
    tl = Image.new("RGBA", (500, 280), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
    td.text((40, 40), "VÉ SỐ", font=font(58, "Black"), fill=(190, 40, 40))
    td.text((40, 120), "10 TỶ", font=font(118, "Black"), fill=(70, 45, 20))
    tl = tl.rotate(8, resample=Image.BICUBIC, expand=True)
    img.paste(tl, (300 - tl.width // 2, 215 - tl.height // 2), tl); d = ImageDraw.Draw(img)
    big(d, cfg['line1'], 960, 230, 118, (255, 222, 70), maxw=600, stroke=11)
    words = cfg['line2'].split(); half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 960, 370, 80, (255, 255, 255), maxw=580)
    big(d, ' '.join(words[half:]), 960, 465, 80, (255, 255, 255), maxw=580)
    tag(img, cfg.get('tag', 'BẠN'), 930, 80, 42, bg=(255, 255, 255), angle=-3)
    badge(d, cfg.get('badge', '10 NĂM'), 1160, 625, 78)

elif style == "portal":
    # nền đêm xanh lục, cổng xuyên không xoáy bên trái, nhân vật hiện đại bước ra, bát nước có cây kim la bàn khổng lồ (tập 11)
    c.set_source_rgb(0.07, 0.20, 0.20); c.paint()
    rays(c, 330, 330, (0.6, 1, 0.9), 24, 0.10)
    for k, col in enumerate(((0.55, 0.35, 0.95), (0.25, 0.75, 1.0), (0.35, 0.95, 0.75), (1.0, 0.85, 0.30), (1.0, 1.0, 0.85))):
        r = 280 - k * 52
        c.save(); c.translate(330, 330); c.rotate(k * 0.5); c.scale(1.0, 1.08)
        c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fill_stroke(c, col, 7)
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(6)
    for k in range(6):
        a = k * math.pi / 3
        c.arc(330, 330, 120 + 25 * k, a, a + 1.2); c.stroke()
    person(c, 330, 715, 175, random.Random(5), 'HD', 'smile', None)
    # bát nước + lá + kim
    c.save(); c.translate(1000, 620); c.scale(1.15, 1.15)
    c.save(); c.scale(1, 0.45); c.arc(0, 0, 150, 0, 6.2832); c.restore(); fill_stroke(c, (0.75, 0.55, 0.35), 6)
    c.save(); c.scale(1, 0.4); c.arc(0, -10, 125, 0, 6.2832); c.restore(); fill_stroke(c, (0.55, 0.80, 0.95), 5)
    c.move_to(-150, 0); c.curve_to(-120, 90, 120, 90, 150, 0); fill_stroke(c, (0.75, 0.55, 0.35), 6)
    c.save(); c.translate(0, -14); c.rotate(-0.35); c.scale(1.6, 0.6)
    c.move_to(0, 38); c.curve_to(-38, 10, -30, -38, 0, -46); c.curve_to(30, -38, 38, 10, 0, 38); c.close_path(); c.restore()
    fill_stroke(c, (0.35, 0.75, 0.35), 5)
    c.save(); c.translate(0, -18); c.rotate(-0.35)
    c.set_line_width(12); c.set_source_rgb(0.90, 0.20, 0.20); c.move_to(0, 0); c.line_to(120, 0); c.stroke()
    c.set_source_rgb(0.80, 0.82, 0.88); c.move_to(0, 0); c.line_to(-120, 0); c.stroke()
    c.restore(); c.restore()
    img = to_pil(s); d = ImageDraw.Draw(img)
    big(d, cfg['line1'], 930, 200, 120, (255, 214, 64), maxw=620, stroke=11)
    words = cfg['line2'].split(); half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 930, 335, 78, (255, 255, 255), maxw=600)
    big(d, ' '.join(words[half:]), 930, 430, 78, (255, 255, 255), maxw=600)
    tag(img, cfg.get('tag', 'BẠN'), 900, 70, 38, bg=(255, 255, 255), angle=-3)
    badge(d, cfg.get('badge', '20 NĂM'), 110, 620, 72)

elif style == "checklist":
    # nền xanh đêm năm mới có pháo hoa/confetti, tờ danh sách khổng lồ nghiêng bên trái (đa số bị gạch đỏ, vài dấu tick),
    # quả tạ bị gạch chéo, nhân vật buồn, chữ lớn bên phải (tập 13; line1, line2, badge, tag, items, kept)
    c.set_source_rgb(0.09, 0.12, 0.30); c.paint()
    rays(c, 1000, 120, (1, 0.9, 0.6), 20, 0.07)
    rnd = random.Random(3)
    for k in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        col = rnd.choice(((1, 0.8, 0.3), (0.95, 0.4, 0.5), (0.4, 0.85, 1), (0.5, 0.95, 0.6)))
        c.save(); c.translate(x, y); c.rotate(rnd.uniform(0, 3)); c.rectangle(-7, -3, 14, 6); c.set_source_rgba(*col, 0.85); c.fill(); c.restore()
    for fx, fy, fr_, col in ((1130, 110, 70, (1, 0.8, 0.3)), (700, 80, 50, (0.95, 0.45, 0.6))):
        c.set_source_rgba(*col, 0.9); c.set_line_width(4)
        for k in range(14):
            a = 2 * math.pi * k / 14
            c.move_to(fx + 0.35 * fr_ * math.cos(a), fy + 0.35 * fr_ * math.sin(a)); c.line_to(fx + fr_ * math.cos(a), fy + fr_ * math.sin(a)); c.stroke()
    items = cfg.get('items', ["TẬP THỂ DỤC", "ĐỌC SÁCH", "DẬY 6 GIỜ", "HỌC TIẾNG ANH", "BỎ TRÀ SỮA", "TIẾT KIỆM", "NGỦ SỚM", "UỐNG NƯỚC", "VIẾT NHẬT KÝ", "BỚT LƯỚT MẠNG"])
    kept = set(cfg.get('kept', [1, 5, 7]))
    c.save(); c.translate(300, 370); c.rotate(-0.08)
    rr(c, -235, -330, 470, 660, 20); fill_stroke(c, (1.0, 0.98, 0.90), 8)
    rr(c, -235, -330, 470, 70, 20); fill_stroke(c, (0.95, 0.40, 0.38), 8)
    c.restore()
    img = to_pil(s); d = ImageDraw.Draw(img)
    pl = Image.new("RGBA", (470, 660), (0, 0, 0, 0)); pd = ImageDraw.Draw(pl)
    pd.text((235, 36), cfg.get('tag', 'MỤC TIÊU NĂM MỚI'), font=font(34, "Black"), fill=(255, 255, 255), anchor="mm")
    for k, it in enumerate(items):
        y = 105 + k * 56
        pd.rounded_rectangle([24, y - 20, 62, y + 18], 6, fill=(255, 255, 255), outline=INK, width=4)
        on = k in kept
        pd.text((80, y), it, font=font(34, "Black"), fill=INK if on else (150, 135, 130), anchor="lm")
        if on:
            pd.line([(30, y - 2), (42, y + 12), (66, y - 28)], fill=(40, 170, 80), width=9)
        else:
            w_ = pd.textlength(it, font=font(34, "Black"))
            pd.line([(74, y), (90 + w_, y - 3)], fill=(225, 45, 45), width=7)
    pl = pl.rotate(4.6, resample=Image.BICUBIC, expand=True)
    img.paste(pl, (300 - pl.width // 2, 370 - pl.height // 2), pl)
    s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(s2)
    # quả tạ gạch chéo + nhân vật buồn
    c2.save(); c2.translate(610, 560); c2.rotate(-0.25)
    rr(c2, -95, -11, 190, 22, 8); fill_stroke(c2, (0.60, 0.60, 0.66), 5)
    for dx in (-110, 82):
        rr(c2, dx, -52, 28, 104, 8); fill_stroke(c2, (0.22, 0.22, 0.28), 5)
    c2.restore()
    c2.set_source_rgb(0.92, 0.22, 0.22); c2.set_line_width(18); c2.move_to(490, 460); c2.line_to(730, 660); c2.stroke()
    lay = to_pil(s2).convert("RGBA")
    a = Image.frombuffer("RGBA", (W, H), bytes(s2.get_data()), "raw", "BGRA", 0, 1)
    img.paste(a.convert("RGB"), (0, 0), a.split()[3])
    d = ImageDraw.Draw(img)
    big(d, cfg['line1'], 975, 215, 150, (255, 214, 64), maxw=560, stroke=12)
    words = cfg['line2'].split(); half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 975, 375, 80, (255, 255, 255), maxw=560)
    big(d, ' '.join(words[half:]), 975, 470, 80, (255, 255, 255), maxw=560)
    badge(d, cfg.get('badge', '0/60 LẦN'), 1130, 620, 82)

elif style == "hourglass":
    # nền tím đêm có sao, đồng hồ cát khổng lồ bên trái (ngăn trên đầy đồng vàng, cát rơi), hàng bia mộ xám nhỏ dưới đáy,
    # nhân vật trẻ mãi đứng cạnh, chữ lớn bên phải (tập 14; line1, line2, badge, tag, graves)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.16, 0.08, 0.30); g.add_color_stop_rgb(1, 0.45, 0.18, 0.35)
    c.set_source(g); c.paint()
    rnd = random.Random(14)
    for k in range(90):
        c.arc(rnd.uniform(0, W), rnd.uniform(0, H * 0.7), rnd.uniform(1, 3), 0, 6.2832); c.set_source_rgba(1, 1, 0.9, rnd.uniform(0.4, 0.9)); c.fill()
    c.arc(1180, 90, 46, 0, 6.2832); c.set_source_rgb(1.0, 0.95, 0.75); c.fill()
    c.rectangle(0, 610, W, 110); c.set_source_rgb(0.20, 0.14, 0.24); c.fill()
    for k in range(cfg.get('graves', 14)):
        gx = 30 + k * 45 + (k % 2) * 6; gy = 640 + (k % 3) * 10
        c.move_to(gx - 16, gy + 30); c.line_to(gx - 16, gy - 8); c.arc(gx, gy - 8, 16, math.pi, 0); c.line_to(gx + 16, gy + 30); c.close_path()
        fill_stroke(c, (0.62, 0.62, 0.70), 3)
    c.save(); c.translate(250, 330); c.scale(1.55, 1.55)
    rr(c, -95, -175, 190, 26, 8); fill_stroke(c, (0.60, 0.40, 0.22), 5)
    rr(c, -95, 150, 190, 26, 8); fill_stroke(c, (0.60, 0.40, 0.22), 5)
    c.move_to(-78, -150); c.line_to(78, -150); c.line_to(10, 0); c.line_to(78, 150); c.line_to(-78, 150); c.line_to(-10, 0); c.close_path()
    fill_stroke(c, (0.85, 0.93, 1.0), 5)
    c.move_to(-64, -130); c.line_to(64, -130); c.line_to(8, -8); c.line_to(-8, -8); c.close_path(); c.set_source_rgb(1.0, 0.80, 0.25); c.fill()
    for k in range(9):
        cx_, cy_ = -40 + (k % 3) * 40, -115 + (k // 3) * 22
        c.save(); c.translate(cx_, cy_); c.scale(1, 0.4); c.arc(0, 0, 17, 0, 6.2832); c.restore(); fill_stroke(c, (1.0, 0.86, 0.35), 2)
    c.set_source_rgb(1.0, 0.80, 0.25); c.set_line_width(4); c.move_to(0, -8); c.line_to(0, 110); c.stroke()
    c.move_to(-60, 150); c.line_to(60, 150); c.line_to(0, 95); c.close_path(); c.set_source_rgb(1.0, 0.80, 0.25); c.fill()
    c.restore()
    person(c, 555, 700, 230, random.Random(7), cfg.get('kind', 'HD'), "sad", None)
    img = to_pil(s); d = ImageDraw.Draw(img)
    big(d, cfg['line1'], 960, 200, 130, (255, 214, 64), maxw=580, stroke=12)
    words = cfg['line2'].split(); half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 960, 355, 76, (255, 255, 255), maxw=580)
    big(d, ' '.join(words[half:]), 960, 450, 76, (255, 255, 255), maxw=580)
    tag(img, cfg.get('tag', 'NẾU BẠN BẤT TỬ'), 900, 570, 36, bg=(255, 205, 60), angle=-3)
    badge(d, cfg.get('badge', '149 NĂM CÔ ĐƠN'), 1170, 600, 84)

else:  # spot
    c.set_source_rgb(0.95, 0.30, 0.35); c.paint()
    rays(c, 300, 420, (1, 0.9, 0.5), 22, 0.22)
    c.arc(300, 470, 250, 0, 2 * math.pi); c.set_source_rgba(1, 0.95, 0.6, 0.35); c.fill()
    wk, wcol = (lk, LB) if win == "left" else (rk, RB)
    person(c, 300, 780, 300, random.Random(21), wk, "smile", None)
    img = to_pil(s); d = ImageDraw.Draw(img)
    big(d, cfg['line1'], 900, 210, 120, (255, 230, 70), maxw=700, stroke=11)
    words = cfg['line2'].split(); half = math.ceil(len(words) / 2)
    big(d, ' '.join(words[:half]), 900, 360, 70, (255, 255, 255), maxw=700)
    big(d, ' '.join(words[half:]), 900, 450, 70, (255, 255, 255), maxw=700)
    tag(img, cfg.get('left', 'NHÓM A') + "  vs  " + cfg.get('right', 'NHÓM B'), 880, 590, 32, bg=wcol, angle=-3)
    badge(d, cfg.get('badge', '1.000 NĂM'), 1185, 95, 70)

out = os.path.join(EP, 'thumbnail.png')
img.save(out)
img.save(os.path.join(EP, 'thumbnail.jpg'), quality=90)
print('saved', out, 'style', style)
