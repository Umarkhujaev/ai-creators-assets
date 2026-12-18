"""14-partiya: 21-dek 08:00, 12:00, 16:00, 20:00 (biznesni avtomatlashtirish urg'usi bilan)."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []


def col(*parts, gap=40):
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">' + "".join(parts) + '</div>'


def hd(n, t):
    return f'<div class="num">{n}</div><h2>{rich(t)}</h2>'


def pb(t, style=""):
    return f'<p class="body"{style}>{rich(t)}</p>'


def bigstats(items):
    cells = "".join(
        f'<div style="padding:30px 30px;border-radius:24px;background:#15151D;border:1px solid #2C2C38">'
        f'<div style="font-family:\'Inter Display\';font-size:72px;font-weight:800;letter-spacing:-.03em;color:var(--a);line-height:1">{esc(n)}</div>'
        f'<div style="font-size:29px;font-weight:600;color:#C9C3B9;margin-top:14px;line-height:1.3">{esc(t)}</div></div>'
        for n, t in items)
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{cells}</div>'


def groups(rows):
    """[(guruh nomi, [nomlar...]), ...] -> nomlar chiplari guruhlab."""
    out = '<div style="display:flex;flex-direction:column;gap:26px">'
    for i, (g, names) in enumerate(rows):
        chips_ = "".join(
            f'<span style="padding:12px 20px;border-radius:14px;background:{"var(--a)" if i == 0 else "#1A1A22"};'
            f'border:1px solid {"transparent" if i == 0 else "#2E2E3A"};font-size:28px;font-weight:700;'
            f'color:{"#0C0C10" if i == 0 else "#F4EFE6"}">{esc(n)}</span>' for n in names)
        out += (f'<div><div style="font-size:25px;font-weight:700;color:#9C978F;margin-bottom:12px;letter-spacing:.04em">{esc(g)}</div>'
                f'<div style="display:flex;flex-wrap:wrap;gap:10px">{chips_}</div></div>')
    return out + '</div>'


def two_cols(lt, litems, rt, ritems):
    def box(t, items, good):
        c = "#9BE15D" if good else "#FF7A7A"
        mk = "✓" if good else "✕"
        li = "".join(f'<div style="display:flex;gap:14px;font-size:30px;line-height:1.35;color:#E9E1CF;font-weight:500">'
                     f'<b style="color:{c};flex:none">{mk}</b><span>{rich(x)}</span></div>' for x in items)
        return (f'<div style="flex:1;padding:30px 28px;border-radius:24px;background:#15151D;border:1px solid #2C2C38;display:flex;flex-direction:column;gap:20px">'
                f'<div style="font-size:34px;font-weight:800;color:{c}">{esc(t)}</div>{li}</div>')
    return f'<div style="display:flex;gap:18px">{box(lt, litems, True)}{box(rt, ritems, False)}</div>'


def keys(rows):
    """[(klavish, nima qiladi), ...] -> klaviatura tugmalari jadvali."""
    out = '<div style="display:flex;flex-direction:column;gap:16px">'
    for ks, t in rows:
        caps = '<span style="color:#8C8A93;font-weight:700;font-size:30px">+</span>'.join(
            f'<span style="padding:14px 20px;border-radius:14px;background:#22222C;border:1px solid #3A3A48;border-bottom-width:5px;'
            f'font-size:29px;font-weight:700;white-space:nowrap">{esc(k)}</span>' for k in ks)
        out += (f'<div style="display:flex;flex-direction:column;gap:16px;padding:24px 28px;border-radius:22px;background:#15151D;border:1px solid #2C2C38">'
                f'<div style="font-size:33px;font-weight:600;color:#E9E1CF">{rich(t)}</div>'
                f'<div style="display:flex;gap:12px;align-items:center">{caps}</div></div>')
    return out + '</div>'


def table(rows, w=(34, 66)):
    """[(chap, o'ng), ...] -> 2 ustunli jadval; birinchi qator sarlavha."""
    out = '<div style="border-radius:24px;overflow:hidden;border:1px solid #2C2C38">'
    for i, (a, b) in enumerate(rows):
        head = i == 0
        bg = "var(--a)" if head else ("#15151D" if i % 2 else "#1A1A23")
        c1, c2 = ("#0C0C10", "#0C0C10") if head else ("#F4EFE6", "#C9C3B9")
        out += (f'<div style="display:flex;gap:20px;padding:22px 28px;background:{bg};font-size:{29 if head else 31}px;line-height:1.32">'
                f'<div style="width:{w[0]}%;font-weight:800;color:{c1}">{rich(a)}</div>'
                f'<div style="width:{w[1]}%;font-weight:{800 if head else 500};color:{c2}">{rich(b)}</div></div>')
    return out + '</div>'


NOTE = ' style="font-size:31px;color:#9C978F"'

# 21-dek 08:00 — YANGILIK: Claude Office ichida
POSTS.append(("100_claude-office", "YANGILIK", [
    cover("YANGILIK", "Claude endi *Word, Excel, PowerPoint va Outlook* ichida",
          "16-dekabr yangilanishi: shartnoma tahriri bitta ro‘yxatda, slaydlar parallel quriladi, Outlook uslubingizni eslab qoladi.",
          chat_visual([("me", "Hamkor shartnomada nimani o‘zgartirdi?"),
                        ("ai", "7 ta tahrir bor, 2 tasi siz uchun xavfli")])),
    tips("16-dekabrda *nima o‘zgardi*", [
        ("Word", "Claude’ning barcha tahrirlari bitta ro‘yxatda: har birini qabul qilasiz yoki rad etasiz."),
        ("PowerPoint", "Bir nechta slaydni birdan quradi. Birinchi slayd qolganlariga uslub namunasi bo‘ladi."),
        ("Outlook", "“Juda rasmiy” desangiz, keyingi qoralamalarda ham eslaydi. Takroriy uchrashuvlar qo‘shildi."),
    ]),
    col(hd('01', "Qanday *o‘rnatiladi*"),
        path("Microsoft Marketplace", "Claude for Microsoft 365", "Get it now"),
        bullets(["Word’ni oching → *Home → Add-ins* → Claude",
                 "Claude akkauntingiz bilan kiring",
                 "Outlook uchun qo‘shimcha *alohida* o‘rnatiladi"]),
        pb("Tariflar: Pro, Max, Team, Enterprise. Bepul tarifda yo‘q.", NOTE), gap=38),
    col(hd('02', "Kimda *ishlaydi*"),
        two_cols("Ishlaydi", ["Brauzerdagi Word", "Microsoft 365 obunasi (Windows, Mac)", "Outlook: pochta *Exchange Online*’da"],
                 "Ishlamaydi", ["Office *2016 va 2019*", "Word: iPad va Android", "Eski *.doc* fayl — avval .docx qiling"]),
        pb("Obunangiz bo‘lmasa, faylni oddiy Claude chatiga yuklab ishlash mumkin.", NOTE), gap=34),
    prompt_slide("1", "Word: *shartnoma*",
                 "Hamkor kiritgan o‘zgarishlarni jadval qil: band, nima o‘zgardi, menga ta’siri, xavf (past, o‘rta, yuqori). Eng xavfli 3 tasiga muqobil matn taklif qil. Tahrirlarni tracked changes rejimida yoz.",
                 "Yakuniy qarorni siz va yuristingiz qabul qiladi."),
    prompt_slide("2", "Excel’dan *PowerPoint*’ga",
                 "Ochiq jadvaldagi savdo raqamlaridan 6 slaydli hisobot tuz: xulosa, dinamika, top-5 mahsulot, muammo, yechim, keyingi qadam. Har slaydda bitta fikr. Raqam qaysi katakdan olinganini yoz.",
                 "Ilovalar bitta suhbatni bo‘lishadi: jadval ham, taqdimot ham ochiq tursin."),
    col(hd('03', "Ehtiyot *bo‘ling*"),
        warn("Notanish fayl — xavf", "Begona hujjat ichida Claude’ga yashirin buyruq bo‘lishi mumkin. Anthropic faqat *ishonchli* fayllar bilan ishlashni tavsiya qiladi."),
        bullets(["Xat o‘zi ketmaydi: *Send* tugmasini siz bosasiz",
                 "Mijozga yuborishdan oldin har tahrirni o‘qing",
                 "Sarfi umumiy Claude *limitingizdan* ketadi"]), gap=38),
    cta("Bitta hujjatdan *boshlang*", "Eng ko‘p vaqt oladigan shartnoma yoki hisobotni oling va birinchi promptni sinang.",
        ["Saqlab qo‘ying — o‘rnatish yo‘li kerak bo‘ladi", "Izohda yozing: Word, Excel, PowerPoint yoki Outlook — qaysi biri ko‘p vaqtingizni oladi?"]),
]))

# 21-dek 12:00 — QO'LLANMA: biznesni avtomatlashtirish (asosiy)
POSTS.append(("101_biznes-avtopilot", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Biznesingizning *5 ta ishini* Claude o‘zi bajarsin",
          "Kod yozmasdan, bitta kechada: rejali vazifalar, tayyor promptlar va xavfsizlik qoidalari.",
          chat_visual([("me", "Har dushanba hisobot yig‘ishga 2 soat ketadi"),
                        ("ai", "08:00 da tayyor. Siz faqat tekshirasiz")])),
    col(hd('01', "Avval *nimani* topshiramiz?"),
        pb("Ishga 4 ta savol bering. Uchta “ha” bo‘lsa — avtomatlashtiring.", ' style="font-size:36px"'),
        table([("Savol", "Misol"),
               ("Takrorlanadimi?", "Har kuni yoki har hafta"),
               ("Qoidasi bormi?", "“Qarz 7 kundan oshsa — eslatma”"),
               ("Ma’lumot raqamlimi?", "Jadval, pochta, hujjat"),
               ("Xatosi tuzaladimi?", "Qoralama — ha, pul o‘tkazish — *yo‘q*")], w=(42, 58)), gap=34),
    col(hd('02', "*Rejali vazifa* nima?"),
        pb("Claude’ga topshiriqni bir marta yozasiz, u belgilangan vaqtda o‘zi bajaradi. Bulutda ishlaydi: *kompyuter o‘chiq* bo‘lsa ham.", ' style="font-size:37px"'),
        path("Scheduled", "New task", "Create with Claude", "Schedule"),
        bullets(["Yoki oddiy chatda yozing: “buni har dushanba 08:00 da qil”",
                 "Pro, Max, Ultra, Team, Enterprise. Bepul tarifda *yo‘q*",
                 "Avval Gmail, Drive yoki Calendar’ni *Connectors*’da ulang"]), gap=34),
    prompt_slide("1", "Dushanba *hisoboti*",
                 "Har dushanba 08:00 da Drive’dagi “Savdo” jadvalini o‘qi. 7 qatorda yoz: tushum, o‘tgan haftadan farq, eng ko‘p va eng kam sotilgan mahsulot, 1 xavf, 1 tavsiya. Raqam topilmasa “ma’lumot yo‘q” de, taxmin qilma.",
                 "Natija: hafta raqamlardan boshlanadi, yig‘ishdan emas."),
    prompt_slide("2", "Pochta *saralash*",
                 "Har ish kuni 09:00 da oxirgi 24 soatdagi xatlarni 3 guruhga ajrat: bugun javob kerak, kutadi, shunchaki xabar. Birinchi guruhga qisqa javob qoralamasini tayyorla. Hech narsani yuborma.",
                 "Oxirgi jumla muhim: “yuborma” deb aniq yozing."),
    prompt_slide("3", "Qarzdorlarga *eslatma*",
                 "Har chorshanba “To‘lovlar” jadvalidan muddati o‘tganlarni top. 1–7 kun: muloyim eslatma, 8–30 kun: aniq sana so‘ra, 30 kundan ko‘p: menga alohida ro‘yxat. Har mijozga tayyor matn yoz, o‘zing yuborma.",
                 "Matnni Telegram yoki SMS’ga o‘zingiz nusxalaysiz."),
    tips("Yana *2 ta* tayyor vazifa", [
        ("Haftalik kontent", "“Har juma mijozlar bergan savollardan 5 ta post g‘oyasi chiqar: sarlavha, ilmoq, 1 ta misol. Oldingi mavzularni takrorlama.”"),
        ("Ombor nazorati", "“Har kuni 18:00 da ‘Qoldiq’ jadvalini tekshir. 10 kundan kam yetadigan tovarlar va buyurtma miqdorini yoz. Hammasi yetarli bo‘lsa, bitta qator kifoya.”"),
    ], start=4),
    col(hd('03', "*3 bosqichli* ishonch"),
        table([("Bosqich", "Nima qilasiz"),
               ("1-hafta", "Natijani har safar *qo‘lda solishtiring*"),
               ("2–3-hafta", "Claude qoralama yozadi, siz *tasdiqlaysiz*"),
               ("4-haftadan", "Faqat xavfsiz ishlar o‘zi yuradi: hisobot, ro‘yxat")], w=(30, 70)),
        warn("Buni hech qachon to‘liq topshirmang", "Pul o‘tkazish, shartnoma imzolash, narx o‘zgartirish va ishdan bo‘shatish. Oxirgi so‘z — *odamda*."), gap=36),
    col(hd('04', "Foydasini *hisoblang*"),
        code("(qo‘lda ketgan daqiqa\n − tekshirishga ketgan daqiqa)\n × oyiga necha marta ÷ 60\n = oyiga tejalgan soat", 36),
        pb("Misol: hisobot 120 daqiqa, tekshirish 15 daqiqa, oyiga 4 marta. Natija — *7 soat*.", ' style="font-size:37px"'),
        pb("Oyiga 1 soatdan kam tejasa, o‘sha vazifani o‘chiring: har biri limitingizni ham sarflaydi.", NOTE), gap=38),
    cta("Bugun — *bitta* vazifa", "Beshalasini birdan yoqmang. Eng zerikarlisini tanlang, bir hafta kuzating, keyin ikkinchisini qo‘shing.",
        ["Saqlab qo‘ying: promptlar tayyor, [nom]larni almashtirasiz", "Izohda yozing: qaysi ish eng ko‘p vaqtingizni oladi? Promptini birga tuzamiz"]),
]))

# 21-dek 16:00 — YANGILIK: Claude profil
POSTS.append(("102_claude-username", "YANGILIK", [
    cover("YANGILIK", "Claude’da o‘z *@nomingizni* band qiling",
          "15-dekabrdan Max tarifida ham: ochiq profil, o‘z havolangiz va yasagan ishlaringiz vitrinasi.",
          '<div style="align-self:flex-start;padding:26px 34px;border-radius:22px;background:#15151D;border:2px solid var(--a);font-family:\'DejaVu Sans Mono\',monospace;font-size:38px;font-weight:700">claude.ai/u/<span style="color:var(--a)">sizning-nomingiz</span></div>'),
    step("01", "Bu *nima*?",
         "Claude’da yasagan sahifa, kalkulyator, o‘yin yoki vositalaringiz bitta havolada turadi — portfolio kabi.",
         bullets(["*100 tagacha* ish, 20 tagacha to‘plam",
                  "Eng zo‘r *3 tasini* tepaga qadash mumkin",
                  "Ko‘rishlar, qayta ishlatish va yurakchalar soni ko‘rinadi"])),
    col(hd('02', "Qanday *ochiladi*"),
        path("Ismingiz (chap pastda)", "Create Claude profile"),
        bullets(["Nomni yozing va *imlosini tekshiring*: darhol band bo‘ladi",
                 "Bio va havolalarni qo‘shing",
                 "Profil avval *yopiq* turadi — ochishni o‘zingiz yoqasiz"]),
        pb("Hozircha Max va Ultra (beta), kompyuterda. Free, Pro, Team, Enterprise va telefon ilovasida yo‘q.", NOTE), gap=38),
    col(hd('03', "Nom *qoidalari*"),
        two_cols("Mumkin", ["2–30 belgi", "Kichik lotin harfi, raqam, bitta chiziqcha", "Kamida *2 ta harf*"],
                 "Mumkin emas", ["Chiziqcha bilan boshlash yoki tugatish", "Ketma-ket 6 tadan ko‘p raqam", "Sotish yoki boshqaga berish"]),
        warn("O‘zingiz almashtira olmaysiz", "Nomni faqat qo‘llab-quvvatlash xizmati o‘zgartiradi, eski havolalar esa ishlamay qoladi."), gap=34),
    tips("Nomni *qanday tanlash*", [
        ("Bir xil bo‘lsin", "Instagram va Telegram’dagi nomingizni oling: odamlar oson topadi."),
        ("Brend yoki ism?", "Xizmat sotsangiz — brend, shaxsiy brend qilsangiz — ism."),
        ("Uzoqqa yarasin", "“ai-2026” emas: yil va vaqtinchalik kasbni qo‘shmang."),
    ]),
    col(hd('04', "Ochishdan *oldin* tekshiring"),
        warn("Profilga qo‘shilgan ish — ochiq", "Profil yopiq bo‘lsa ham, unga qo‘shilgan artefakt hammaga ko‘rinadi. Ichida saqlangan ma’lumot ham."),
        bullets(["Mijoz ismi, telefon va narxlarni *olib tashlang*",
                 "O‘chirsangiz ham, boshqalar olgan *nusxa* qoladi",
                 "Ba’zi hududlarda ochiq profil yoqilmasligi mumkin"]), gap=38),
    prompt_slide("✓", "Vitrina uchun *3 ish*",
                 "Men [kasb]man, mijozim — [kim]. Ochiq profilim uchun 3 ta kichik vosita taklif qil: biri hisoblaydi, biri maslahat beradi, biri o‘rgatadi. Har biriga nom, 1 jumla foyda va qurish rejasini yoz.",
                 "Kreator uchun misol: reels budjeti kalkulyatori, ilmoq generatori, mini-dars."),
    cta("Yaxshi nomlar *tez* ketadi", "Max yoki Ultra’da bo‘lsangiz, avval nomni oling, bezashni keyin qilasiz. Boshqa tarifda nomni oldindan band qilib bo‘lmaydi.",
        ["Do‘stingizga yuboring — nomi band bo‘lib qolmasin", "Izohda yozing: siz qanday nom olardingiz?"]),
]))

# 21-dek 20:00 — INTEGRATSIYA: Claude for Small Business
POSTS.append(("103_kichik-biznes-plagini", "INTEGRATSIYA", [
    stat_cover("INTEGRATSIYA", "43", "Kichik biznes uchun *tayyor ish jarayoni*",
               "“Small Business” plagini: hafta hisoboti, mijozga javob, taklif, oy yopish. O‘rnatish va O‘zbekistonda nimasi ishlashi."),
    step("01", "Bu *nima*?",
         "Claude’ga qo‘shiladigan tayyor to‘plam. Promptni noldan yozmaysiz — buyruqni tanlaysiz, u savol beradi va ishni boshlaydi.",
         bullets(["May oyida chiqdi, sentabrda *43 jarayonga* kengaydi",
                  "*900 000 martadan* ko‘p o‘rnatilgan (Anthropic)",
                  "Barcha *pullik* tariflarda bor"])),
    col(hd('02', "*O‘rnatish*"),
        path("Customize", "Plugins", "Discover", "Small Business", "Add"),
        bullets(["Chatda *“help me get set up”* yoki /smb‑onboard deb yozing",
                 "O‘zbekcha javob bering: biznesingiz, jamoa, vositalar",
                 "So‘ng: “plaginni kompaniyamga moslab ber” → *Save plugin*"]), gap=40),
    col('<h2 style="font-size:64px">' + rich("Eng foydali *6 buyruq*") + '</h2>',
        table([("Buyruq", "Nima qiladi"),
               ("/monday-brief", "Hafta boshi: pul, savdo, kechikkan to‘lovlar"),
               ("/speed-to-lead", "Yangi so‘rovga tez javob qoralamasi"),
               ("/proposal-builder", "Oldingi ishlar asosida tijoriy taklif"),
               ("/marketing-monday", "Haftalik marketing rejasi"),
               ("/reactivate", "Eski mijozlarni qaytarish"),
               ("/close-month", "Oyni yopish va xulosa")], w=(44, 56)), gap=40),
    col(hd('03', "O‘zbekistonda *nimasi* ishlaydi?"),
        two_cols("Foydali", ["Google Workspace, Canva, HubSpot, Notion", "Excel jadvalni *yuklash* — ulanishsiz ham", "Taklif, marketing, hisobot"],
                 "Mos emas", ["QuickBooks, Gusto: AQSh hisob va ish haqi tizimi", "/tax-prep — *AQSh soliqlari*", "1C va Click/Payme tayyor ro‘yxatda ko‘rinmadi"]),
        pb("Yechim: 1C’dan Excel’ga eksport qiling va Claude’ga yuklang.", ' style="font-size:34px"'), gap=34),
    prompt_slide("1", "Ulanishsiz *hafta hisoboti*",
                 "/monday-brief. Mana o‘tgan haftaning Excel fayli: savdo, xarajat, qarzlar. Valyuta — so‘m. O‘zbekcha, 1 sahifa: pul holati, o‘sish yoki pasayish, kechikkan to‘lovlar, shu hafta qiladigan 3 ishim.",
                 "Birinchi safar javobni o‘zingiz bilgan bitta raqam bilan solishtiring."),
    col(hd('04', "Nazorat *sizda*"),
        bullets(["Har jarayon *tasdiqlash rejimida* boshlanadi: yuborish, joylash va to‘lovdan oldin so‘raydi",
                 "Claude faqat *sizning huquqingiz* yetadigan ma’lumotni ko‘radi",
                 "Team va Enterprise’da biznes ma’lumoti standart holatda o‘qitishga ishlatilmaydi"]),
        warn("Pro yoki Max’damisiz?", "Settings → Privacy’da model o‘qitish sozlamasini o‘zingiz tekshiring."), gap=38),
    cta("10 daqiqa — *birinchi* natija", "43 tasini o‘rganish shart emas. Bitta Excel fayl va /monday-brief yetarli.",
        ["Biznes egasi bo‘lgan do‘stingizga yuboring", "Izohda yozing: qaysi buyruqni birinchi sinaysiz?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build14"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
