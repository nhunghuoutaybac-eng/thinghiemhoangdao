import math, random
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter

MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"

def font(size, weight="Black"):
    f = ImageFont.truetype(MONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f

SKY_TOP = (0.05, 0.12, 0.27)
SKY_MID = (0.55, 0.22, 0.38)
SKY_LOW = (0.98, 0.55, 0.25)
SUN = (1.0, 0.82, 0.45)
SEA_TOP = (0.08, 0.30, 0.42)
SEA_BOT = (0.02, 0.10, 0.20)
SAND = (0.93, 0.74, 0.47)
SAND_D = (0.78, 0.55, 0.32)
LEAF = (0.05, 0.22, 0.17)
TRUNK = (0.20, 0.12, 0.08)


def grad(ctx, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c in stops:
        g.add_color_stop_rgb(o, *c)
    return g


def palm(ctx, bx, by, h, lean, s):
    # trunk: curved, tapered
    tx, ty = bx + lean * h, by - h
    ctx.set_source_rgb(*TRUNK)
    ctx.move_to(bx - 9 * s, by)
    ctx.curve_to(bx - 6 * s, by - h * 0.5, tx - 10 * s + lean * h * 0.2, ty + h * 0.3, tx - 4 * s, ty)
    ctx.line_to(tx + 4 * s, ty)
    ctx.curve_to(tx + 8 * s + lean * h * 0.2, ty + h * 0.3, bx + 6 * s, by - h * 0.5, bx + 9 * s, by)
    ctx.close_path()
    ctx.fill()
    # fronds
    ctx.set_source_rgb(*LEAF)
    angles = [-175, -150, -125, -100, -80, -55, -30, -5, 195, 165]
    for a in angles:
        r = math.radians(a)
        L = (95 + 25 * math.sin(a)) * s
        ex, ey = tx + math.cos(r) * L, ty + math.sin(r) * L * 0.55 + 38 * s
        cx, cy = tx + math.cos(r) * L * 0.55, ty - 40 * s
        nx, ny = -math.sin(r) * 24 * s, math.cos(r) * 24 * s
        ctx.move_to(tx, ty)
        ctx.curve_to(cx + nx, cy + ny, ex + nx * 0.3, ey + ny * 0.3, ex, ey)
        ctx.curve_to(ex - nx * 0.3, ey - ny * 0.3, cx - nx, cy - ny, tx, ty)
        ctx.fill()


def island(ctx, cx, cy, w, s):
    # sand mound
    ctx.set_source(grad(ctx, 0, cy - w * 0.12, 0, cy + 10, [(0, SAND), (1, SAND_D)]))
    ctx.move_to(cx - w / 2, cy)
    ctx.curve_to(cx - w * 0.30, cy - w * 0.16, cx + w * 0.28, cy - w * 0.18, cx + w / 2, cy)
    ctx.close_path()
    ctx.fill()
    # little hut
    hx, hy = cx + w * 0.14, cy - w * 0.115
    ctx.set_source_rgb(0.35, 0.20, 0.10)
    ctx.rectangle(hx - 26 * s, hy - 30 * s, 52 * s, 30 * s)
    ctx.fill()
    ctx.set_source_rgb(0.62, 0.42, 0.18)
    ctx.move_to(hx - 40 * s, hy - 28 * s)
    ctx.line_to(hx, hy - 62 * s)
    ctx.line_to(hx + 40 * s, hy - 28 * s)
    ctx.close_path()
    ctx.fill()
    # campfire glow
    gx, gy = cx - w * 0.06, cy - w * 0.12
    rg = cairo.RadialGradient(gx, gy, 0, gx, gy, 60 * s)
    rg.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.85)
    rg.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
    ctx.set_source(rg)
    ctx.arc(gx, gy, 60 * s, 0, 2 * math.pi)
    ctx.fill()
    ctx.set_source_rgb(1, 0.85, 0.4)
    ctx.move_to(gx - 9 * s, gy + 4 * s)
    ctx.curve_to(gx - 8 * s, gy - 10 * s, gx, gy - 22 * s, gx + 1 * s, gy - 26 * s)
    ctx.curve_to(gx + 4 * s, gy - 14 * s, gx + 10 * s, gy - 8 * s, gx + 9 * s, gy + 4 * s)
    ctx.close_path()
    ctx.fill()
    # palms
    palm(ctx, cx - w * 0.17, cy - w * 0.07, 230 * s, -0.22, s)
    palm(ctx, cx - w * 0.02, cy - w * 0.12, 300 * s, 0.12, s)
    palm(ctx, cx - w * 0.27, cy - w * 0.03, 160 * s, -0.35, s * 0.8)


def sky_and_sea(ctx, W, H, horizon, sun_x, sun_r):
    ctx.set_source(grad(ctx, 0, 0, 0, horizon, [(0, SKY_TOP), (0.6, SKY_MID), (1, SKY_LOW)]))
    ctx.rectangle(0, 0, W, horizon)
    ctx.fill()
    random.seed(4)
    for _ in range(int(W * horizon / 9000)):
        x, y = random.uniform(0, W), random.uniform(0, horizon * 0.45)
        ctx.set_source_rgba(1, 1, 1, random.uniform(0.25, 0.8))
        ctx.arc(x, y, random.uniform(0.8, 2.2), 0, 2 * math.pi)
        ctx.fill()
    rg = cairo.RadialGradient(sun_x, horizon, sun_r * 0.6, sun_x, horizon, sun_r * 3.2)
    rg.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.55)
    rg.add_color_stop_rgba(1, 1, 0.6, 0.3, 0)
    ctx.set_source(rg)
    ctx.rectangle(0, 0, W, horizon)
    ctx.fill()
    ctx.save()
    ctx.rectangle(0, 0, W, horizon)
    ctx.clip()
    ctx.set_source_rgb(*SUN)
    ctx.arc(sun_x, horizon, sun_r, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()
    ctx.set_source(grad(ctx, 0, horizon, 0, H, [(0, SEA_TOP), (1, SEA_BOT)]))
    ctx.rectangle(0, horizon, W, H - horizon)
    ctx.fill()
    # sun reflection streaks
    random.seed(7)
    y = horizon + 6
    while y < H:
        t = (y - horizon) / (H - horizon)
        wdt = sun_r * (1.6 - t) * random.uniform(0.6, 1.1)
        ctx.set_source_rgba(1, 0.78, 0.45, 0.55 * (1 - t))
        ctx.rectangle(sun_x - wdt / 2 + random.uniform(-20, 20), y, wdt, 3 + 4 * t)
        ctx.fill()
        y += 10 + 26 * t


def to_pil(surf):
    surf.flush()
    w, h = surf.get_width(), surf.get_height()
    img = Image.frombuffer("RGBA", (w, h), bytes(surf.get_data()), "raw", "BGRA", 0, 1)
    return img.convert("RGB")


# ---------- BANNER 2560x1440 (safe area 1546x423 centered) ----------
W, H = 2560, 1440
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surf)
horizon = 860
sky_and_sea(ctx, W, H, horizon, sun_x=1720, sun_r=150)
island(ctx, 1730, 905, 760, 1.0)
# far small islands
ctx.set_source_rgba(0.10, 0.10, 0.20, 0.8)
for ix, iw in [(400, 260), (2250, 200)]:
    ctx.move_to(ix - iw / 2, horizon)
    ctx.curve_to(ix - iw * 0.3, horizon - iw * 0.18, ix + iw * 0.3, horizon - iw * 0.2, ix + iw / 2, horizon)
    ctx.fill()
banner = to_pil(surf)

d = ImageDraw.Draw(banner)
SX0 = (W - 1546) // 2  # 507
# dark scrim behind text for legibility
scrim = Image.new("L", (W, H), 0)
sd = ImageDraw.Draw(scrim)
sd.rounded_rectangle([SX0 - 40, 520, SX0 + 860, 930], 40, fill=120)
scrim = scrim.filter(ImageFilter.GaussianBlur(40))
banner = Image.composite(Image.new("RGB", (W, H), (5, 12, 30)), banner, scrim)
d = ImageDraw.Draw(banner)

def text_shadow(d, xy, txt, f, fill):
    x, y = xy
    d.text((x + 4, y + 5), txt, font=f, fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=fill)

tag = font(32, "Bold")
tw = d.textlength("KÊNH MÔ PHỎNG SINH TỒN", font=tag)
d.rounded_rectangle([SX0, 540, SX0 + tw + 52, 594], 27, fill=(250, 140, 60))
d.text((SX0 + 26, 548), "KÊNH MÔ PHỎNG SINH TỒN", font=tag, fill=(20, 15, 30))
big = font(100, "Black")
text_shadow(d, (SX0, 622), "THÍ NGHIỆM", big, (255, 255, 255))
text_shadow(d, (SX0, 752), "HOANG ĐẢO", big, (255, 205, 110))
sub = font(38, "SemiBold")
d.text((SX0 + 4, 878), "100 người  •  1 hòn đảo  •  1.000 năm", font=sub, fill=(235, 235, 245))
banner.save("/home/claude/brand/banner.jpg", quality=90)

# ---------- AVATAR 800x800 ----------
A = 800
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, A, A)
ctx = cairo.Context(surf)
hz = 500
sky_and_sea(ctx, A, A, hz, sun_x=400, sun_r=150)
ctx.save()
ctx.translate(400, 0)
ctx.scale(1.0, 1.0)
ctx.restore()
island(ctx, 410, 560, 620, 0.95)
av = to_pil(surf)
av.save("/home/claude/brand/avatar.png")

# preview of avatar as circle
mask = Image.new("L", (A, A), 0)
ImageDraw.Draw(mask).ellipse([0, 0, A, A], fill=255)
prev = Image.new("RGB", (A, A), (255, 255, 255))
prev.paste(av, (0, 0), mask)
prev.resize((200, 200)).save("/home/claude/brand/avatar_preview.png")
# preview of banner safe area
banner.crop((SX0, (H - 423) // 2, SX0 + 1546, (H - 423) // 2 + 423)).save("/home/claude/brand/banner_safe.jpg")
print("done")
