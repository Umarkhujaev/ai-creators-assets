"""Karusel PNG'laridan Instagram'dagidek "suriladigan" video (slaydlar chapga surilib almashadi).
Foydalanish: python3 slideshow.py posts/<slug> out.mp4
Telegram albomni doim to'r (kollaj) ko'rinishida ko'rsatadi, shuning uchun 2-yanvardan postlar shu video bilan chiqadi.
"""
import sys, subprocess, glob, os

def build(src_dir, out, cover=2.8, hold=4.6, last=3.6, tr=0.5, fps=30):
    fs = sorted(glob.glob(os.path.join(src_dir, "[0-9][0-9].png")))
    n = len(fs)
    durs = [cover] + [hold] * (n - 2) + [last]
    args = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    for f, d in zip(fs, durs):
        args += ["-loop", "1", "-t", f"{d + tr:.2f}", "-framerate", str(fps), "-i", f]
    fc, prev, off = [], "[0:v]", 0.0
    for i in range(n):
        fc.append(f"[{i}:v]scale=1080:1350,setsar=1,format=yuv420p[v{i}]")
    prev = "[v0]"
    for i in range(1, n):
        off += durs[i - 1]
        lab = f"[x{i}]"
        fc.append(f"{prev}[v{i}]xfade=transition=slideleft:duration={tr}:offset={off:.2f}{lab}")
        prev = lab
    args += ["-filter_complex", ";".join(fc), "-map", prev, "-r", str(fps), "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    return sum(durs)

if __name__ == "__main__":
    print(build(sys.argv[1], sys.argv[2]))
