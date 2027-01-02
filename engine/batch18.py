"""18-partiya (2-yanvar): raqobatchilardan moslangan 2 ta fayl-post.
114 "AI hidisiz matn" skill (3-yan 15:00, +15:01 .zip), 115 "Kunlik savdo paneli" HTML (5-yan 15:00, +15:01 .html)."""
import sys, json, base64
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *
from vis import *
from batch14 import col, hd


def img64(path):
    return "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()


def art_aihid():
    bad = ["«Albatta! Ajoyib savol!»", "«Bu shunchaki X emas — bu Y»", "«Tez, oson va samarali!»", "«Xulosa qilib aytganda…»"]
    rows = "".join(f'<div style="font-size:27px;color:#C9C3B9;margin:10px 0;text-decoration:line-through;text-decoration-color:#FF6B6B;text-decoration-thickness:3px">{esc(b)}</div>' for b in bad)
    return (card(60, 20, 560, '<div style="font-size:22px;font-weight:800;color:#FF8A7A;margin-bottom:6px">AI HIDI</div>' + rows, -3) +
            card(560, 300, 460, '<div style="font-size:22px;font-weight:800;color:var(--a);margin-bottom:8px">ODAMDEK</div>'
                 '<div style="font-size:29px;color:#F4EFE6;line-height:1.4">«Shu hafta divanlarga 15% chegirma. Yetkazish bepul.»</div>', 3, extra="border-color:var(--a)") +
            orb("👃", 110, "84%", "16%") + chip(80, 470, "SKILL.md · .zip", -2, True))


P114 = [
    vcover("QO‘LLANMA", "Matndagi *AI hidini* yo‘qoting", "O‘zbekcha biznes matnlari uchun tayyor Claude skilli — fayl keyingi xabarda.", art_aihid()),
    tips("AI hidi *qayerdan* keladi?", [
        ("Qolip boshlanish", "«Albatta!», «Ajoyib savol!», «Keling, ko‘rib chiqamiz» — odam bunday gapirmaydi."),
        ("«Bu shunchaki X emas — bu Y»", "Eng tanilgan AI qolipi. Bir matnda bir martadan ko‘p bo‘lsa, darrov seziladi."),
        ("Uchtalik odati", "«Tez, oson va samarali» — har gapda uchta sifat."),
    ]),
    tips("", [
        ("Bo‘sh kuchaytiruvchilar", "«Inqilobiy», «mutlaqo yangi», «juda ham muhim» — aniq fakt o‘rniga."),
        ("Emoji va qalin so‘z", "Har qatorda emoji, har ikkinchi so‘z qalin — o‘qish qiyinlashadi."),
        ("Keraksiz xulosa", "«Xulosa qilib aytganda», «Umid qilamanki, foydali bo‘ldi»."),
    ], start=4),
    vslide(card(40, 20, 470, '<div style="font-size:22px;font-weight:800;color:#FF8A7A;margin-bottom:10px">OLDIN</div>'
                '<div style="font-size:26px;color:#C9C3B9;line-height:1.45">«Albatta! Bugun siz uchun ajoyib yangilik tayyorladik. Bu shunchaki chegirma emas — bu imkoniyat! Tez, oson va qulay!»</div>', -3) +
           card(540, 80, 480, '<div style="font-size:22px;font-weight:800;color:var(--a);margin-bottom:10px">KEYIN</div>'
                '<div style="font-size:28px;color:#F4EFE6;line-height:1.45">«Shu hafta barcha divanlarga 15% chegirma. Toshkent bo‘ylab yetkazish bepul. Narxlar uchun «katalog» deb yozing.»</div>', 3,
                extra="border-color:var(--a)"),
           "Bir xil xabar: *oldin → keyin*", "Qisqa gap, aniq raqam, bitta chaqiruv. Raqamlar faqat siz berganidan.", h=520),
    col_fix := step("✓", "Skillni *o‘rnating*", "Keyingi xabardagi ai-hidisiz-matn.zip faylini yuklab oling.",
                    bullets(["Claude → *Customize → Skills → Add* → .zip’ni tanlang",
                             "Settings → Capabilities’da fayl yaratish va kod bajarish yoqilgan bo‘lsin",
                             "Sinab ko‘ring: «Shu postni tahrirla: [matn]»",
                             "Claude Code’da: papkani ~/.claude/skills/ ga qo‘ying"])),
    cta("Matningizni *odamdek* qiling", "Oldingi va keyingi variantni izohga tashlang — eng yaxshisini kanalda ko‘rsatamiz.",
        ["Saqlab qo‘ying", "SMM qiladigan hamkasbingizga yuboring"]),
]


def art_panel():
    return (phone(345, 0, f'<img src="{img64("/home/claude/panel_top.png")}" style="width:100%;border-radius:18px">', 370, 610, -3) +
            chip(30, 90, "Internetsiz", -4, True) + chip(40, 290, "Ro‘yxatsiz", 3) + chip(30, 490, "1 ta .html", -2) +
            chip(770, 110, "Maqsad %", 4, True) + chip(770, 310, "Kunlik reja", -3) + chip(770, 500, "CSV", 3))


PANEL_PROMPT = ("Bu HTML faylni biznesimga moslab o'zgartir: [soha]. Manbalar ro'yxati: [Instagram, do'kon, ...]. "
                "Qo'shimcha ustun: [masalan, menejer ismi]. Haftalik jami va eng yaxshi kunni ko'rsatadigan blok qo'sh. "
                "Bitta fayl bo'lib qolsin, tashqi kutubxona ishlatma. Ma'lumotni faqat brauzerda saqla.")

P115 = [
    vcover("BOT", "Kunlik *savdo paneli* — tayyor fayl", "Telefon yoki kompyuterda ochasiz: savdo, oylik maqsad va bugungi 3 ta ish bitta sahifada.", art_panel()),
    vslide(card(60, 0, 500, f'<img src="{img64("/home/claude/panel_mid.png")}" style="width:100%;border-radius:14px">', -2, pad="14px") +
           chip(620, 80, "+ savdo qo‘shish", 3, True) + chip(610, 260, "manbalar bo‘yicha jami", -3) + chip(640, 430, "✓ bugungi 3 ish", 2, True),
           "Nima *qila oladi*?", "Savdoni sana va manba bilan yozasiz — panel oy jami, maqsadga qolgan summa va kuniga qancha sotish kerakligini hisoblaydi.", h=580),
    tips("3 qadamda *boshlang*", [
        ("Faylni yuklab oling", "Keyingi xabardagi savdo-paneli.html — telefon yoki kompyuterga saqlang."),
        ("Brauzerda oching", "Chrome yoki Safari. Internet kerak emas, ma’lumot shu brauzerda qoladi."),
        ("Maqsadni kiriting", "Oylik savdo maqsadi — va har kuni 1 daqiqada savdoni yozib boring."),
    ]),
    prompt_slide("1", "Claude bilan *moslang*", PANEL_PROMPT, "Faylni Claude chatiga tashlab, shu promptni yozing — o‘zgargan faylni qaytaradi."),
    col(hd('!', "Bilib *qo‘ying*"),
        warn("Ma’lumot qayerda?", "Faqat shu brauzer xotirasida. Brauzer tarixini tozalasangiz, yo‘qoladi — haftada bir marta CSV yuklab oling."),
        bullets(["Bir nechta xodim uchun umumiy jadval kerak bo‘lsa — Google Sheets yoki CRM",
                 "Panelni o‘zgartirib, jamoangizga tarqatsangiz bo‘ladi"]), gap=36),
    cta("Panel *yoqdimi*?", "Izohda yozing: yana qanday ko‘rsatkich kerak? Keyingi versiyaga qo‘shamiz.",
        ["Saqlab qo‘ying", "Do‘koni bor do‘stingizga yuboring"]),
]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build18"
    print(json.dumps(render([("114_ai-hidisiz-matn", "QO‘LLANMA", P114), ("115_savdo-paneli", "BOT", P115)], out), ensure_ascii=False))
