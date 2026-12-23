"""Fermer Reels: tiniqlash + hook + CTA + ovoz -14 LUFS + muqova.
Foydalanish: python3 make.py <manba> <slug>   (matnlar POSTS ichida)
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/usr/share/fonts/opentype/inter/"
BLACK = F + "InterDisplay-Black.otf"
BOLD = F + "InterDisplay-Bold.otf"
SEMI = F + "Inter-SemiBold.otf"
ACC = (255, 196, 61)        # oltin-sariq (fermer iliq palitrasi)
GREEN = (126, 217, 87)
OUT = "/home/claude/fermer/out"
os.makedirs(OUT, exist_ok=True)

POSTS = json.load(open("/home/claude/fermer/posts.json"))


def font(p, s):
    return ImageFont.truetype(p, s)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def hook_png(path, kicker, text, accent_word, hy=150):
    W, H = 1080, 1920
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font(BLACK, 74)
    lines = wrap(d, text, f, 860)
    lh = 88
    boxh = 70 + 56 + len(lines) * lh + 40
    x0, y0 = 70, hy
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 6, y0 + 14, W - x0 + 6, y0 + boxh + 14), 44, fill=(0, 0, 0, 110))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, W - x0, y0 + boxh), 44, fill=(255, 255, 255, 245))
    kf = font(BOLD, 34)
    kw = d.textlength(kicker, font=kf)
    d.rounded_rectangle((x0 + 50, y0 + 44, x0 + 50 + kw + 40, y0 + 96), 26, fill=ACC)
    d.text((x0 + 70, y0 + 50), kicker, font=kf, fill=(25, 20, 10))
    y = y0 + 126
    for ln in lines:
        x = x0 + 50
        for i, w in enumerate(ln.split()):
            col = (214, 120, 20) if w.strip(".,?!…").lower() in accent_word else (20, 18, 16)
            d.text((x, y), w, font=f, fill=col)
            x += d.textlength(w + " ", font=f)
        y += lh
    im.save(path)


def cta_png(path, text, y0=1290):
    W, H = 1080, 1920
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font(BOLD, 46)
    tw = d.textlength(text, font=f)
    x0 = (W - tw) / 2 - 46; x1 = (W + tw) / 2 + 46; y1 = y0 + 104
    d.rounded_rectangle((x0, y0, x1, y1), 52, fill=(20, 18, 16, 235))
    d.rounded_rectangle((x0, y0, x1, y1), 52, outline=ACC, width=4)
    d.text(((W - tw) / 2, y0 + 24), text, font=f, fill=(255, 255, 255))
    im.save(path)


def cover(src, t, path, title, sub):
    tmp = path + ".src.jpg"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1",
                    "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,unsharp=5:5:0.6", tmp], check=True)
    im = Image.open(tmp).convert("RGBA")
    W, H = im.size
    grad = Image.new("L", (1, H))
    for y in range(H):
        grad.putpixel((0, y), int(max(0, (y - H * 0.48) / (H * 0.52)) ** 1.3 * 235))
    dark = Image.new("RGBA", (W, H), (8, 6, 4, 255)); dark.putalpha(grad.resize((W, H)))
    im = Image.alpha_composite(im, dark)
    d = ImageDraw.Draw(im)
    f = font(BLACK, 118)
    lines = wrap(d, title.upper(), f, 960)
    y = H - 330 - len(lines) * 128 - 60
    sf = font(BOLD, 40); sw = d.textlength(sub, font=sf)
    d.rounded_rectangle((60, y - 92, 60 + sw + 52, y - 26), 33, fill=ACC)
    d.text((86, y - 84), sub, font=sf, fill=(25, 20, 10))
    for ln in lines:
        d.text((60 + 5, y + 6), ln, font=f, fill=(0, 0, 0, 160))
        d.text((60, y), ln, font=f, fill=(255, 255, 255))
        y += 128
    d.text((62, H - 170), "@ai_segment", font=font(SEMI, 38), fill=(235, 230, 220))
    im.convert("RGB").save(path, quality=92)
    os.remove(tmp)


def build(slug):
    p = POSTS[slug]
    src = p["src"]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode())
    hook = f"{OUT}/{slug}_hook.png"; cta = f"{OUT}/{slug}_cta.png"
    hook_png(hook, p["kicker"], p["hook"], set(w.lower() for w in p["accent"]), p.get("hook_y", 150))
    cta_png(cta, p["cta"], p.get("cta_y", 1290))
    cover(src, p["cover_t"], f"{OUT}/{slug}_cover.jpg", p["cover_title"], p["cover_sub"])
    cs = max(dur - 3.2, 4)
    vf = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,"
          "unsharp=5:5:0.55:3:3:0.0,eq=contrast=1.04:saturation=1.07,format=yuv420p[v0];"
          "[1:v]format=rgba,fade=t=in:st=0.15:d=0.25:alpha=1,fade=t=out:st=2.9:d=0.35:alpha=1[h];"
          f"[2:v]format=rgba,fade=t=in:st={cs:.2f}:d=0.3:alpha=1[c];"
          "[v0][h]overlay=0:0:enable='between(t,0,3.3)'[v1];"
          f"[v1][c]overlay=0:0:enable='gte(t,{cs:.2f})',format=yuv420p[v]")
    out = f"{OUT}/{slug}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src,
                    "-loop", "1", "-t", str(dur), "-i", hook, "-loop", "1", "-t", str(dur), "-i", cta,
                    "-filter_complex", vf, "-map", "[v]", "-map", "0:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-profile:v", "high", "-level", "4.2",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", str(dur), out], check=True)
    print(slug, round(dur, 1), "s", os.path.getsize(out) // 1024 // 1024, "MB")


if __name__ == "__main__":
    for s in sys.argv[1:]:
        build(s)
