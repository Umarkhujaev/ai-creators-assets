"""19-partiya (2-yanvar): 10 kunlik reja, 7–11-yanvar (9 karusel; 11-yan 12:00 — haftalik dayjest, kunlik vazifa tayyorlaydi)."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *
from vis import *
from batch14 import col, hd

POSTS = []

# ---------- rasmlar ----------
def art_voronka():
    st = [("📥", "Lid", "100", 1.0), ("💬", "Aloqa", "60", .8), ("📄", "Taklif", "30", .62), ("🤝", "Kelishuv", "15", .46), ("💰", "To‘lov", "10", .32)]
    out = ""
    for i, (e, t, n, w) in enumerate(st):
        W = int(880 * w); x = 540 - W // 2 - 20; y = 60 + i * 106
        out += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{W}px;height:90px;border-radius:22px;background:linear-gradient(90deg,#1C2A24,#17171F);'
                f'border:1px solid #2E3C35;display:flex;align-items:center;justify-content:center;gap:16px;box-shadow:0 16px 30px rgba(0,0,0,.4)">'
                f'<span style="font-size:46px;{EMO}">{e}</span><b style="font-size:32px;color:#F4EFE6">{t}</b><b style="font-size:32px;color:var(--a)">{n}</b></div>')
    return out


def art_video():
    frames = [("🖐", "Qo‘lda"), ("🔍", "Yaqindan"), ("🔄", "Aylantirish"), ("⚙️", "Ishlatish"), ("🏷", "Narx")]
    out = ""
    for i, (e, t) in enumerate(frames):
        x = 30 + i * 200; y = 80 + (i % 2) * 60
        out += card(x, y, 180, f'<div style="height:230px;border-radius:14px;background:linear-gradient(160deg,#2B2440,#15151D);display:flex;align-items:center;justify-content:center;font-size:90px;{EMO}">{e}</div>'
                    f'<div style="font-size:24px;font-weight:800;color:#F4EFE6;margin-top:10px">{i+1}. {t}</div>', (-4 + i * 2), pad="12px")
    return out + chip(60, 470, "15 daqiqa · telefon", -3, True) + chip(700, 480, "Claude: ssenariy", 3)


def art_shartnoma():
    lines = "".join(f'<div style="height:12px;border-radius:6px;background:#2A2A38;margin:12px 0;width:{w}%"></div>' for w in [92, 80, 88, 60, 85, 74])
    return (card(120, 10, 520, '<b style="font-size:30px;color:#F4EFE6">📄 Xizmat shartnomasi</b>' + lines +
                 '<div style="padding:10px 14px;border-radius:12px;background:#3A1E1E;color:#FF8A7A;font-size:24px;font-weight:800;margin-top:6px">⚠ 7.2: jarima — cheksiz</div>'
                 '<div style="padding:10px 14px;border-radius:12px;background:#3A1E1E;color:#FF8A7A;font-size:24px;font-weight:800;margin-top:10px">⚠ 9.1: bir tomonlama bekor qilish</div>', -3) +
            orb("🔍", 150, "80%", "40%") + chip(680, 480, "Claude belgilaydi", 3, True))


def art_10mijoz():
    dots = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:96px;height:96px;border-radius:50%;background:{"var(--a)" if i < 3 else "#22222E"};'
                   f'display:flex;align-items:center;justify-content:center;font-size:50px;{EMO};box-shadow:0 14px 26px rgba(0,0,0,.45)">{"🙋" if i < 3 else "👤"}</div>'
                   for i, (x, y) in enumerate([(120, 40), (280, 20), (440, 50), (600, 20), (760, 50), (160, 220), (330, 240), (500, 210), (670, 240), (840, 220)]))
    return dots + chip(80, 420, "1-mijoz → 10-mijoz", -3, True) + chip(560, 440, "6 usul + prompt", 3)


def art_kalitsoz():
    c1 = card(40, 40, 420, '<div style="font-size:22px;color:#9C978F;font-weight:700">Reels izohi</div><div style="font-size:30px;font-weight:800;color:#F4EFE6;margin-top:8px">@mijoz: <span style="color:var(--a)">NARX</span></div>', -4)
    c2 = card(560, 80, 440, '<div style="font-size:22px;color:#9C978F;font-weight:700">Direct</div><div style="font-size:26px;color:#F4EFE6;margin-top:8px;line-height:1.4">Assalomu alaykum! Narxlar ro‘yxati: … Qaysi model qiziq?</div>', 3,
                extra="border-color:var(--a)")
    arrow = '<div style="position:absolute;left:470px;top:120px;font-size:70px;color:var(--a);font-weight:900">→</div>'
    return c1 + arrow + c2 + orb("🔑", 120, "22%", "78%") + chip(560, 450, "7 kun ichida javob", 2) + chip(640, 530, "→ Telegram / CRM", -2, True)


def art_kpi():
    items = [("📞", "Qo‘ng‘iroqlar", "38 / 40"), ("🤝", "Uchrashuvlar", "4 / 5"), ("💰", "Sotuv", "3,1 / 3 mln")]
    body = "".join(f'<div style="display:flex;align-items:center;gap:14px;margin:14px 0"><span style="font-size:42px;{EMO}">{e}</span>'
                   f'<b style="font-size:28px;color:#F4EFE6;flex:1">{t}</b><b style="font-size:28px;color:var(--a)">{v}</b></div>' for e, t, v in items)
    checks = "".join(f'<div style="font-size:25px;color:#E9E4DA;margin:8px 0">{"☑" if i < 2 else "☐"} {t}</div>' for i, t in enumerate(["CRM yangilandi", "Lidlarga javob ≤ 1 soat", "Kunlik hisobot"]))
    return (card(40, 20, 500, '<b style="font-size:26px;color:#9C978F">BUGUNGI KPI · Aziz</b>' + body, -3) +
            card(580, 150, 420, '<b style="font-size:26px;color:#9C978F">CHEK-LIST</b>' + checks, 3))


def art_shikoyat():
    c1 = card(40, 30, 500, '<div style="font-size:22px;color:#FF8A7A;font-weight:800">MIJOZ</div><div style="font-size:28px;color:#F4EFE6;margin-top:8px;line-height:1.4">«Buyurtma 3 kun kechikdi! Endi sizdan olmayman!» 😡</div>', -4)
    steps = "".join(f'<div style="font-size:26px;color:#F4EFE6;margin:8px 0"><b style="color:var(--a)">{i}.</b> {t}</div>' for i, t in enumerate(["Kechirim", "Sabab", "Yechim + muddat", "Kompensatsiya"], 1))
    c2 = card(560, 200, 440, '<div style="font-size:22px;color:var(--a);font-weight:800;margin-bottom:6px">JAVOB 4 QADAMDA</div>' + steps, 3, extra="border-color:var(--a)")
    return c1 + c2 + orb("🤝", 110, "22%", "80%")


def art_sheets():
    hdr = "".join(f'<div style="flex:1;font-size:20px;font-weight:800;color:#9C978F;padding:8px">{h}</div>' for h in ["Sana", "Kirim", "Chiqim", "Qoldiq"])
    rows = ""
    for d, a, b, c in [("1-yan", "8,4", "3,1", "5,3"), ("2-yan", "6,0", "4,2", "7,1"), ("3-yan", "9,2", "2,8", "13,5"), ("4-yan", "5,5", "6,0", "13,0")]:
        rows += (f'<div style="display:flex;border-top:1px solid #2A2A36">' + "".join(f'<div style="flex:1;font-size:24px;color:{col_};padding:10px 8px">{v}</div>'
                 for v, col_ in [(d, "#F4EFE6"), (a, "var(--a)"), (b, "#FF8A7A"), (c, "#F4EFE6")]) + '</div>')
    return (card(110, 20, 640, f'<b style="font-size:28px;color:#F4EFE6">📊 Pul oqimi · mln so‘m</b><div style="display:flex;margin-top:10px">{hdr}</div>{rows}', -2) +
            chip(600, 440, "formula · grafik", 3, True) + chip(80, 470, "Claude Sheets — bepul", -3))


def art_muqova():
    thumb = (f'<div style="height:250px;border-radius:16px;background:linear-gradient(135deg,#3B2A12,#15151D);position:relative;overflow:hidden">'
             f'<span style="position:absolute;right:20px;bottom:0;font-size:190px;{EMO}">😮</span>'
             f'<b style="position:absolute;left:22px;top:26px;font-size:54px;color:#FFD34D;line-height:1;text-shadow:0 4px 14px #000">3 SO‘Z<br>MAX</b></div>')
    return (card(230, 20, 560, thumb + '<div style="font-size:24px;font-weight:800;color:#F4EFE6;margin-top:12px">Mahsulot videosi: 5 xato</div>', -2, pad="16px") +
            chip(20, 380, "yuz + emotsiya", -4, True) + chip(40, 500, "kontrast", 3) + chip(820, 380, "3–4 so‘z", 4, True) + chip(640, 500, "kichikda o‘qilsin", -3))


# ---------- postlar ----------
POSTS.append(("116_sotuv-voronkasi", "TIZIM", [
    vcover("TIZIM", "Sotuv *voronkasi*: pul qayerda yo‘qoladi?", "5 bosqichli oddiy jadval va Claude bilan tahlil — qaysi bosqichda mijoz ketayotganini ko‘rasiz.", art_voronka()),
    tips("5 ta *bosqich*", [
        ("Lid", "Yozgan, qo‘ng‘iroq qilgan yoki izoh qoldirgan har bir odam."),
        ("Aloqa", "Menejer javob berdi va ehtiyojni bildi."),
        ("Taklif", "Narx yoki tijorat taklifi yuborildi."),
    ]),
    tips("", [
        ("Kelishuv", "Mijoz «ha» dedi: muddat va summa kelishildi."),
        ("To‘lov", "Pul tushdi. Faqat shu bosqich — haqiqiy sotuv."),
    ], start=4),
    col(hd('📋', "Jadval *ustunlari*"),
        code("Sana | Mijoz | Manba | Bosqich\nSumma | Menejer\nKeyingi qadam | Qachon", 28),
        bullets(["Har lid — bitta qator, bosqich o‘zgarsa shu qatorni yangilang",
                 "«Keyingi qadam» ustuni bo‘sh qolmasin — aks holda lid unutiladi",
                 "Haftasiga bir marta bosqichlar bo‘yicha sonini sanang"]), gap=34),
    prompt_slide("1", "Claude bilan *tahlil*",
                 "Mana shu oyning sotuv jadvali. Har bosqichdan keyingisiga o‘tish foizini hisobla, eng ko‘p mijoz yo‘qolayotgan bosqichni top va sababini taxmin qil (taxmin ekanini belgila). So‘ng shu bosqich uchun 3 ta aniq chora va har biriga mas’ul taklif qil. Raqamlarni faqat jadvaldan ol."),
    cta("Bugun *jadval* oching", "Bir hafta yozib boring — keyin Claude’ga tashlang. Natijani izohda yozing.",
        ["Saqlab qo‘ying", "Sotuv bo‘limingizga yuboring"]),
]))

POSTS.append(("117_mahsulot-videosi", "MONTAJ", [
    vcover("MONTAJ", "Telefonda *mahsulot videosi*: 5 kadr", "Studiyasiz, 15 daqiqada — Instagram va Telegram uchun sotadigan qisqa video.", art_video()),
    tips("5 kadr *formulasi*", [
        ("Qo‘lda ushlash (2 s)", "Mahsulot o‘lchami bir qarashda tushunilsin."),
        ("Yaqindan (2 s)", "Material, tikuv, tekstura — sifat shu yerda ko‘rinadi."),
        ("Aylantirish (3 s)", "Har tomondan, sekin. Stol ustida aylantirsangiz ham bo‘ladi."),
    ]),
    tips("", [
        ("Ishlatish (4 s)", "Mahsulot ishda: kiyilgan, yoqilgan, ochilgan."),
        ("Narx va chaqiruv (3 s)", "Ekranda narx va «Direct’ga «narx» deb yozing»."),
    ], start=4),
    col(hd('💡', "Suratga *olish qoidalari*"),
        bullets(["Deraza yonida, kunduzi — eng arzon yorug‘lik", "Telefonni vertikal ushlang, 1080×1920",
                 "Har kadrni 2 marta oling, yaxshisini tanlaysiz", "Fon oddiy: bir rangli devor yoki mato",
                 "Ovoz: mahsulot tovushi yoki tinch musiqa, nutq bo‘lsa — subtitr"]), gap=34),
    prompt_slide("1", "Ssenariyni *Claude yozsin*",
                 "Mahsulotim: [nomi, narxi, 3 ta afzalligi]. Instagram Reels uchun 15 soniyalik, 5 kadrli video ssenariysini jadval qil: soniya, kadrda nima, ekrandagi matn (3–5 so‘z), ovoz. Birinchi 2 soniyada e’tiborni tortadigan kadr bo‘lsin."),
    cta("Bugun *bitta video* oling", "Videongizni izohda ko‘rsating — montajiga maslahat beramiz.",
        ["Saqlab qo‘ying", "Do‘koni bor do‘stingizga yuboring"]),
]))

POSTS.append(("118_shartnoma-tekshiruv", "FOYDALI", [
    vcover("FOYDALI", "Shartnomadagi *6 ta xavfli band*", "Imzolashdan oldin Claude bilan tekshiring — yuristga esa aniq savollar bilan boring.", art_shartnoma()),
    tips("Nimaga *qarash kerak*?", [
        ("Cheksiz jarima", "Jarima summasi yoki foizi chegaralanmagan."),
        ("Bir tomonlama bekor qilish", "Faqat bir tomon ogohlantirishsiz bekor qila oladi."),
        ("Noaniq muddat", "«Imkon qadar tez», «kelishilgan vaqtda» — aniq sana yo‘q."),
    ]),
    tips("", [
        ("To‘lov sharti", "Oldindan 100%, qaytarish tartibi yozilmagan."),
        ("Avtomatik uzayish", "Shartnoma o‘zi uzayadi, bekor qilish muddati qisqa."),
        ("Nizo joyi", "Nizo sizga noqulay shahar yoki tashkilotda ko‘riladi."),
    ], start=4),
    prompt_slide("1", "Tekshiruv *prompti*",
                 "Mana shartnoma matni. Men [tomon: buyurtmachi / ijrochi]man. Menga xavfli bo‘lishi mumkin bo‘lgan bandlarni jadval qil: band raqami, iqtibos, xavf, qanday o‘zgartirishni so‘rash mumkin. Oxirida yuristga beradigan 5 ta savol yoz. Yuridik xulosa berma — faqat belgilab ber."),
    col(hd('!', "Muhim"),
        warn("Claude — yurist emas", "U xavfli joylarni topishga yordam beradi, yakuniy qarorni yurist bilan qiling."),
        bullets(["Shaxsiy ma’lumotlar va bank rekvizitlarini yuklashdan oldin yashiring",
                 "O‘zbekiston qonunchiligi bo‘yicha savollarni yuristga bering"]), gap=36),
    cta("Keyingi shartnomani *shunday* tekshiring", "Saqlab qo‘ying — imzolashdan oldin kerak bo‘ladi.",
        ["Hamkoringizga yuboring", "Biznes jarayonlarni tizimlash: @segment_admin"]),
]))

POSTS.append(("119_birinchi-10-mijoz", "STARTAP", [
    vcover("STARTAP", "Birinchi *10 mijozni* qayerdan topish", "Reklama byudjetisiz boshlash uchun 6 usul va Claude bilan tayyor xabar.", art_10mijoz()),
    tips("", [
        ("Tanishlar ro‘yxati", "50 ta tanishingizni yozing va har biriga shaxsiy xabar yuboring — sotmang, maslahat so‘rang."),
        ("Soha guruhlari", "Telegram va Facebook guruhlarida foydali javob bering, reklama emas."),
        ("Bepul sinov", "Dastlabki 3 mijozga bepul yoki chegirma evaziga sharh so‘rang."),
    ]),
    tips("", [
        ("Hamkor biznes", "Mijozlaringiz bir xil, lekin raqobatchi bo‘lmagan biznes bilan o‘zaro tavsiya."),
        ("Kontent", "Har kuni bitta foydali post — mijoz sizni oldindan taniydi."),
        ("Qayta murojaat", "Har mijozdan so‘rang: «Yana kimga foydasi tegadi?»"),
    ], start=4),
    prompt_slide("1", "Birinchi *xabar* prompti",
                 "Men [mahsulot/xizmat] bilan boshlayapman. Mijozim: [kim]. Tanishlarimga yuboradigan qisqa shaxsiy xabar yoz: 3–4 gap, sotuvchi ohangsiz, oxirida bitta oddiy savol. 3 xil variant ber: do‘stga, sobiq hamkasbga, soha vakiliga."),
    col(hd('📈', "Hisob *yuritish*"),
        bullets(["Har usuldan nechta javob kelganini yozib boring", "10 ta xabardan 1 ta «ha» — yaxshi boshlanish",
                 "Eng yaxshi ishlagan usulga keyingi haftada ko‘proq vaqt bering"]), gap=38),
    cta("Bugun *5 ta xabar* yuboring", "Qaysi usul ishladi? Izohda yozing.",
        ["Saqlab qo‘ying", "Startap qilayotgan do‘stingizga yuboring"]),
]))

POSTS.append(("120_kalit-soz-voronka", "BOT", [
    vcover("BOT", "Kalit so‘z *voronkasi*: izohdan mijozgacha", "Reels ostida «NARX» deb yozgan har bir odamga avtomatik shaxsiy javob.", art_kalitsoz()),
    tips("Qanday *ishlaydi*?", [
        ("Reels’da chaqiruv", "Video oxirida: «Narxni bilish uchun izohga NARX deb yozing»."),
        ("Shaxsiy javob", "Izoh yozgan odamga Direct’da tayyor xabar boradi: narx, katalog, savol."),
        ("Lid yoziladi", "Ism va kalit so‘z jadval yoki CRM’ga tushadi, menejer davom ettiradi."),
    ]),
    col(hd('⏱', "Instagram *qoidalari*"),
        bullets(["Izohga shaxsiy javob — izohdan keyin 7 kun ichida, bitta izohga bitta xabar",
                 "Direct’dagi xabarga javob — mijozning oxirgi xabaridan 24 soat ichida",
                 "Bir xil matnni ko‘pchilikka ommaviy yuborish — spam hisoblanishi mumkin",
                 "«Yozmang» deganlarga qayta yozilmaydi"]), gap=34),
    prompt_slide("1", "Javob *matni* prompti",
                 "Biznesim: [soha]. Kalit so‘z: [NARX]. Shu so‘zni yozgan odamga Direct uchun javob yoz: salom, qisqa foydali ma’lumot, bitta aniqlashtiruvchi savol. 2–3 gap, sotuvchi ohangsiz. Yana 2 ta variant ber."),
    col(hd('🛠', "Nimada *qilsa bo‘ladi*?"),
        bullets(["Instagram Business yoki Creator akkaunt kerak",
                 "ManyChat kabi tayyor servislar yoki Claude + Instagram connector bilan",
                 "Bizda: kalit so‘zlarga javob Claude orqali, menejer tasdig‘i bilan ishlaydi"]), gap=36),
    cta("Voronkani *birga sozlaymiz*", "Kalit so‘z, javob matni va lidlar jadvali — bir kunda ishga tushadi.",
        ["Saqlab qo‘ying", "Sozlash bo‘yicha: @segment_admin"]),
]))

POSTS.append(("121_xodim-kpi", "TIZIM", [
    vcover("TIZIM", "Xodim uchun *3 ta KPI* va chek-list", "Nazorat «ko‘z bilan» emas, raqam bilan — har kuni 2 daqiqada.", art_kpi()),
    tips("Yaxshi KPI *qoidalari*", [
        ("3 tadan oshmasin", "Ko‘p raqam — hech biri kuzatilmaydi."),
        ("Xodimga bog‘liq bo‘lsin", "Bozorga emas, uning harakatiga: qo‘ng‘iroqlar, javob vaqti."),
        ("Kunlik o‘lchansin", "Oy oxirida emas, har kuni ko‘rinsin."),
    ]),
    col(hd('📋', "Lavozimlar bo‘yicha *misollar*"),
        code("Sotuvchi:   qo'ng'iroqlar · uchrashuvlar · sotuv summasi\nOperator:   javob vaqti · yopilgan murojaat · baho\nOmborchi:   yig'ilgan buyurtma · xato · qoldiq aniqligi\nSMM:        post soni · izohlarga javob · lidlar", 25),
        gap=34),
    prompt_slide("1", "KPI’ni *Claude tuzsin*",
                 "Lavozim: [nomi]. Vazifalari: [ro‘yxat]. Shu xodim uchun 3 ta kunlik KPI (o‘lchov birligi va normasi bilan), 5 bandli kunlik chek-list va haftalik baholash jadvalini tuz. Normalarni taxmin sifatida belgila — men o‘zgartiraman."),
    col(hd('🤝', "Joriy *qilish*"),
        bullets(["KPI’ni xodim bilan birga muhokama qiling — buyruq qilib bermang",
                 "Birinchi 2 hafta — faqat o‘lchash, jazo yo‘q",
                 "Haftasiga 10 daqiqa: raqamlarni birga ko‘rib chiqing"]), gap=38),
    cta("Bitta lavozimdan *boshlang*", "Qaysi lavozim uchun KPI kerak? Izohda yozing.",
        ["Saqlab qo‘ying", "Rahbar do‘stingizga yuboring"]),
]))

POSTS.append(("122_shikoyatga-javob", "FOYDALI", [
    vcover("FOYDALI", "Mijoz *shikoyatiga* javob: 4 qadam", "G‘azablangan mijozni sodiq mijozga aylantirish uchun tartib va 3 ta tayyor shablon.", art_shikoyat()),
    tips("4 *qadam*", [
        ("Kechirim", "Bahslashmang. «Noqulaylik uchun uzr» — birinchi gap."),
        ("Sabab", "Qisqa va rost: nima bo‘ldi. Bahona qilmang."),
        ("Yechim va muddat", "Aniq nima qilasiz va qachongacha."),
        ("Kompensatsiya", "Kichik bo‘lsa ham: chegirma, bepul yetkazish, sovg‘a."),
    ]),
    tmpl_ := col(hd('✉', "Shablon: *kechikish*"),
                 code("Assalomu alaykum, [ism]! Buyurtmangiz kechikkani uchun\nuzr so'raymiz. Sabab: [sabab]. Buyurtma [sana, soat]\ngacha yetkaziladi. Noqulaylik uchun keyingi\nxaridingizga 10% chegirma beramiz.", 25), gap=34),
    tips("Yana *2 holat*", [
        ("Sifat yomon", "Kechirim → rasm so‘rash → almashtirish yoki pulni qaytarish → muddat."),
        ("Xodim qo‘pol", "Kechirim → «rahbar sifatida shaxsan nazorat qilaman» → natijani xabar qilish."),
    ]),
    prompt_slide("1", "Javobni *Claude yozsin*",
                 "Mijoz shikoyati: [matn]. Kompaniya qoidalari: [qaytarish, kompensatsiya]. 4 qadam bo‘yicha javob yoz: kechirim, sabab, yechim va muddat, kompensatsiya. Ohang: samimiy, qisqa. Qoidada yo‘q narsani va’da qilma."),
    cta("Shablonlarni *saqlab* qo‘ying", "Operatorlaringizga yuboring — javob vaqti qisqaradi.",
        ["Saqlab qo‘ying", "Mijozlar xizmatini tizimlash: @segment_admin"]),
]))

POSTS.append(("123_claude-sheets-moliya", "QO‘LLANMA", [
    vcover("QO‘LLANMA", "Claude Sheets: *moliya jadvali* 5 promptda", "Kirim-chiqim, pul oqimi va oylik hisobotni Claude o‘zi jadval qilib beradi.", art_sheets()),
    col(hd('01', "Claude Sheets *nima*?"),
        bullets(["Claude ichidagi jadval: formulalar, saralash, grafik",
                 "17-dekabrdan hamma tariflarda, bepulida ham",
                 "Jadvalni so‘z bilan so‘raysiz — Claude tuzadi va to‘ldiradi",
                 "Tayyor jadvalni .xlsx qilib yuklab olish mumkin"]), gap=38),
    tips("5 ta *prompt*", [
        ("Kirim-chiqim", "«Sana, toifa, kirim, chiqim, qoldiq ustunli oylik jadval tuz, qoldiq formulada hisoblansin.»"),
        ("Toifalar", "«Chiqimlarni toifalar bo‘yicha jamla va eng katta 3 tasini ko‘rsat.»"),
        ("Pul oqimi", "«Keyingi 3 oy uchun kutilayotgan kirim va chiqimlardan pul oqimi rejasini tuz.»"),
    ]),
    tips("", [
        ("Grafik", "«Oylik kirim va chiqimni bitta grafikda ko‘rsat.»"),
        ("Xulosa", "«Shu jadvaldan rahbar uchun 5 qatorli oylik xulosa yoz, raqamlarni faqat jadvaldan ol.»"),
    ], start=4),
    col(hd('!', "Tekshiring"),
        warn("Formulani ko‘rib chiqing", "Claude formulani yozadi — bir-ikki katakni qo‘lda tekshiring. Bank ma’lumotlarini yuklamang."), gap=36),
    cta("Bugun *bitta jadval* tuzing", "Qaysi prompt foydali bo‘ldi? Izohda yozing.",
        ["Saqlab qo‘ying", "Hisobchingizga yuboring"]),
]))

POSTS.append(("124_muqova-qoidalari", "MONTAJ", [
    vcover("MONTAJ", "Bosib ko‘radigan *muqova*: 6 qoida", "Reels, YouTube va Telegram video muqovasi — birinchi soniyada tanlov shu yerda bo‘ladi.", art_muqova()),
    tips("", [
        ("3–4 so‘z", "Sarlavha qisqa va katta. Uzun gap kichik ekranda o‘qilmaydi."),
        ("Yuz va emotsiya", "Hayrat, savol, quvonch — odam yuzi ko‘zni tortadi."),
        ("Kontrast", "Qorong‘i fonda yorqin matn yoki aksincha. Rang 2–3 tadan oshmasin."),
    ]),
    tips("", [
        ("Bitta asosiy obyekt", "Mahsulot yoki yuz — kadrning yarmini egallasin."),
        ("Kichikda tekshiring", "Muqovani telefon ekranida kichraytirib ko‘ring: o‘qiladimi?"),
        ("Seriya uslubi", "Bir xil shrift va joylashuv — kanal tanilib qoladi."),
    ], start=4),
    prompt_slide("1", "Muqova *g‘oyasi* prompti",
                 "Video mavzusi: [mavzu]. Auditoriya: [kim]. Muqova uchun 5 ta variant taklif qil: 3–4 so‘zli sarlavha, kadrda nima bo‘ladi, yuz ifodasi, asosiy rang. Har birining qanday hisni uyg‘otishini bir gapda yoz."),
    col(hd('🔁', "Sinab *ko‘ring*"),
        bullets(["Bir video uchun 2 ta muqova tayyorlang", "YouTube’da Test & Compare bilan solishtiring",
                 "Instagram’da bir xil mavzudagi 2 videoni turli muqova bilan chiqaring"]), gap=38),
    cta("Keyingi muqovani *shunday* qiling", "Muqovangizni izohga tashlang — baholab beramiz.",
        ["Saqlab qo‘ying", "Montaj qiladigan do‘stingizga yuboring"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build19"
    print(json.dumps(render([(s, c, p) for s, c, p in POSTS], out), ensure_ascii=False))
