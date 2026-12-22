import json, subprocess, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw
import render as R
from art import font

TIM = R.TIMING
def L(a, b):  # lines a..b inclusive -> (start,end) in source audio
    return (TIM[a][1], TIM[b + 1][1] if b + 1 < len(TIM) else min(TIM[b][1] + TIM[b][2] + 0.4, TIM[-1][1] + TIM[-1][2] - 0.05))

# shorts.json trong thư mục tập: [{"name": "short1", "title": "DÒNG 1\nDÒNG 2", "lines": [[14, 18]]}, ...]
# "ask" (tuỳ chọn): câu hỏi kéo bình luận hiện ở 3,5 giây cuối, ví dụ "BẠN ĐỨNG VỀ PHE NÀO?"
SHORTS = [(s["name"], s["title"], [L(a, b) for a, b in s["lines"]], s.get("ask", "BẠN ĐỨNG VỀ PHE NÀO?\nBÌNH LUẬN NGAY")) for s in json.load(open(os.path.join(R.EP_DIR, "shorts.json")))]
VW, VH = 1080, 1920
BG = (30, 27, 35)


def header(title):
    img = Image.new("RGB", (VW, VH), (35, 28, 40))
    d = ImageDraw.Draw(img)
    # dải trang trí
    d.rectangle([0, 0, VW, 90], fill=(250, 140, 60))
    d.text((VW / 2, 45), f"THÍ NGHIỆM HOANG ĐẢO  •  TẬP {os.path.basename(os.path.normpath(R.EP_DIR))[2:].lstrip('0')}", font=font(38, "Black"), fill=(40, 30, 30), anchor="mm")
    y = 330
    for i, line in enumerate(title.split("\n")):
        d.text((VW / 2, y + i * 100), line, font=font(78, "Black"), fill=(255, 205, 60) if i == 0 else (255, 255, 255),
               anchor="mm", stroke_width=6, stroke_fill=(20, 15, 20))
    d.text((VW / 2, 1690), "Xem bản đầy đủ trên kênh", font=font(40, "Bold"), fill=(220, 220, 230), anchor="mm")
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)


def cap_layer(text):
    f = font(70, "Black")
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    words, lines, cur = text.split(), [], ""
    for w in words:
        if tmp.textlength((cur + " " + w).strip(), font=f) > VW - 120 and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    h = 95 * len(lines) + 30
    L_ = Image.new("RGBA", (VW, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(L_)
    for i, ln in enumerate(lines):
        d.text((VW / 2, 60 + i * 95), ln, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=9, stroke_fill=(20, 15, 20))
    return np.array(L_)


def ask_layer(text):
    lines = text.split("\n")
    L_ = Image.new("RGBA", (VW, 110 * len(lines) + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(L_)
    d.rounded_rectangle([40, 10, VW - 40, L_.height - 10], 30, fill=(235, 70, 70, 245), outline=(20, 15, 20, 255), width=8)
    for i, ln in enumerate(lines):
        d.text((VW / 2, 70 + i * 105), ln, font=font(64 if i == 0 else 50, "Black"), fill=(255, 255, 255), anchor="mm")
    return np.array(L_)


def make(name, title, segs, ask=None):
    fr = R.Framer()
    head = header(title)
    asklay = ask_layer(ask) if ask else None
    capc = {}
    # âm thanh
    parts = []
    for i, (a, b) in enumerate(segs):
        parts.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]")
    filt = ";".join(parts) + ";" + "".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1[out]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(R.EP_DIR, "voice.mp3"), "-filter_complex", filt, "-map", "[out]", os.path.join(R.EP_DIR, f"{name}.wav")], check=True)
    total = sum(b - a for a, b in segs)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{VW}x{VH}", "-r", "30", "-i", "-",
                          "-i", os.path.join(R.EP_DIR, f"{name}.wav"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(R.EP_DIR, f"{name}.mp4")], stdin=subprocess.PIPE)
    sh = int(VW * 1080 / 1920)  # 608
    y0 = 620
    n = int(total * 30)
    for k in range(n):
        t = k / 30
        acc = 0
        for a, b in segs:
            if t < acc + (b - a):
                src = a + (t - acc); break
            acc += b - a
        else:
            src = segs[-1][1] - 0.01
        frame = head.copy()
        hf = fr.shot_frame(src)
        frame[y0:y0 + sh] = cv2.resize(hf, (VW, sh), interpolation=cv2.INTER_AREA)
        cv2.rectangle(frame, (0, y0), (VW - 1, y0 + sh), (20, 15, 20), 6)
        c = fr.caption_at(src)
        if c:
            if c not in capc: capc[c] = cap_layer(c)
            R.FW, R.FH = VW, VH
            lay = capc[c]
            R.blend(frame, lay, VW / 2, y0 + sh + 40 + lay.shape[0] / 2)
            R.FW, R.FH = 1920, 1080
        if asklay is not None and t > total - 3.5:
            R.FW, R.FH = VW, VH
            R.blend(frame, asklay, VW / 2, VH - 30 - asklay.shape[0] / 2)
            R.FW, R.FH = 1920, 1080
        # thanh tiến trình
        cv2.rectangle(frame, (0, VH - 14), (int(VW * t / total), VH), (60, 205, 255), -1)
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    return total


if __name__ == "__main__":
    for name, title, segs, ask in SHORTS:
        if len(sys.argv) > 1 and name not in sys.argv[1:]:
            continue
        print(name, round(make(name, title, segs, ask), 1))
