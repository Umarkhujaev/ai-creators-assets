"""Tezkor yangilik postlari (bitta rasm + izoh; navbat limitini tejash uchun). 2-yanvar."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *
from vis import *


def art_2x():
    bar = lambda w, c: f'<div style="height:22px;border-radius:12px;background:#262632;margin:10px 0"><div style="height:22px;border-radius:12px;width:{w}%;background:{c}"></div></div>'
    return (card(120, 20, 560, '<div style="font-size:24px;font-weight:800;color:#9C978F">HAFTALIK LIMIT</div>'
                 '<div style="font-size:26px;color:#F4EFE6;margin-top:12px">Aksiya paytida</div>' + bar(30, "var(--a)") +
                 '<div style="font-size:26px;color:#F4EFE6;margin-top:10px">4-yanvardan</div>' + bar(60, "#FF8A7A"), -3) +
            orb("⏳", 170, "82%", "30%") + chip(80, 420, "2x · 4-yanvar 05:00 gacha", -3, True) + chip(620, 470, "Pro · Max · Ultra · Team", 3))


def art_arzon():
    t = [("🆓", "Free tarif", 40, 30, -4), ("🎟", "7 kunlik Guest Pass", 590, 20, 4), ("📅", "Yillik Pro: $17/oy", 30, 300, 3), ("🚀", "Startaplar dasturi", 590, 290, -3)]
    return "".join(tile(x, y, e, l, r, 380) for e, l, x, y, r in t) + chip(330, 530, "promo-kod yo‘q — aldanmang", 0, True)


NEWS = [
    ("N01_2x-limit-tugaydi", "YANGILIK", vcover("YANGILIK", "*2 barobar limit* 3-yanvar tunda tugaydi",
        "Pullik tariflardagi bayram aksiyasi 4-yanvar soat 05:00 da (Toshkent) yakunlanadi. Og‘ir ishlarni hozir qiling.", art_2x())),
    ("N02_claude-arzon-yollar", "FOYDALI", vcover("FOYDALI", "Claude’ni *arzonroq* ishlatish: 4 yo‘l",
        "Faqat rasmiy imkoniyatlar: bepul tarif, 7 kunlik sinov, yillik to‘lov va startaplar dasturi.", art_arzon())),
]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build_news"
    print(json.dumps(render([(s, c, [p]) for s, c, p in NEWS], out), ensure_ascii=False))
