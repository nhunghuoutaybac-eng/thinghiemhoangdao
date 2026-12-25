import json, math, sys, subprocess, re
import numpy as np, cv2
import cairocffi as cairo
from PIL import Image, ImageDraw
from art import font, W, H
import os, importlib.util
EP_DIR = os.environ.get('EP_DIR', '.')
_spec = importlib.util.spec_from_file_location('shots', os.path.join(EP_DIR, 'shots.py'))
SH = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(SH)

SC = 1.5
FW, FH = int(W * SC), int(H * SC)
FPS = 30
TIMING = json.load(open(os.path.join(EP_DIR, 'timing.json')))
LINES = [l for _, l in json.load(open(os.path.join(EP_DIR, 'lines.json')))]
OUT = (40, 30, 30)


def render_base(shot):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH)
    c = cairo.Context(s)
    c.scale(SC, SC)
    shot['bg'](c)
    s.flush()
    img = Image.frombuffer("RGBA", (FW, FH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    if shot.get('big'):
        d = ImageDraw.Draw(img)
        txt, sub = shot['big']
        size = 190 if len(txt) <= 6 else 120
        d.text((FW / 2, FH / 2 - 60), txt, font=font(size, "Black"), fill=(235, 80, 80), anchor="mm",
               stroke_width=8, stroke_fill=OUT)
        d.text((FW / 2, FH / 2 + 110), sub, font=font(56, "ExtraBold"), fill=OUT, anchor="mm")
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)


def tag_layer(t):
    size = int(t['size'] * SC)
    f = font(size, "Black")
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    tw = tmp.textlength(t['text'], font=f)
    pad = size * 0.45
    w, h = int(tw + pad * 2), int(size * 1.45)
    L = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([15 + 6, 15 + 7, 15 + w + 6, 15 + h + 7], int(20 * SC / 1.5), fill=OUT + (255,))
    d.rounded_rectangle([15, 15, 15 + w, 15 + h], int(20 * SC / 1.5), fill=tuple(t['bg']) + (255,), outline=OUT + (255,), width=6)
    d.text((15 + pad, 15 + h / 2), t['text'], font=f, fill=tuple(t['fg']), anchor="lm")
    L = L.rotate(t['angle'], resample=Image.BICUBIC, expand=True)
    return np.array(L), (t['x'] * SC, t['y'] * SC)


def cal_layer(year):
    s = 1.0
    w, h = int(165 * SC), int(180 * SC)
    L = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([8, 10, w + 8, h + 10], 24, fill=OUT + (255,))
    d.rounded_rectangle([0, 0, w, h], 24, fill=(255, 255, 255, 255), outline=OUT + (255,), width=7)
    d.rounded_rectangle([0, 0, w, int(68 * SC / 1.5 * 1.5)], 24, fill=(235, 70, 70, 255), outline=OUT + (255,), width=7)
    d.text((w / 2, 34 * SC / 1.5 * 1.5), getattr(SH, "CAL_LABEL", "NĂM"), font=font(int(38 * SC / 1.5 * 1.5 / 1.2), "Black"), fill=(255, 255, 255), anchor="mm")
    ys = str(year)
    fs = int({1: 130, 2: 120, 3: 95, 4: 72}[len(ys)] * SC / 1.5 * 1.5 / 1.2)
    d.text((w / 2, h / 2 + 40), ys, font=font(fs, "Black"), fill=OUT, anchor="mm")
    return np.array(L), (1160 * SC, 165 * SC)


def caption_layer(text):
    f = font(int(42 * SC), "ExtraBold")
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    tw = tmp.textlength(text, font=f)
    w, h = int(tw + 60), int(42 * SC * 1.8)
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.text((w / 2, h / 2), text, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(30, 22, 22))
    return np.array(L), (FW / 2, FH - 52 * SC)


def blend(frame, rgba, cx, cy, scale=1.0):
    if scale != 1.0:
        nh, nw = max(2, int(rgba.shape[0] * scale)), max(2, int(rgba.shape[1] * scale))
        rgba = cv2.resize(rgba, (nw, nh), interpolation=cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(FW, x0 + w), min(FH, y0 + h)
    if xa >= xb or ya >= yb:
        return
    sub = rgba[ya - y0:yb - y0, xa - x0:xb - x0]
    a = sub[:, :, 3:4].astype(np.float32) / 255.0
    src = sub[:, :, 2::-1].astype(np.float32)  # RGBA -> BGR
    dst = frame[ya:yb, xa:xb].astype(np.float32)
    frame[ya:yb, xa:xb] = (src * a + dst * (1 - a)).astype(np.uint8)


def pop(t):
    if t < 0:
        return 0.0
    if t >= 0.32:
        return 1.0
    x = t / 0.32
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def chunks(text, maxc=26):
    t = text.replace("Gen Z", "Gen\u00a0Z")
    clauses = [c.strip() for c in re.split(r'(?<=[.,:?!])\s+', t) if c.strip()]
    out = []
    for cl in clauses:
        words = cl.split()
        n = max(1, math.ceil(len(cl) / maxc))
        per = math.ceil(len(words) / n)
        for i in range(0, len(words), per):
            out.append(' '.join(words[i:i + per]))
    res = []
    for c in out:
        if res and len(c) < 9 and len(res[-1]) + len(c) < 32:
            res[-1] += " " + c
        else:
            res.append(c)
    return [c.rstrip('.,:').replace("\u00a0", " ") for c in res]


def build_timeline():
    items = []  # (start, end, shot_index tuple)
    caps = []
    for i, (idx, st, du) in enumerate(TIMING):
        group = SH.SHOTS[i]
        end_line = TIMING[i + 1][1] if i + 1 < len(TIMING) else st + du + 1.5
        line = LINES[i]
        anchors = SH.ANCH.get(i)
        if anchors:
            starts = [st]
            for a in anchors[1:]:
                pos = line.find(a)
                assert pos >= 0, (i, a)
                starts.append(st + du * pos / len(line))
        else:
            tot = sum(s['w'] for s in group)
            starts, t = [], st
            for s in group:
                starts.append(t); t += (end_line - st) * s['w'] / tot
        for j in range(len(group)):
            e = starts[j + 1] if j + 1 < len(group) else end_line
            items.append((starts[j], e, (i, j)))
        cs = chunks(LINES[i])
        weights = [len(c) + 4 for c in cs]
        tw = sum(weights)
        t = st
        for c, wgt in zip(cs, weights):
            d = du * wgt / tw
            caps.append((t, t + d, c.upper()))
            t += d
    return items, caps


class Framer:
    def __init__(self):
        self.items, self.caps = build_timeline()
        self.cache, self.capcache = {}, {}

    def shot_frame(self, t):
        items = self.items
        k = next((i for i, x in enumerate(items) if x[0] <= t < x[1]), len(items) - 1)
        s0, s1, key = items[k]
        if key not in self.cache:
            if len(self.cache) > 3:
                self.cache.pop(next(iter(self.cache)))
            shot = SH.SHOTS[key[0]][key[1]]
            self.cache[key] = (render_base(shot), [tag_layer(tg) for tg in shot['tags']], cal_layer(shot['cal']) if shot['cal'] else None)
        base, tags, cal = self.cache[key]
        lt, dur = t - s0, s1 - s0
        z = 1.0 + 0.06 * (lt / max(dur, 0.1))
        fx = 0.5 + (0.04 if (key[0] + key[1]) % 2 else -0.04) * (lt / max(dur, 0.1))
        M = np.float32([[z, 0, (1 - z) * FW * fx], [0, z, (1 - z) * FH * 0.5]])
        frame = cv2.warpAffine(base, M, (FW, FH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if cal is not None:
            p = pop(lt - 0.05)
            if p > 0: blend(frame, cal[0], *cal[1], scale=p)
        for i, (rgba, pos) in enumerate(tags):
            p = pop(lt - 0.15 - 0.2 * i)
            if p > 0: blend(frame, rgba, *pos, scale=p)
        return frame

    def caption_at(self, t):
        for cs, ce, ctext in self.caps:
            if cs <= t < ce:
                return ctext
        return None


def main(t0=0.0, t1=None, out='silent.mp4'):
    items, caps = build_timeline()
    total = items[-1][1]
    t1 = total if t1 is None else min(t1, total)
    cache = {}
    capcache = {}
    proc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{FW}x{FH}', '-r', str(FPS),
                             '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out],
                            stdin=subprocess.PIPE)
    n0, n1 = int(t0 * FPS), int(t1 * FPS)
    k = 0
    for n in range(n0, n1):
        t = n / FPS
        while k + 1 < len(items) and items[k][1] <= t:
            k += 1
        while k > 0 and items[k][0] > t:
            k -= 1
        s0, s1, key = items[k]
        if key not in cache:
            if len(cache) > 3:
                cache.pop(next(iter(cache)))
            shot = SH.SHOTS[key[0]][key[1]]
            base = render_base(shot)
            tags = [tag_layer(tg) for tg in shot['tags']]
            cal = cal_layer(shot['cal']) if shot['cal'] else None
            cache[key] = (base, tags, cal)
        base, tags, cal = cache[key]
        lt = t - s0
        dur = s1 - s0
        z = 1.0 + 0.06 * (lt / max(dur, 0.1))
        fx = 0.5 + (0.04 if (key[0] + key[1]) % 2 else -0.04) * (lt / max(dur, 0.1))
        M = np.float32([[z, 0, (1 - z) * FW * fx], [0, z, (1 - z) * FH * 0.5]])
        frame = cv2.warpAffine(base, M, (FW, FH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if cal is not None:
            p = pop(lt - 0.05)
            if p > 0:
                blend(frame, cal[0], *cal[1], scale=p)
        for i, (rgba, pos) in enumerate(tags):
            p = pop(lt - 0.15 - 0.2 * i)
            if p > 0:
                blend(frame, rgba, *pos, scale=p)
        for (cs, ce, ctext) in caps:
            if cs <= t < ce:
                if ctext not in capcache:
                    capcache[ctext] = caption_layer(ctext)
                blend(frame, *capcache[ctext][:1], *capcache[ctext][1])
                break
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    proc.wait()
    print('done', out, n1 - n0, 'frames')


if __name__ == '__main__':
    a = sys.argv
    main(float(a[1]) if len(a) > 1 else 0.0, float(a[2]) if len(a) > 2 else None, a[3] if len(a) > 3 else 'silent.mp4')
