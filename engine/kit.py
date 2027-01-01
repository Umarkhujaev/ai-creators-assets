"""AI CREATORS karusel dvigateli (kit). Import: from kit import *"""

import asyncio, html, json, os, sys
from pathlib import Path
from playwright.async_api import async_playwright

OUT = Path(__file__).parent / "build"
W, H = 1080, 1350

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#0C0C10;overflow:hidden}
body{font-family:'Inter','Inter Display',sans-serif;color:#F4EFE6;-webkit-font-smoothing:antialiased}
.s{position:relative;width:1080px;height:1350px;padding:84px 88px;display:flex;flex-direction:column;overflow:hidden}
.bg-grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:60px 60px;mask-image:radial-gradient(ellipse at 70% 20%,#000 20%,transparent 75%)}
.glow{position:absolute;border-radius:50%;filter:blur(90px);opacity:.55}
.top{position:relative;display:flex;justify-content:space-between;align-items:center;font-size:26px;letter-spacing:.14em;font-weight:700;z-index:2}
.brand{display:flex;align-items:center;gap:14px}
.dot{width:16px;height:16px;border-radius:50%;background:var(--a)}
.cnt{color:#8C8A93;font-weight:600;letter-spacing:.08em;font-variant-numeric:tabular-nums}
.main{position:relative;flex:1;display:flex;flex-direction:column;z-index:2}
.bot{position:relative;display:flex;justify-content:space-between;align-items:center;font-size:24px;color:#8C8A93;font-weight:600;letter-spacing:.06em;z-index:2}
.swipe{display:flex;align-items:center;gap:12px;color:#F4EFE6}
.swipe i{display:inline-block;width:46px;height:2px;background:var(--a);position:relative}
.swipe i:after{content:'';position:absolute;right:0;top:-6px;width:12px;height:12px;border-top:2px solid var(--a);border-right:2px solid var(--a);transform:rotate(45deg)}
.pill{display:inline-flex;align-self:flex-start;align-items:center;gap:12px;padding:12px 26px;border-radius:100px;border:2px solid var(--a);color:var(--a);font-size:24px;font-weight:800;letter-spacing:.16em}
h1{font-family:'Inter Display','Inter';font-weight:800;font-size:112px;line-height:.98;letter-spacing:-.035em}
h1 em,h2 em{font-style:normal;color:var(--a)}
h2{font-family:'Inter Display','Inter';font-weight:800;font-size:76px;line-height:1.02;letter-spacing:-.03em}
.sub{font-size:38px;line-height:1.35;color:#BDB8AF;font-weight:500}
p.body{font-size:40px;line-height:1.42;color:#D8D2C8;font-weight:500}
.num{font-family:'Inter Display';font-weight:800;font-size:220px;line-height:.8;color:transparent;-webkit-text-stroke:3px var(--a);letter-spacing:-.04em}
.code{font-family:'DejaVu Sans Mono',monospace;font-size:30px;line-height:1.5;background:#16161D;border:1px solid #2A2A35;border-radius:22px;padding:30px 34px;color:#F4EFE6;white-space:pre-wrap;word-break:break-all}
.code .c{color:#6E6C78}
.code .k{color:var(--a)}
.ex{display:flex;gap:22px;align-items:flex-start;padding:26px 30px;border-radius:22px;font-size:34px;line-height:1.38;font-weight:500}
.ex.bad{background:rgba(255,90,90,.08);border:1px solid rgba(255,90,90,.25);color:#D9B4B0}
.ex.good{background:rgba(120,230,160,.08);border:1px solid rgba(120,230,160,.28);color:#E4F1E7}
.ex b{flex:none;width:42px;height:42px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:900;margin-top:2px}
.ex.bad b{background:#FF5A5A;color:#0C0C10}.ex.good b{background:#78E6A0;color:#0C0C10}
.card{background:#15151C;border:1px solid #272732;border-radius:30px;padding:38px 40px}
.card h3{font-family:'Inter Display';font-size:42px;font-weight:800;letter-spacing:-.02em;margin-bottom:12px}
.card p{font-size:30px;line-height:1.4;color:#B9B4AB;font-weight:500}
.tag{font-size:22px;font-weight:800;letter-spacing:.14em;color:var(--a)}
.stat{font-family:'Inter Display';font-weight:800;font-size:96px;letter-spacing:-.04em;line-height:1;color:var(--a)}
.lbl{font-size:28px;color:#B9B4AB;font-weight:500;line-height:1.35;margin-top:10px}
.list{display:flex;flex-direction:column;gap:22px}
.li{display:flex;gap:24px;align-items:flex-start;font-size:37px;line-height:1.38;color:#D8D2C8;font-weight:500}
.li b{flex:none;font-family:'Inter Display';font-weight:800;color:var(--a);font-size:37px;min-width:50px}
.step{display:flex;gap:30px;align-items:center}
.badge{flex:none;width:96px;height:96px;border-radius:28px;background:var(--a);color:#0C0C10;display:flex;align-items:center;justify-content:center;font-family:'Inter Display';font-weight:800;font-size:50px}
.big-q{font-family:'Inter Display';font-weight:800;font-size:300px;line-height:.7;color:var(--a);opacity:.9}
"""

ACC = {"YANGILIK": "#FF7A45", "QO‘LLANMA": "#B79CFF", "MONTAJ": "#3FD8C2", "QIZIQARLI": "#FFC94A", "FOYDALI": "#7CC4FF", "INTEGRATSIYA": "#FF6FAE", "STARTAP": "#9BE15D", "BOT": "#4DA3FF", "TIZIM": "#5EE6A8"}


def esc(s):
    return html.escape(s, quote=False)


def rich(s):
    """*so'z* -> <em>so'z</em>, \n -> <br>"""
    out, on = [], False
    for part in esc(s).split("*"):
        out.append(part)
        on = not on
    res = ""
    for i, part in enumerate(esc(s).split("*")):
        res += part if i % 2 == 0 else f"<em>{part}</em>"
    return res.replace("\n", "<br>")


def frame(cat, idx, total, inner, last=False, glow=True):
    a = ACC[cat]
    cnt = f"{idx:02d} / {total:02d}" if total > 1 else ""
    sw = "" if (last or total == 1) else '<span class="swipe">Varaqlang <i></i></span>'
    foot_l = "Instagram @biznes_tizimchi · Telegram @biznes_tizimchilar" if (last or total == 1) else cat
    g = ""
    if glow:
        g = (f'<div class="glow" style="width:640px;height:640px;background:{a};top:-260px;right:-240px"></div>'
             f'<div class="glow" style="width:420px;height:420px;background:{a};bottom:-300px;left:-200px;opacity:.18"></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body style="--a:{a}"><div class="s"><div class="bg-grid"></div>{g}
<div class="top"><div class="brand"><span class="dot"></span>BIZNES TIZIMCHILARI</div><div class="cnt">{cnt}</div></div>
<div class="main">{inner}</div>
<div class="bot"><span>{foot_l}</span>{sw}</div></div></body></html>"""


# ---------- slide builders ----------
def cover(cat, title, sub, visual=""):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:44px;padding-bottom:40px">
{visual}<span class="pill">{cat}</span><h1>{rich(title)}</h1><div class="sub">{rich(sub)}</div></div>"""


def step(n, title, body, extra=""):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px">
<div class="num">{n}</div><h2>{rich(title)}</h2>{f'<p class="body">{rich(body)}</p>' if body else ''}{extra}</div>"""


def exs(bad=None, good=None):
    o = '<div style="display:flex;flex-direction:column;gap:18px">'
    if bad:
        o += f'<div class="ex bad"><b>✕</b><span>{rich(bad)}</span></div>'
    if good:
        o += f'<div class="ex good"><b>✓</b><span>{rich(good)}</span></div>'
    return o + "</div>"


def code(s, size=None):
    s = esc(s)
    lines = []
    for ln in s.split("\n"):
        if ln.startswith("#"):
            lines.append(f'<span class="c">{ln}</span>')
        elif ln.startswith("ffmpeg"):
            lines.append('<span class="k">ffmpeg</span>' + ln[6:])
        else:
            lines.append(ln)
    st = f' style="font-size:{size}px"' if size else ''
    return f'<div class="code"{st}>{"<br>".join(lines)}</div>'


def cta(title, sub, items=None):
    li = ""
    if items:
        li = '<div class="list">' + "".join(f'<div class="li"><b>→</b><span>{rich(x)}</span></div>' for x in items) + "</div>"
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:48px">
<h2 style="font-size:84px">{rich(title)}</h2><div class="sub">{rich(sub)}</div>{li}</div>"""


def prompt_slide(n, title, prompt, note=""):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:36px">
<div class="step"><div class="badge">{n}</div><h2 style="font-size:64px">{rich(title)}</h2></div>
<div class="card" style="position:relative;padding:48px 46px"><div class="tag" style="margin-bottom:18px">PROMPT</div>
<p style="font-size:42px;line-height:1.42;color:#F4EFE6;font-weight:500">{rich(prompt)}</p></div>
{f'<p class="body" style="font-size:30px;color:#9C978F">{rich(note)}</p>' if note else ''}</div>"""



# ---------- qo'shimcha bloklar ----------
def path(*parts):
    chips = '<span style="color:var(--a);font-weight:800;font-size:34px">→</span>'.join(
        f'<span style="padding:14px 24px;border-radius:16px;background:#1A1A22;border:1px solid #2E2E3A;font-size:30px;font-weight:700;color:#F4EFE6">{esc(p)}</span>'
        for p in parts)
    return f'<div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center">{chips}</div>'


def warn(title, text):
    return f'''<div style="display:flex;gap:24px;padding:30px 34px;border-radius:24px;background:rgba(255,201,74,.08);border:1px solid rgba(255,201,74,.35)">
<div style="flex:none;width:48px;height:48px;border-radius:50%;background:#FFC94A;color:#0C0C10;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:30px">!</div>
<div><div style="font-size:35px;font-weight:800;color:#FFD98A;margin-bottom:8px">{rich(title)}</div><div style="font-size:33px;line-height:1.42;color:#E9E1CF;font-weight:500">{rich(text)}</div></div></div>'''


def tips(title, items, start=1):
    big = len(items) <= 2
    tf, df, gp = (58, 39, 90) if big else (46, 33, 56)
    rows = "".join(f'''<div style="display:flex;gap:28px;align-items:flex-start">
<div class="badge" style="width:84px;height:84px;font-size:42px;border-radius:24px">{i}</div>
<div><div style="font-family:'Inter Display';font-weight:800;font-size:{tf}px;letter-spacing:-.02em;line-height:1.1">{rich(t)}</div>
<div style="font-size:{df}px;line-height:1.4;color:#C9C3B9;font-weight:500;margin-top:14px">{rich(d)}</div></div></div>'''
                   for i, (t, d) in enumerate(items, start))
    return f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gp}px">
{f'<h2 style="font-size:64px">{rich(title)}</h2>' if title else ''}{rows}</div>'''


def bullets(items, mark="→"):
    return '<div class="list">' + "".join(f'<div class="li"><b>{mark}</b><span>{rich(x)}</span></div>' for x in items) + "</div>"


def stat_cover(cat, big, title, sub):
    return f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:40px;padding-bottom:40px">
<div style="font-family:'Inter Display';font-weight:800;font-size:250px;line-height:.85;letter-spacing:-.05em;color:var(--a)">{big}</div>
<span class="pill">{cat}</span><h1 style="font-size:100px">{rich(title)}</h1><div class="sub">{rich(sub)}</div></div>'''


def chat_visual(lines):
    """Telegram-ga o'xshash dialog pufakchalari (umumiy, brendsiz)."""
    out = '<div style="display:flex;flex-direction:column;gap:14px;align-self:stretch">'
    for who, t in lines:
        me = who == "me"
        out += f'''<div style="align-self:{'flex-end' if me else 'flex-start'};max-width:78%;padding:20px 26px;border-radius:26px;
font-size:30px;line-height:1.35;font-weight:500;background:{'var(--a)' if me else '#1C1C25'};color:{'#0C0C10' if me else '#E9E4DA'};
border:{'none' if me else '1px solid #2C2C38'}">{esc(t)}</div>'''
    return out + "</div>"



async def _render(posts, outdir):
    from pathlib import Path
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    report = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": W, "height": H})
        for slug, cat, slides in posts:
            assert cat in ACC, f"noma'lum kategoriya: {cat}"
            assert 1 <= len(slides) <= 10, f"{slug}: 1-10 slayd bo'lishi kerak (Telegram albom limiti)"
            d = outdir / slug; d.mkdir(exist_ok=True)
            for f in d.glob("*.png"): f.unlink()
            flags = []
            for i, inner in enumerate(slides, 1):
                await pg.set_content(frame(cat, i, len(slides), inner, last=(i == len(slides))))
                await pg.evaluate("document.fonts.ready")
                over = await pg.evaluate("(()=>{const lim=document.querySelector('.bot').getBoundingClientRect().top+2;const bb=document.querySelector('.bot').getBoundingClientRect().bottom;const tb=document.querySelector('.top').getBoundingClientRect().bottom;return bb>1350-70||[...document.querySelectorAll('.main *')].some(e=>{const r=e.getBoundingClientRect();return r.height>0&&r.top<tb})||[...document.querySelectorAll('.main *')].some(e=>{const r=e.getBoundingClientRect();return r.height>0&&r.bottom>lim})})()")
                await pg.screenshot(path=str(d / f"{i:02d}.png"))
                if over: flags.append(i)
            report[slug] = {"slides": len(slides), "maybe_overflow": flags}
        await b.close()
    return report


def render(posts, outdir):
    """posts: [(slug, CATEGORY, [slide_html, ...]), ...] -> PNG 1080x1350 outdir/slug/NN.png"""
    return asyncio.run(_render(posts, outdir))


def contact_sheet(outdir, out_png, per_row=5):
    from pathlib import Path
    from PIL import Image
    outdir = Path(outdir); rows = []
    for d in sorted(p for p in outdir.iterdir() if p.is_dir()):
        rows.append([Image.open(f).convert("RGB").resize((324, 405)) for f in sorted(d.glob("*.png"))])
    cols = max(len(r) for r in rows)
    sheet = Image.new("RGB", (cols * 334 + 10, len(rows) * 415 + 10), (22, 22, 28))
    for r, ims in enumerate(rows):
        for c, im in enumerate(ims): sheet.paste(im, (10 + c * 334, 10 + r * 415))
    sheet.save(out_png); return out_png
