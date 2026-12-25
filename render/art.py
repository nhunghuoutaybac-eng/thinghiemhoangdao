"""Thư viện vẽ phong cách hoạt hình 2D phẳng cho kênh Thí Nghiệm Hoang Đảo.
Nhân vật đầu tròn viền đậm, đám đông, phong cảnh đảo, nhãn dán, phụ đề.
"""
import math, random
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
OUT = (0.16, 0.12, 0.13)  # màu viền
LW = 3.2
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"

SKIN = [(1.0, 0.86, 0.72), (0.96, 0.78, 0.62), (0.87, 0.66, 0.48), (0.72, 0.52, 0.36), (0.55, 0.38, 0.26)]
HAIR = [(0.12, 0.09, 0.08), (0.22, 0.15, 0.10), (0.35, 0.22, 0.12)]
GZ_SHIRTS = [(0.30, 0.70, 0.95), (0.98, 0.45, 0.55), (0.55, 0.85, 0.45), (0.70, 0.50, 0.95), (1.0, 0.80, 0.25), (0.25, 0.85, 0.80)]
TS_FUR = [(0.62, 0.42, 0.24), (0.72, 0.52, 0.30), (0.55, 0.36, 0.20), (0.80, 0.62, 0.38)]
TK_SHIRTS = [(0.40, 0.55, 0.45), (0.50, 0.50, 0.55), (0.45, 0.40, 0.32), (0.35, 0.45, 0.60)]   # tập 3: người tiết kiệm (màu trầm)
TH_SHIRTS = [(1.0, 0.35, 0.60), (1.0, 0.78, 0.15), (0.20, 0.85, 0.90), (0.65, 0.40, 1.0), (1.0, 0.50, 0.20)]  # người tiêu hoang (màu rực)
HN_SHIRTS = [(0.30, 0.42, 0.62), (0.42, 0.40, 0.58), (0.28, 0.52, 0.55), (0.50, 0.55, 0.65)]   # tập 4: người hướng nội (xanh trầm, tai nghe)
HG_SHIRTS = [(1.0, 0.55, 0.15), (1.0, 0.82, 0.20), (0.95, 0.35, 0.45), (0.40, 0.85, 0.40), (1.0, 0.45, 0.75)]  # người hướng ngoại (rực, vẫy tay)
ND_SHIRTS = [(0.55, 0.40, 0.25), (0.35, 0.50, 0.30), (0.62, 0.50, 0.32), (0.40, 0.36, 0.28)]   # nông dân: áo nâu đất
VP_SHIRTS = [(0.95, 0.96, 0.98), (0.72, 0.84, 0.96), (0.86, 0.90, 0.95)]   # dân văn phòng: sơ mi
EX_SHIRTS = [(0.85, 0.50, 0.25), (0.55, 0.45, 0.35), (0.35, 0.50, 0.40), (0.75, 0.30, 0.25), (0.45, 0.40, 0.60), (0.80, 0.70, 0.50)]


def font(size, weight="Black"):
    f = ImageFont.truetype(MONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def rr(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def fill_stroke(ctx, rgb, lw=LW):
    ctx.set_source_rgb(*rgb)
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(lw)
    ctx.stroke()


# ---------------- nhân vật ----------------
def person(ctx, x, y, s, rnd, kind="GZ", mood="smile", hat=None):
    """x,y = chân giữa. s = chiều cao đầu (px)."""
    skin = rnd.choice(SKIN)
    shirt = rnd.choice(GZ_SHIRTS if kind in ("GZ", "HD") else TS_FUR if kind == "TS" else TK_SHIRTS if kind == "TK"
                       else TH_SHIRTS if kind == "TH" else HN_SHIRTS if kind == "HN" else HG_SHIRTS if kind == "HG" else ND_SHIRTS if kind == "ND"
                       else VP_SHIRTS if kind == "VP" else EX_SHIRTS)
    glasses = kind == "HD" and rnd.random() < 0.45
    if kind == "VP":
        glasses = True
    if kind == "ND":
        hat = "non"
    if kind == "TS":
        hat = None
    pants = rnd.choice([(0.20, 0.25, 0.40), (0.30, 0.28, 0.25), (0.15, 0.30, 0.35)])
    female = rnd.random() < 0.5
    gray = kind == "8X" and rnd.random() < 0.45
    hair = (0.62, 0.62, 0.64) if gray else rnd.choice(HAIR)
    hr = s * 0.5
    body_h = s * 0.95
    leg_h = s * 0.45
    # chân
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-0.16, 0.16):
        rr(ctx, x + dx * s - s * 0.09, y - leg_h, s * 0.18, leg_h, s * 0.06)
        fill_stroke(ctx, pants, LW * s / 60)
    # thân
    bw = s * 0.78
    by = y - leg_h - body_h + s * 0.08
    rr(ctx, x - bw / 2, by, bw, body_h, s * 0.22)
    fill_stroke(ctx, shirt, LW * s / 60)
    if kind == "TS":
        # áo da thú: đốm sẫm + quai chéo
        ctx.set_source_rgba(0.30, 0.18, 0.10, 0.75)
        for fx, fy in ((-0.2, 0.3), (0.18, 0.5), (-0.05, 0.72), (0.22, 0.18)):
            ctx.arc(x + fx * bw, by + fy * body_h, s * 0.06, 0, 2 * math.pi)
            ctx.fill()
        ctx.set_source_rgb(*OUT); ctx.set_line_width(LW * s / 70)
        ctx.move_to(x - bw * 0.42, by + s * 0.1); ctx.line_to(x + bw * 0.3, by + body_h * 0.55); ctx.stroke()
    if kind == "TH":
        # vòng hoa trước ngực (người tiêu hoang)
        for k in range(7):
            ang = math.pi * (0.15 + 0.7 * k / 6)
            fx_, fy_ = x + math.cos(ang) * bw * 0.36, by + s * 0.02 + math.sin(ang) * s * 0.30
            ctx.arc(fx_, fy_, s * 0.065, 0, 2 * math.pi)
            fill_stroke(ctx, (1.0, 0.95, 0.35) if k % 2 else (1.0, 0.45, 0.55), LW * s / 120)
    # tay
    for side in (-1, 1):
        ax = x + side * bw * 0.5
        if kind == "HG" and side == 1:
            # tay giơ lên vẫy chào (người hướng ngoại)
            ctx.save(); ctx.translate(ax, by + s * 0.2); ctx.rotate(0.55)
            rr(ctx, -s * 0.09, -body_h * 0.72, s * 0.18, body_h * 0.75, s * 0.09)
            fill_stroke(ctx, shirt, LW * s / 60)
            ctx.arc(0, -body_h * 0.74, s * 0.12, 0, 2 * math.pi)
            fill_stroke(ctx, skin, LW * s / 80); ctx.restore()
            continue
            ctx.arc(ax, by - body_h * 0.5, s * 0.12, 0, 2 * math.pi)
            fill_stroke(ctx, skin, LW * s / 80)
            continue
        rr(ctx, ax - s * 0.09, by + s * 0.12, s * 0.18, body_h * 0.62, s * 0.09)
        fill_stroke(ctx, shirt, LW * s / 60)
    if kind == "VP":
        # cà vạt (dân văn phòng)
        ctx.new_path()
        ctx.move_to(x, by + s * 0.04); ctx.line_to(x - s * 0.08, by + s * 0.16); ctx.line_to(x, by + body_h * 0.62)
        ctx.line_to(x + s * 0.08, by + s * 0.16); ctx.close_path()
        fill_stroke(ctx, (0.80, 0.22, 0.25), LW * s / 100)
    if kind == "ND":
        # khăn rằn quàng cổ (nông dân)
        rr(ctx, x - bw * 0.42, by - s * 0.02, bw * 0.84, s * 0.16, s * 0.07)
        fill_stroke(ctx, (0.85, 0.30, 0.25), LW * s / 100)
    if kind == "TK":
        # túi vải buộc dây bên hông (người tiết kiệm)
        px_, py_ = x + bw * 0.62, by + body_h * 0.62
        rr(ctx, px_ - s * 0.16, py_, s * 0.32, s * 0.30, s * 0.12)
        fill_stroke(ctx, (0.85, 0.70, 0.45), LW * s / 80)
        ctx.set_source_rgb(*OUT); ctx.set_line_width(LW * s / 90)
        ctx.move_to(px_ - s * 0.08, py_ + s * 0.05); ctx.line_to(px_ + s * 0.08, py_ + s * 0.05); ctx.stroke()
    # đầu
    hx, hy = x, by - hr * 0.78
    if female and not hat:
        # tóc dài phía sau
        rr(ctx, hx - hr * 1.02, hy - hr * 0.4, hr * 2.04, hr * 1.75, hr * 0.6)
        fill_stroke(ctx, hair, LW * s / 60)
    ctx.arc(hx, hy, hr, 0, 2 * math.pi)
    fill_stroke(ctx, skin, LW * s / 60)
    # tóc trên
    if not hat:
        ctx.new_path()
        ctx.arc(hx, hy, hr, math.pi * 1.05, math.pi * 1.95)
        ctx.curve_to(hx + hr * 0.6, hy - hr * 0.35, hx - hr * 0.2, hy - hr * 0.55, hx - hr * 0.98, hy - hr * 0.1)
        ctx.close_path()
        fill_stroke(ctx, hair, LW * s / 60)
    if kind == "TS":
        ctx.new_path()
        for k in range(7):
            ang = math.pi * (1.08 + 0.84 * k / 6)
            bx_, by_ = hx + math.cos(ang) * hr * 0.95, hy + math.sin(ang) * hr * 0.95
            tx_, ty_ = hx + math.cos(ang) * hr * 1.35, hy + math.sin(ang) * hr * 1.35
            ctx.move_to(bx_ - hr * 0.16, by_); ctx.line_to(tx_, ty_); ctx.line_to(bx_ + hr * 0.16, by_); ctx.close_path()
        fill_stroke(ctx, hair, LW * s / 80)
    if kind == "HN":
        # tai nghe chụp tai (người hướng nội)
        ctx.new_path(); ctx.set_source_rgb(*OUT); ctx.set_line_width(LW * s / 45)
        ctx.arc(hx, hy, hr * 1.08, math.pi * 1.08, math.pi * 1.92); ctx.stroke()
        for dx in (-1, 1):
            rr(ctx, hx + dx * hr * 1.0 - hr * 0.2, hy - hr * 0.25, hr * 0.4, hr * 0.55, hr * 0.16)
            fill_stroke(ctx, (0.25, 0.28, 0.35), LW * s / 80)
    # mắt
    ex = hr * 0.36
    ctx.set_source_rgb(*OUT)
    for dx in (-ex, ex):
        ctx.arc(hx + dx, hy + hr * 0.05, hr * 0.1, 0, 2 * math.pi)
        ctx.fill()
    if glasses:
        ctx.set_source_rgb(*OUT); ctx.set_line_width(LW * s / 80)
        for dx in (-ex, ex):
            ctx.new_path(); ctx.arc(hx + dx, hy + hr * 0.05, hr * 0.24, 0, 2 * math.pi); ctx.stroke()
        ctx.move_to(hx - ex + hr * 0.24, hy); ctx.line_to(hx + ex - hr * 0.24, hy); ctx.stroke()
    # má hồng
    ctx.set_source_rgba(1, 0.5, 0.5, 0.35)
    for dx in (-hr * 0.6, hr * 0.6):
        ctx.arc(hx + dx, hy + hr * 0.3, hr * 0.13, 0, 2 * math.pi)
        ctx.fill()
    # miệng
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(LW * s / 70)
    ctx.new_path()
    if mood == "smile":
        ctx.arc(hx, hy + hr * 0.28, hr * 0.22, 0.15 * math.pi, 0.85 * math.pi)
    elif mood == "sad":
        ctx.arc(hx, hy + hr * 0.55, hr * 0.2, 1.2 * math.pi, 1.8 * math.pi)
    else:
        ctx.move_to(hx - hr * 0.15, hy + hr * 0.42)
        ctx.line_to(hx + hr * 0.15, hy + hr * 0.42)
    ctx.stroke()
    # mũ
    if hat == "non":
        ctx.move_to(hx - hr * 1.5, hy - hr * 0.35)
        ctx.line_to(hx, hy - hr * 1.6)
        ctx.line_to(hx + hr * 1.5, hy - hr * 0.35)
        ctx.close_path()
        fill_stroke(ctx, (0.93, 0.82, 0.55), LW * s / 60)
    elif hat == "cap":
        ctx.new_path()
        ctx.arc(hx, hy - hr * 0.2, hr * 0.95, math.pi, 2 * math.pi)
        ctx.close_path()
        fill_stroke(ctx, shirt, LW * s / 60)
        rr(ctx, hx, hy - hr * 0.32, hr * 1.25, hr * 0.22, hr * 0.1)
        fill_stroke(ctx, shirt, LW * s / 60)


def crowd(ctx, x0, x1, y_back, y_front, n, s, rnd, kind="GZ", mood="smile", hats=0.0):
    rows = 4
    pts = []
    for i in range(n):
        r = i % rows
        y = y_back + (y_front - y_back) * (r / (rows - 1)) + rnd.uniform(-4, 4)
        x = rnd.uniform(x0, x1)
        pts.append((y, x))
    pts.sort()
    for y, x in pts:
        k = 0.8 + 0.2 * (y - y_back) / max(1, (y_front - y_back))
        hat = None
        if rnd.random() < hats:
            hat = "non" if kind == "8X" else "cap"
        person(ctx, x, y, s * k, rnd, kind, mood, hat)


# ---------------- phong cảnh ----------------
def sky(ctx, top=(0.53, 0.82, 0.97), bot=(0.78, 0.93, 0.99)):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *top)
    g.add_color_stop_rgb(0.6, *bot)
    ctx.set_source(g)
    ctx.paint()


def sun(ctx, x, y, r):
    ctx.set_source_rgba(1, 0.92, 0.5, 0.45)
    ctx.arc(x, y, r * 1.45, 0, 2 * math.pi)
    ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    fill_stroke(ctx, (1, 0.84, 0.25))


def cloud(ctx, x, y, s):
    ctx.new_path()
    for dx, dy, r in ((0, 0, 1), (0.9, -0.3, 1.2), (1.9, 0, 0.95)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(2.5)
    ctx.stroke()
    for dx, dy, r in ((0, 0, 1), (0.9, -0.3, 1.2), (1.9, 0, 0.95)):
        ctx.arc(x + dx * s, y + dy * s, r * s - 2, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()


def sea(ctx, y):
    ctx.rectangle(0, y, W, H - y)
    ctx.set_source_rgb(0.25, 0.62, 0.85)
    ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.55)
    ctx.set_line_width(3)
    rnd = random.Random(3)
    for _ in range(14):
        x, yy = rnd.uniform(0, W), rnd.uniform(y + 10, y + 70)
        ctx.move_to(x, yy)
        ctx.line_to(x + rnd.uniform(25, 60), yy)
        ctx.stroke()


def beach(ctx, y):
    ctx.move_to(0, y)
    ctx.curve_to(W * 0.3, y - 25, W * 0.7, y - 25, W, y)
    ctx.line_to(W, H)
    ctx.line_to(0, H)
    ctx.close_path()
    fill_stroke(ctx, (0.96, 0.84, 0.58))


def palm(ctx, x, y, h, lean=0.1):
    tx, ty = x + lean * h, y - h
    ctx.move_to(x - 9, y)
    ctx.curve_to(x - 6, y - h * 0.5, tx - 8, ty + h * 0.3, tx - 5, ty)
    ctx.line_to(tx + 5, ty)
    ctx.curve_to(tx + 8, ty + h * 0.3, x + 6, y - h * 0.5, x + 9, y)
    ctx.close_path()
    fill_stroke(ctx, (0.62, 0.42, 0.25))
    for a in (-160, -125, -90, -55, -20, 200):
        r = math.radians(a)
        L = 70
        ex, ey = tx + math.cos(r) * L, ty + math.sin(r) * L * 0.5 + 26
        nx, ny = -math.sin(r) * 15, math.cos(r) * 15
        ctx.move_to(tx, ty)
        ctx.curve_to(tx + math.cos(r) * L * 0.5 + nx, ty - 30 + ny, ex + nx * 0.3, ey + ny * 0.3, ex, ey)
        ctx.curve_to(ex - nx * 0.3, ey - ny * 0.3, tx + math.cos(r) * L * 0.5 - nx, ty - 30 - ny, tx, ty)
        fill_stroke(ctx, (0.30, 0.70, 0.30), 2.6)


def hut(ctx, x, y, s):
    rr(ctx, x - 50 * s, y - 60 * s, 100 * s, 60 * s, 4)
    fill_stroke(ctx, (0.80, 0.60, 0.38))
    rr(ctx, x - 14 * s, y - 38 * s, 28 * s, 38 * s, 3)
    fill_stroke(ctx, (0.45, 0.30, 0.20))
    ctx.move_to(x - 72 * s, y - 55 * s)
    ctx.curve_to(x - 40 * s, y - 115 * s, x + 40 * s, y - 115 * s, x + 72 * s, y - 55 * s)
    ctx.close_path()
    fill_stroke(ctx, (0.93, 0.78, 0.42))


def hill(ctx, x, y, w, h, rgb=(0.45, 0.78, 0.40)):
    ctx.move_to(x - w / 2, y)
    ctx.curve_to(x - w / 4, y - h, x + w / 4, y - h, x + w / 2, y)
    ctx.close_path()
    fill_stroke(ctx, rgb)


# ---------------- chữ (Pillow) ----------------
def to_pil(surf):
    surf.flush()
    return Image.frombuffer("RGBA", (surf.get_width(), surf.get_height()), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB")


def tag(img, text, x, y, size=42, bg=(255, 205, 60), fg=(40, 30, 30), angle=-3):
    f = font(size, "Black")
    d = ImageDraw.Draw(img)
    tw = d.textlength(text, font=f)
    pad = size * 0.45
    w, h = int(tw + pad * 2), int(size * 1.45)
    layer = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([10 + 4, 10 + 5, 10 + w + 4, 10 + h + 5], 14, fill=(40, 30, 30, 255))
    ld.rounded_rectangle([10, 10, 10 + w, 10 + h], 14, fill=bg + (255,), outline=(40, 30, 30, 255), width=4)
    ld.text((10 + pad, 10 + h / 2), text, font=f, fill=fg, anchor="lm")
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (int(x - layer.width / 2), int(y - layer.height / 2)), layer)


def caption(img, text, size=40):
    f = font(size, "ExtraBold")
    d = ImageDraw.Draw(img)
    d.text((W / 2, H - 52), text.upper(), font=f, fill=(255, 255, 255), anchor="mm",
           stroke_width=5, stroke_fill=(30, 22, 22))


def calendar(img, year, x, y, s=1.0):
    d = ImageDraw.Draw(img)
    w, h = int(150 * s), int(165 * s)
    d.rounded_rectangle([x - w / 2 + 5, y - h / 2 + 6, x + w / 2 + 5, y + h / 2 + 6], 16, fill=(40, 30, 30))
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 16, fill=(255, 255, 255), outline=(40, 30, 30), width=5)
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 46 * s], 16, fill=(235, 70, 70), outline=(40, 30, 30), width=5)
    d.text((x, y - h / 2 + 24 * s), "NĂM", font=font(int(26 * s), "Black"), fill=(255, 255, 255), anchor="mm")
    fs = int((80 if len(str(year)) < 3 else 60 if len(str(year)) < 4 else 46) * s)
    d.text((x, y + 22 * s), str(year), font=font(fs, "Black"), fill=(40, 30, 30), anchor="mm")
