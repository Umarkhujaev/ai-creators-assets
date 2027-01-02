"""17-partiya (2-yanvar): 28-dek raqobatchilar tahlilidagi 3 g'oya.
G6 PDF "Rahbar hisoboti agenti" (4-yan 09:00, fayl post) + 113 karusel "So'rovnoma natijasi + SOP prompti" (6-yan 15:00).
So'rovnoma (4-yan 15:00) API orqali to'g'ridan-to'g'ri yuboriladi."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *
from vis import *

ACC["QO‘LLANMA PDF"] = "#5EE6A8"
PDFCAT = "QO‘LLANMA PDF"


def guide_cover(title, sub, n_pages, items, art=""):
    li = "".join(f'<div class="li" style="font-size:31px"><b style="font-size:31px">{i:02d}</b><span>{t}</span></div>' for i, t in enumerate(items, 1))
    return f'''<div style="flex:1;display:flex;flex-direction:column;gap:26px;padding-top:10px">
<div style="height:330px;position:relative;margin:0 -20px">{art}</div>
<span class="pill">BEPUL QO‘LLANMA · {n_pages} SAHIFA</span>
<h1 style="font-size:86px">{rich(title)}</h1><div class="sub" style="font-size:33px">{rich(sub)}</div>
<div class="card" style="padding:28px 34px;margin-top:auto"><div class="tag" style="margin-bottom:12px">ICHIDA</div><div class="list" style="gap:10px">{li}</div></div></div>'''


def tmpl(title, body, label="SHABLON", fs=29):
    return (f'<div class="card" style="padding:32px 36px"><div class="tag" style="margin-bottom:12px">{label}</div>'
            f'<div style="font-family:Inter Display;font-weight:800;font-size:36px;margin-bottom:12px">{rich(title)}</div>'
            f'<p style="font-size:{fs}px;line-height:1.45;color:#E9E4DA;white-space:pre-line">{esc(body)}</p></div>')


def plist(items, big=False):
    tf, df, pad = (36, 31, "28px 32px") if big else (31, 27, "22px 28px")
    out = '<div style="display:flex;flex-direction:column;gap:16px">'
    for i, (t, p) in enumerate(items, 1):
        out += (f'<div class="card" style="padding:{pad}"><div style="display:flex;gap:16px;align-items:baseline">'
                f'<b style="font-family:Inter Display;color:var(--a);font-size:{tf}px;min-width:50px">{i:02d}</b><div>'
                f'<div style="font-weight:800;font-size:{tf}px;margin-bottom:6px">{esc(t)}</div>'
                f'<div style="font-size:{df}px;line-height:1.4;color:#C9C3B9">{esc(p)}</div></div></div></div>')
    return out + '</div>'


def page(title, inner, intro=""):
    return (f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px">'
            f'<h2 style="font-size:62px">{rich(title)}</h2>{f"<p class=body style=font-size:33px>{rich(intro)}</p>" if intro else ""}{inner}</div>')


def art_hisobot():
    rows = [("💰", "Savdo", "14 ta · 8,4 mln so‘m", "var(--a)"), ("📥", "Lidlar", "31 ta · 45% sotuvga", "#F4EFE6"),
            ("⚠️", "Muammo", "3 ta lid 24 soat javobsiz", "#FF8A7A"), ("➡️", "Ertaga", "Instagram lidlariga qayta qo‘ng‘iroq", "#F4EFE6")]
    body = "".join(f'<div style="display:flex;align-items:center;gap:14px;padding:10px 0;border-bottom:1px solid #2A2A36">'
                   f'<span style="font-size:36px;{EMO}">{e}</span><b style="font-size:24px;color:#9C978F;min-width:120px">{k}</b>'
                   f'<span style="font-size:25px;font-weight:800;color:{c}">{v}</span></div>' for e, k, v, c in rows)
    return (card(250, 0, 560, '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">'
                 '<b style="font-size:28px;color:#F4EFE6">📊 Kunlik hisobot</b><span style="font-size:24px;color:var(--a);font-weight:800">19:00</span></div>' + body, -2) +
            orb("⏰", 120, "9%", "45%") + chip(640, 270, "Claude o‘zi yozadi", 3, True))


# ---------- G6 PDF ----------
REP_PROMPT = ("Sen [kompaniya]ning rahbar yordamchisisan. Har kuni savdo jadvalidan (ustunlar: sana, manba, lid, sotuv soni, summa, menejer, izoh) "
              "bugungi qatorlarni o'qib, rahbar uchun aynan 5 qatorli hisobot yoz:\n"
              "1) Savdo: soni va summasi, kechagi kun bilan farq.\n2) Lidlar: soni, manbalar bo'yicha, sotuvga o'tish %.\n"
              "3) Eng yaxshi natija: kim yoki qaysi manba.\n4) Muammo: javobsiz lid, tushish yoki g'alati raqam.\n"
              "5) Ertaga: bitta aniq ish va mas'ul.\n"
              "Faqat jadvaldagi raqamlarni ishlat, to'qima. Ma'lumot yetishmasa, qaysi ustun bo'shligini yoz.")
SCHED_PROMPT = ("Har kuni 19:00 da Google Drive'dagi «Savdo 2027» jadvalini o'qi va bugungi qatorlar bo'yicha 5 qatorli rahbar hisobotini yoz "
                "(savdo, lidlar, eng yaxshi natija, muammo, ertangi ish). Kechagi kun bilan solishtir. Raqamlarni faqat jadvaldan ol. "
                "Hisobotni shu yerda qoldir, hech kimga yuborma.")
WEEK_PROMPT = ("Mana shu haftaning 7 ta kunlik hisoboti. Haftalik xulosa yoz: umumiy savdo va lidlar, eng yaxshi va eng yomon kun, "
               "takrorlangan muammo, keyingi hafta uchun 3 ta ustuvor ish va har biriga mas'ul.")

G6 = [
    guide_cover("Rahbar hisoboti *agenti*",
                "Har kuni 19:00 da savdo va lidlar bo‘yicha 5 qatorli hisobot — Claude o‘zi yozadi, siz 30 soniyada o‘qiysiz.", 10,
                ["5 qatorli hisobot namunasi", "Savdo jadvali: 7 ta ustun", "Claude Project ko‘rsatmasi", "Kodsiz variant — kuniga 1 daqiqa",
                 "Avtomatik variant — rejali vazifa", "Haftalik xulosa va xavfsizlik"], art_hisobot()),
    page("Nega *5 qator*?", plist([
        ("Savdo", "Soni va summasi, kechagi kun bilan farq."),
        ("Lidlar", "Nechta keldi, qaysi manbadan, nechtasi sotuvga o‘tdi."),
        ("Eng yaxshi natija", "Kim yoki qaysi manba bugun yaxshi ishladi."),
        ("Muammo", "Javobsiz lid, tushish yoki g‘alati raqam."),
        ("Ertangi ish", "Bitta aniq vazifa va uning mas’uli.")]),
        "Rahbarga uzun jadval emas, *qaror uchun kerakli 5 ta fakt* kerak."),
    page("Hisobot *namunasi*", tmpl("2-yanvar · «Baraka» mebel",
        "1) Savdo: 14 ta, 8,4 mln so‘m (kecha 6,1 mln, +38%).\n2) Lidlar: 31 ta — Instagram 19, Telegram 8, qo‘ng‘iroq 4; sotuvga o‘tish 45%.\n"
        "3) Eng yaxshisi: Dilnoza — 6 ta sotuv.\n4) Muammo: Instagram’dan 3 ta lid 24 soatdan beri javobsiz.\n5) Ertaga: Aziz 10:00 gacha shu 3 lidga qo‘ng‘iroq qiladi.", "NAMUNA"),
        "Raqamlar o‘ylab topilgan misol. Sizda hisobot o‘z jadvalingizdan chiqadi."),
    step("01", "Savdo *jadvali*", "Google Sheets’da bitta jadval oching. Menejerlar har sotuv va lidni shu yerga yozadi — hisobotning sifati jadvalga bog‘liq.",
         tmpl("7 ta ustun", "Sana · Manba (Instagram / Telegram / qo‘ng‘iroq) · Lid (ism) · Sotuv soni · Summa · Menejer · Izoh", "USTUNLAR")),
    step("02", "Claude’da *Project* oching", "Nomi: «Rahbar hisoboti». Quyidagi matnni Project ko‘rsatmasiga qo‘ying va [qavs]ni to‘ldiring.",
         tmpl("Project ko‘rsatmasi", REP_PROMPT, "NUSXA OLING", fs=25)),
    step("03", "Kodsiz variant: *kuniga 1 daqiqa*", "Har kuni kechqurun jadvalni yuklab oling (yoki nusxalang), Project’dagi chatga tashlang va bitta so‘z yozing: «hisobot».",
         plist([("Qancha vaqt", "1 daqiqa: yuklash + o‘qish."), ("Kimga mos", "Hamma tariflar; sozlash shart emas."), ("Kamchiligi", "Har kuni o‘zingiz eslashingiz kerak.")])),
    step("04", "Avtomatik variant: *rejali vazifa*", "Claude’da Scheduled tasks bor: pullik tariflarda (Pro, Max, Ultra, Team, Enterprise). Vazifa bulutda ishlaydi — kompyuter o‘chiq bo‘lsa ham.",
         bullets(["claude.ai/scheduled-task → *New task* → *Create with Claude*", "Chastota: *Daily*, vaqt: 19:00",
                  "Google Drive’ni Claude’ga ulang — jadvalni shu orqali o‘qiydi", "Natijalar «Scheduled» bo‘limida saqlanadi"])),
    page("Rejali vazifa uchun *prompt*", tmpl("Vazifa matni", SCHED_PROMPT, "NUSXA OLING", fs=27),
         "Vazifa xabarni o‘zi hech kimga yubormaydi — hisobotni Claude’da ochib o‘qiysiz yoki jamoaga o‘zingiz yuborasiz."),
    page("Haftalik xulosa va *xavfsizlik*", tmpl("Dushanba prompti", WEEK_PROMPT, "BONUS", fs=27) +
         warn("Ehtiyot bo‘ling", "Rejali vazifaga maxfiy fayl, to‘lov yoki siz nomingizdan xabar yuborishni topshirmang. Raqamlarni haftada bir marta jadval bilan solishtiring.")),
    cta("Hisobotni *birga sozlaymiz*", "Segment Team jadval, CRM va Telegram bot bilan to‘liq avtomatik hisobot tizimini o‘rnatadi.",
        ["Hamkoringizga yuboring — u ham vaqt tejasin", "Sozlashda yordam: *@segment_admin*"]),
]

# ---------- 113 karusel: so'rovnoma natijasi + SOP prompti (6-yan 15:00) ----------
def art_sorov():
    opts = [("📊", "Hisobot tayyorlash"), ("💬", "Mijozlarga javob"), ("👀", "Xodim nazorati"), ("📦", "Ombor va buyurtma")]
    body = "".join(f'<div style="display:flex;align-items:center;gap:14px;margin:12px 0;padding:14px 18px;border-radius:16px;background:#20202B">'
                   f'<span style="width:28px;height:28px;border-radius:50%;border:3px solid var(--a)"></span>'
                   f'<span style="font-size:34px;{EMO}">{e}</span><span style="font-size:27px;font-weight:800;color:#F4EFE6">{t}</span></div>'
                   for e, t in opts)
    return (card(200, 0, 640, '<b style="font-size:30px;color:#F4EFE6">Biznesingizda eng ko‘p vaqt qayerga ketadi?</b>' + body, -2) +
            chip(40, 480, "har biriga yechim →", -3, True) + chip(660, 490, "+ SOP prompti", 3))


SOP_PROMPT = ("Men [jarayon]ni og'zaki tushuntiraman: [matn yoki ovozli xabar]. Uni 1 sahifalik SOP'ga aylantir: maqsad, qachon boshlanadi, "
              "raqamlangan qadamlar (har biri buyruq shaklida), mas'ul, vosita, tayyor natija qanday ko'rinadi, 3 ta ko'p uchraydigan xato. "
              "Yangi xodim birinchi kuni o'qib bajara olsin. Oxirida shu jarayonni avtomatlashtirishning 1 ta yo'lini taklif qil.")

P113 = [
    vcover("TIZIM", "Vaqt qayerga *ketyapti*?", "Har bir javobga bittadan tizim yechimi va nusxalanadigan SOP prompti.", art_sorov()),
    tips("", [
        ("📊 Hisobot tayyorlash", "Kunlik 5 qatorli hisobotni Claude yozadi. Tayyor yo‘riqnoma — 4-yanvardagi «Rahbar hisoboti agenti» PDF’ida."),
        ("💬 Mijozlarga javob", "20 ta tayyor javob + FAQ’ni Claude Project’ga yuklang. Operator faqat tekshiradi va yuboradi."),
    ]),
    tips("", [
        ("👀 Xodim nazorati", "Har xodimga 3 ta o‘lchanadigan KPI va kunlik chek-list. Nazorat «ko‘z bilan» emas, raqam bilan."),
        ("📦 Ombor va buyurtma", "Buyurtma qabul qilishning SOP’i va qoldiq jadvali. Kam qolgan tovar haqida har kuni ro‘yxat."),
    ], start=3),
    col_html := page("Hammasining *asosi* — SOP", plist([
        ("Og‘zaki gapni yozing", "Ishni qanday qilishingizni ovozli xabar qilib Claude’ga ayting."),
        ("Claude SOP qiladi", "Qadamlar, mas’ul, vosita, tayyor natija, ko‘p uchraydigan xatolar."),
        ("Xodim sinaydi", "Bir kun SOP bo‘yicha ishlaydi, tushunarsiz joylarni belgilaydi."),
        ("Yangilaysiz", "Tuzatishlarni kiritib, SOP’ni jamoa papkasiga qo‘yasiz.")])),
    prompt_slide("1", "«Jarayonni *SOP*’ga aylantir»", SOP_PROMPT, "To‘liq prompt va do‘kon misoli keyingi xabarda .txt faylda."),
    vslide(card(60, 30, 440, '<div style="font-size:24px;font-weight:800;color:#FF8A7A;margin-bottom:10px">OLDIN</div>'
                '<div style="font-size:27px;color:#E9E4DA;line-height:1.45">«Buyurtma kelsa, qarab, omborga aytib, keyin mijozga yozib qo‘yasan…»</div>', -3) +
           card(540, 60, 480, '<div style="font-size:24px;font-weight:800;color:var(--a);margin-bottom:10px">KEYIN · SOP</div>'
                '<div style="font-size:26px;color:#F4EFE6;line-height:1.5">1. Buyurtmani CRM’ga yoz (5 daq)<br>2. Qoldiqni tekshir<br>3. Mijozga muddatni yoz<br>4. Omborga topshir<br>5. Yetkazishni belgila</div>', 3,
                extra="border-color:var(--a)") + orb("✅", 110, "50%", "88%"),
           "Do‘kon misoli: *oldin → keyin*", "Bir xil ishni endi har qanday xodim bir xil bajaradi.", h=560),
    cta("Natijangizni *izohga* tashlang", "Eng yaxshi SOP’ni kanalda tahlil qilamiz. Bepul 15 daqiqalik biznes-tizim diagnostikasi: @segment_admin.",
        ["Saqlab qo‘ying", "Hamkoringizga yuboring"]),
]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build17"
    print(json.dumps(render([("G6_rahbar-hisoboti", PDFCAT, G6), ("113_sorovnoma-natija-sop", "TIZIM", P113)], out), ensure_ascii=False))
