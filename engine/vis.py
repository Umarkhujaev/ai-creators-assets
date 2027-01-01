"""Mavzuga mos rasmlar (HTML/CSS chizma, brendsiz). 2027-01-01: foydalanuvchi "faqat yozuv emas, odamni ushlab qoladigan rasm ham bo'lsin" dedi.
Har post muqovasi: vcover(cat, title, sub, art) — tepada katta illyustratsiya, pastda sarlavha.
"""
from kit import rich, esc

EMO = "font-family:'Noto Color Emoji';line-height:1"


def vcover(cat, title, sub, art, h1=88):
    return f"""<div style="flex:1;display:flex;flex-direction:column;gap:30px">
<div style="height:600px;position:relative;margin:0 -20px">{art}</div>
<div style="display:flex;flex-direction:column;gap:26px;margin-top:auto;padding-bottom:20px">
<span class="pill">{cat}</span><h1 style="font-size:{h1}px">{rich(title)}</h1>
<div class="sub" style="font-size:34px">{rich(sub)}</div></div></div>"""


def vslide(art, title, body="", h=620):
    """Ichki slayd: tepada rasm, pastda sarlavha va qisqa matn."""
    return f"""<div style="flex:1;display:flex;flex-direction:column;gap:34px;justify-content:center">
<div style="height:{h}px;position:relative;margin:0 -20px">{art}</div>
<h2 style="font-size:64px">{rich(title)}</h2>{f'<p class="body" style="font-size:36px">{rich(body)}</p>' if body else ''}</div>"""


def orb(emoji, size=260, x="50%", y="50%", glow="var(--a)"):
    return (f'<div style="position:absolute;left:{x};top:{y};transform:translate(-50%,-50%);width:{size*1.55}px;height:{size*1.55}px;'
            f'border-radius:50%;background:radial-gradient(circle,{glow} 0%,transparent 62%);opacity:.35"></div>'
            f'<div style="position:absolute;left:{x};top:{y};transform:translate(-50%,-50%);font-size:{size}px;{EMO};'
            f'filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))">{emoji}</div>')


def card(x, y, w, inner, rot=0, pad="22px 26px", bg="#17171F", z=2, extra=""):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;padding:{pad};border-radius:28px;background:{bg};'
            f'border:1px solid #2E2E3C;box-shadow:0 30px 60px rgba(0,0,0,.5);transform:rotate({rot}deg);z-index:{z};{extra}">{inner}</div>')


def tile(x, y, emoji, label, rot=0, w=290):
    return card(x, y, w, f'<div style="display:flex;align-items:center;gap:18px"><span style="font-size:64px;{EMO}">{emoji}</span>'
                f'<span style="font-size:30px;font-weight:800;line-height:1.15;color:#F4EFE6">{esc(label)}</span></div>', rot)


def chip(x, y, text, rot=0, acc=False):
    bg = "var(--a)" if acc else "#1C1C26"
    c = "#0C0C10" if acc else "#F4EFE6"
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;padding:14px 24px;border-radius:100px;background:{bg};color:{c};'
            f'font-size:28px;font-weight:800;white-space:nowrap;border:1px solid #33334A;transform:rotate({rot}deg);box-shadow:0 16px 30px rgba(0,0,0,.45);z-index:3">{esc(text)}</div>')


def phone(x, y, inner, w=360, h=600, rot=0):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:56px;background:#07070A;'
            f'border:10px solid #23232E;box-shadow:0 40px 80px rgba(0,0,0,.6),0 0 0 2px #3A3A4A;transform:rotate({rot}deg);overflow:hidden;z-index:2">'
            f'<div style="position:absolute;top:12px;left:50%;transform:translateX(-50%);width:110px;height:30px;border-radius:20px;background:#000;z-index:5"></div>'
            f'<div style="position:absolute;inset:0;padding:58px 20px 20px;display:flex;flex-direction:column;gap:14px">{inner}</div></div>')


def bar(w, c="#2A2A38", h=14):
    return f'<div style="height:{h}px;width:{w}%;border-radius:8px;background:{c}"></div>'


# ---------------- mavzu rasmlari ----------------
def art_dekabr():
    return (orb("🧠", 230, "50%", "48%") +
            tile(40, 30, "🧊", "3D Builds", -6) + tile(690, 40, "📊", "Sheets — bepul", 5, 300) +
            tile(20, 420, "🔗", "Loyihalar yozishadi", 4, 330) + tile(700, 410, "🎙", "Ovozli topshiriq", -4, 300) +
            chip(395, 520, "Opus 5.6 · Sonnet 5.6", 0, True) + chip(700, 250, "⚠ Desktop: yangilang", 3))


def art_skill():
    code = ("<div style=\"font-family:'JetBrains Mono','DejaVu Sans Mono';font-size:22px;line-height:1.55;color:#C9C3B9\">"
            "<span style='color:var(--a)'>---</span><br>name: <b style='color:#F4EFE6'>tijorat-taklifi</b><br>description: …<br>"
            "<span style='color:var(--a)'>---</span><br>1. Avval so'ra…<br>2. Tuzilma…</div>")
    return (orb("📁", 250, "30%", "46%") +
            card(470, 60, 470, '<div style="display:flex;gap:10px;margin-bottom:16px"><span style="width:14px;height:14px;border-radius:50%;background:#FF6B6B"></span>'
                 '<span style="width:14px;height:14px;border-radius:50%;background:#FFC94A"></span><span style="width:14px;height:14px;border-radius:50%;background:#5EE6A8"></span>'
                 '<span style="margin-left:12px;font-size:22px;font-weight:700;color:#9C978F">SKILL.md</span></div>' + code, 4) +
            tile(520, 400, "🧩", "Claude o‘zi yuklaydi", -3, 380) + chip(70, 470, ".zip → Customize → Skills", -2, True))


def art_reels():
    wave = "".join(f'<span style="width:7px;border-radius:4px;background:var(--a);height:{h}px;opacity:.85"></span>'
                   for h in [12, 30, 18, 44, 26, 52, 20, 38, 14, 46, 28, 56, 22, 40, 16, 34, 24, 48, 18, 30])
    inner = ('<div style="flex:1;border-radius:22px;background:linear-gradient(160deg,#2B2440,#15151D);position:relative;overflow:hidden">'
             f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:150px;{EMO}">🎬</div>'
             '<div style="position:absolute;left:50%;bottom:26px;transform:translateX(-50%);padding:10px 18px;border-radius:12px;background:#000c;'
             'font-size:26px;font-weight:800;color:#fff;white-space:nowrap">oxirigacha <span style="color:var(--a)">KO‘RING</span></div></div>'
             f'<div style="display:flex;gap:5px;align-items:center;height:60px">{wave}</div>')
    return (phone(360, 0, inner, 360, 610, -3) + chip(60, 80, "0–3 s: ilmoq", -5, True) + chip(70, 270, "✂ pauzani kes", 3) +
            chip(720, 130, "whoosh −0,1 s", 4) + chip(735, 330, "−14 LUFS", -3, True) + chip(80, 460, "subtitr so‘zma-so‘z", -2) +
            chip(720, 500, "musiqa −20 dB", 2))


def art_tizim():
    weeks = [("🗺", "1-hafta", "Jarayon xaritasi"), ("📋", "2-hafta", "3 ta SOP"), ("📊", "3-hafta", "5 ta raqam"), ("⚙️", "4-hafta", "Avtomatlashtirish")]
    out = ""
    for i, (e, w, t) in enumerate(weeks):
        x = 40 + (i % 2) * 500
        y = 20 + (i // 2) * 290
        done = i < 2
        out += card(x, y, 460, f'<div style="display:flex;justify-content:space-between;align-items:center">'
                    f'<span style="font-size:80px;{EMO}">{e}</span><span style="width:54px;height:54px;border-radius:16px;display:flex;align-items:center;justify-content:center;'
                    f'font-size:34px;font-weight:900;background:{"var(--a)" if done else "#22222E"};color:#0C0C10">{"✓" if done else ""}</span></div>'
                    f'<div style="font-size:24px;font-weight:700;color:#9C978F;margin-top:14px;letter-spacing:.06em">{w.upper()}</div>'
                    f'<div style="font-size:36px;font-weight:800;color:#F4EFE6;margin-top:6px">{t}</div>', (-2 if i % 2 == 0 else 2))
    return out


def art_startap():
    ideas = [("🏥", "Klinika bot", 20, 40, -5), ("📡", "Tender kuzatuv", 700, 20, 4), ("🛍", "Do‘kon SMM", 0, 300, 3),
             ("📑", "Shartnoma tekshiruv", 690, 280, -3), ("🎓", "Repetitor-bot", 40, 500, -2), ("📈", "Hisobot agenti", 690, 500, 3)]
    return orb("🚀", 270, "50%", "47%") + "".join(tile(x, y, e, t, r, 300) for e, t, x, y, r in ideas)


def art_maxfiylik():
    rings = "".join(f'<div style="position:absolute;left:50%;top:46%;transform:translate(-50%,-50%);width:{s}px;height:{s}px;border-radius:50%;'
                    f'border:2px solid var(--a);opacity:{o}"></div>' for s, o in [(380, .5), (520, .3), (660, .15)])
    return (rings + orb("🛡️", 240, "50%", "46%") + chip(40, 60, "15–27-dekabr testi", -4) + chip(720, 90, "Sift: chat sarlavhalari", 4) +
            chip(60, 470, "✓ Desktop 20.3155.2+", -2, True) + chip(700, 470, "🕶 inkognito chat", 3))


def art_loyihalar():
    nodes = [("👔", "Rahbar", 390, 20), ("💰", "Sotuv", 40, 300), ("🧾", "Moliya", 740, 300), ("📣", "SMM", 390, 450)]
    lines = ('<svg style="position:absolute;inset:0" width="1040" height="600"><g stroke="var(--a)" stroke-width="4" stroke-dasharray="10 12" opacity=".7">'
             '<line x1="520" y1="120" x2="170" y2="360"/><line x1="520" y1="120" x2="870" y2="360"/><line x1="520" y1="120" x2="520" y2="470"/>'
             '<line x1="220" y1="380" x2="820" y2="380"/></g></svg>')
    out = lines
    for e, t, x, y in nodes:
        out += card(x, y, 260, f'<div style="display:flex;align-items:center;gap:16px"><span style="font-size:62px;{EMO}">{e}</span>'
                    f'<span style="font-size:34px;font-weight:800;color:#F4EFE6">{t}</span></div>', 0)
    return out + chip(330, 250, "💬 «Shu hafta holati?»", -3, True) + chip(640, 190, "Allow once", 4)


def art_miniapp():
    items = [("🌷", "Atirgul guldasta", "180 000"), ("🌸", "Lola, 15 dona", "120 000"), ("🎁", "Sovg‘a qutisi", "95 000")]
    rows = "".join(f'<div style="display:flex;align-items:center;gap:14px;padding:12px;border-radius:18px;background:#1A1A24">'
                   f'<span style="font-size:48px;{EMO}">{e}</span><div style="flex:1"><div style="font-size:22px;font-weight:800;color:#F4EFE6">{t}</div>'
                   f'<div style="font-size:20px;color:var(--a);font-weight:800">{p} so‘m</div></div>'
                   f'<span style="width:40px;height:40px;border-radius:12px;background:var(--a);color:#0C0C10;font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center">+</span></div>'
                   for e, t, p in items)
    inner = ('<div style="font-size:28px;font-weight:900;color:#F4EFE6">🌷 Gul do‘koni</div>' + rows +
             '<div style="margin-top:auto;padding:16px;border-radius:18px;background:var(--a);color:#0C0C10;font-weight:900;font-size:24px;text-align:center">Buyurtma berish · 300 000</div>')
    return (phone(340, 0, inner, 380, 610, 3) + chip(40, 90, "Kod yozilmaydi", -4, True) + chip(60, 300, "Claude → index.html", 2) +
            chip(760, 120, "@BotFather", 4) + chip(740, 330, "Menu Button", -3) + chip(70, 500, "bepul hosting", -2) + chip(760, 520, "🛒 katalog", 3, True))


def art_ovoz():
    wave = "".join(f'<span style="width:8px;border-radius:4px;background:#FF6B6B;height:{h}px"></span>'
                   for h in [16, 40, 24, 60, 30, 70, 22, 50, 18, 64, 34, 44, 20])
    inner = ('<div style="text-align:center;margin-top:30px;font-size:22px;color:#9C978F;font-weight:700">kiruvchi qo‘ng‘iroq</div>'
             f'<div style="margin:18px auto 0;width:150px;height:150px;border-radius:50%;background:#22222E;display:flex;align-items:center;justify-content:center;font-size:90px;{EMO}">👔</div>'
             '<div style="text-align:center;font-size:36px;font-weight:900;color:#F4EFE6;margin-top:14px">Rahbar</div>'
             f'<div style="display:flex;gap:5px;align-items:center;justify-content:center;height:80px;margin-top:10px">{wave}</div>'
             '<div style="text-align:center;font-size:22px;color:#E9E1CF;padding:0 10px">«Tezda 50 mln o‘tkazib yubor…»</div>'
             '<div style="margin-top:auto;display:flex;justify-content:space-around"><span style="width:84px;height:84px;border-radius:50%;background:#FF5A5A;display:flex;align-items:center;justify-content:center;font-size:40px">✕</span>'
             '<span style="width:84px;height:84px;border-radius:50%;background:#3DDC84;display:flex;align-items:center;justify-content:center;font-size:40px">✓</span></div>')
    return (phone(350, 0, inner, 370, 610, -3) + chip(40, 100, "⚠ AI ovoz?", -5) +
            chip(50, 300, "🔁 qayta qo‘ng‘iroq", 3, True) + chip(760, 130, "🔑 maxfiy so‘z", 4, True) + chip(745, 350, "✌ ikki tasdiq", -3) +
            chip(70, 500, "rekvizit — yozma", -2))


def art_seriya():
    frames = [("😟", "1-qism", "Muammo"), ("💡", "2-qism", "Burilish"), ("🎉", "3-qism", "Natija")]
    holes = "".join('<span style="width:26px;height:18px;border-radius:5px;background:#0C0C10"></span>' for _ in range(14))
    strip = (f'<div style="position:absolute;left:10px;right:10px;top:150px;padding:26px 24px;background:#1B1B24;border-radius:20px;transform:rotate(-4deg);box-shadow:0 40px 70px rgba(0,0,0,.6)">'
             f'<div style="display:flex;justify-content:space-between;margin-bottom:20px">{holes}</div><div style="display:flex;gap:22px">')
    for e, n, t in frames:
        strip += (f'<div style="flex:1;height:250px;border-radius:16px;background:linear-gradient(160deg,#2F3B3A,#14141C);position:relative;display:flex;align-items:center;justify-content:center">'
                  f'<span style="font-size:130px;{EMO}">{e}</span>'
                  f'<span style="position:absolute;left:14px;top:12px;font-size:22px;font-weight:800;color:var(--a)">{n}</span>'
                  f'<span style="position:absolute;left:14px;bottom:12px;font-size:26px;font-weight:800;color:#F4EFE6">{t}</span></div>')
    strip += f'</div><div style="display:flex;justify-content:space-between;margin-top:20px">{holes}</div></div>'
    return strip + orb("🎬", 130, "86%", "12%") + chip(40, 20, "davomi ertaga…", -4, True)


def art_halol():
    bad = card(40, 60, 520, '<div style="font-size:24px;font-weight:700;color:#9C978F;margin-bottom:10px">AI odatda:</div>'
               '<div style="font-size:38px;font-weight:800;color:#F4EFE6">«Ajoyib g‘oya! 👏 Albatta ishlaydi»</div>', -4)
    good = card(470, 300, 540, '<div style="font-size:24px;font-weight:700;color:var(--a);margin-bottom:10px">To‘g‘ri prompt bilan:</div>'
                '<div style="font-size:34px;font-weight:800;color:#F4EFE6;line-height:1.3">⚠ 3 ta zaif joy<br>📉 2 ta taxminiy raqam<br>🧪 7 kunlik sinov</div>', 3,
                extra="border-color:var(--a)")
    cross = '<div style="position:absolute;left:470px;top:150px;font-size:130px;color:#FF5A5A;font-weight:900;transform:rotate(-8deg);z-index:4;text-shadow:0 10px 30px #000">✕</div>'
    return bad + cross + good + orb("🧐", 160, "16%", "78%")
