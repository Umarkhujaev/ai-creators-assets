"""Biznes avtomatlashtirish to'plami: 3 ta PDF qo'llanma + 6 ta karusel."""
import sys
sys.path.insert(0, "/home/claude/smm")
from kit_local import *
ACC["BIZNES"] = "#F5B841"
ACC["QO‘LLANMA PDF"] = "#5EE6A8"
G = "QO‘LLANMA PDF"


def guide_cover(title, sub, n_pages, items):
    li = "".join(f'<div class="li" style="font-size:32px"><b style="font-size:32px">{i:02d}</b><span>{t}</span></div>' for i, t in enumerate(items, 1))
    return f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;padding:30px 0 10px">
<div style="display:flex;flex-direction:column;gap:28px"><span class="pill">BEPUL QO‘LLANMA · {n_pages} SAHIFA</span>
<h1 style="font-size:92px">{rich(title)}</h1><div class="sub">{rich(sub)}</div></div>
<div class="card" style="padding:34px 38px"><div class="tag" style="margin-bottom:16px">ICHIDA</div><div class="list" style="gap:12px">{li}</div></div>
<div style="font-size:26px;color:#8C8A93;font-weight:700;letter-spacing:.1em">AI SEGMENT · AI CREATORS</div></div>'''


def tmpl(title, body, label="SHABLON"):
    return f'<div class="card" style="padding:34px 38px"><div class="tag" style="margin-bottom:14px">{label}</div><div style="font-family:Inter Display;font-weight:800;font-size:38px;margin-bottom:12px">{rich(title)}</div><p style="font-size:30px;line-height:1.45;color:#E9E4DA;white-space:pre-line">{esc(body)}</p></div>'


def plist(items, start=1, big=None):
    big = (len(items) <= 4) if big is None else big
    tf, df, pad = (38, 32, "30px 34px") if big else (31, 27, "24px 30px")
    out = '<div style="display:flex;flex-direction:column;gap:18px">'
    for i, (t, p) in enumerate(items, start):
        out += f'''<div class="card" style="padding:{pad}"><div style="display:flex;gap:16px;align-items:baseline"><b style="font-family:Inter Display;color:var(--a);font-size:{tf}px;min-width:50px">{i:02d}</b><div><div style="font-weight:800;font-size:{tf}px;margin-bottom:8px">{esc(t)}</div><div style="font-size:{df}px;line-height:1.4;color:#C9C3B9">{esc(p)}</div></div></div></div>'''
    return out + '</div>'


def page(title, inner, intro=""):
    return f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:30px">
<h2 style="font-size:64px">{rich(title)}</h2>{f'<p class="body" style="font-size:34px">{rich(intro)}</p>' if intro else ''}{inner}</div>'''


GUIDES = []

# ===== QO'LLANMA 1: Tizimlashtirish 7 qadam =====
G1 = [
    guide_cover("Biznesni Claude bilan *tizimlashtirish*: 7 qadam",
                "Egasiz ham ishlaydigan biznes uchun amaliy yo‘riqnoma: jarayon xaritasidan avtomatlashtirishgacha.", 12,
                ["Diagnostika: biznesingiz qayerda “qotadi”", "Jarayonlar xaritasi", "SOP — standart ish tartibi", "Rollar va mas’uliyat", "Ko‘rsatkichlar (KPI)", "Avtomatlashtirish", "Nazorat va yaxshilash"]),
    page("Nega *tizim* kerak?", bullets([
        "Hamma narsa egasiga bog‘liq — u yo‘q kun ish to‘xtaydi",
        "Har yangi xodimni qaytadan o‘rgatish kerak bo‘ladi",
        "Xatolar takrorlanadi, chunki ish tartibi yozilmagan",
        "Raqamlar yo‘q — qarorlar sezgiga qarab qabul qilinadi"]),
         "Tizim — bu ishni *kim bajarishidan qat’i nazar* bir xil natija beradigan tartib. Claude uni yozish, tekshirish va avtomatlashtirishni bir necha barobar tezlashtiradi."),
    step("01", "Diagnostika: qayerda *qotadi?*", "Har bir yo‘nalish bo‘yicha o‘zingizga 3 ta savol bering: nima ko‘p vaqt oladi, qayerda xato ko‘p, nima faqat sizga bog‘liq?",
         tmpl("Claude uchun prompt", "Men [soha] bo‘yicha [N] xodimli biznes egasiman. Quyida bir haftalik ishlarim ro‘yxati: [ro‘yxat]. Ularni sotuv, xizmat, moliya, HR, marketing bo‘limlariga ajrat. Har bo‘limda eng ko‘p vaqt oladigan, eng ko‘p xato beradigan va faqat menga bog‘liq bo‘lgan 3 ta ishni belgila.", "PROMPT")),
    step("02", "Jarayonlar *xaritasi*", "Har bir asosiy jarayonni (masalan, “buyurtma qabul qilish”) boshidan oxirigacha qadam-baqadam yozing: kim, nima qiladi, qaysi vosita, qancha vaqt.",
         tmpl("Claude uchun prompt", "“Buyurtma qabul qilish” jarayonini ovozli xabar/matn sifatida tushuntiraman: [tushuntirish]. Uni 8–12 qadamli jarayon xaritasiga aylantir: qadam | mas’ul | vosita | vaqt | xato bo‘lishi mumkin bo‘lgan joy. Oxirida 3 ta takomillashtirish taklif qil.", "PROMPT")),
    step("03", "SOP — *standart ish tartibi*", "Jarayon xaritasidan har bir xodim tushunadigan qisqa yo‘riqnoma yasaladi. Yaxshi SOP 1 sahifadan oshmaydi.",
         tmpl("SOP tuzilmasi", "1. Maqsad — nima uchun bu ish\n2. Qachon bajariladi\n3. Kerakli vositalar va kirishlar\n4. Qadamlar (raqamlangan, buyruq shaklida)\n5. Tayyor natija qanday ko‘rinadi\n6. Ko‘p uchraydigan xatolar")),
    step("04", "Rollar va *mas’uliyat*", "Har jarayon uchun bitta egasi bo‘lishi shart. Claude’dan RACI jadvalini tuzib berishni so‘rang.",
         exs("“Buni hamma qiladi” — demak hech kim qilmaydi", "Har jarayonda bitta mas’ul + bitta zaxira odam")),
    step("05", "Ko‘rsatkichlar — *KPI*", "O‘lchanmagan narsa boshqarilmaydi. Har bo‘limga 2–3 ta oddiy raqam yetarli.",
         plist([("Sotuv", "Yangi lidlar, konversiya %, o‘rtacha chek"), ("Xizmat", "Javob vaqti, shikoyatlar soni"), ("Moliya", "Kunlik tushum, xarajat, qarzdorlik"), ("HR", "Kechikishlar, xodim qo‘nimsizligi")], big=False)),
    step("06", "*Avtomatlashtirish*", "Takrorlanadigan va qoidasi aniq ishlarni birinchi navbatda avtomatlashtiring:",
         bullets(["Lid kelganda — xabar va jadvalga yozish (Telegram bot)", "Kunlik hisobot — jadvaldan avtomatik xulosa", "Mijozlarga javob — tayyor shablonlar", "Hujjatlar — shartnoma va hisob-faktura qoralamasi"]) +
         '<p class="body" style="font-size:30px;color:#9C978F">Batafsil: “Telegram + Claude: 10 ta tayyor avtomatlashtirish” qo‘llanmasi.</p>'),
    step("07", "Nazorat va *yaxshilash*", "Tizim bir marta quriladi, lekin har oy yangilanadi.",
         tmpl("Haftalik 30 daqiqalik ritual", "1. KPI’larni ko‘rib chiqish\n2. Takrorlangan xatolarni yozish\n3. Bitta SOP’ni yangilash\n4. Bitta yangi ishni avtomatlashtirish", "RITUAL")),
    page("Boshlash uchun *bitta hafta*", plist([
        ("1-kun", "Diagnostika promptini ishlating"), ("2–3-kun", "3 ta asosiy jarayon xaritasi"),
        ("4-kun", "Eng muhim jarayon uchun SOP"), ("5-kun", "Rollar va 6 ta KPI"),
        ("6–7-kun", "Birinchi avtomatlashtirish: lidlar boti yoki kunlik hisobot")])),
    page("Muhim *qoidalar*", warn("Claude — yordamchi, qaror sizniki", "Claude yozadi va tahlil qiladi, lekin raqamlar, narxlar va yuridik masalalarni o‘zingiz tekshiring. Mijozlarning shaxsiy ma’lumotlarini kerak bo‘lmasa yuklamang.") +
         warn("Kichikdan boshlang", "Hamma narsani bir kunda tizimlashtirmang. Bitta jarayon → SOP → avtomatlashtirish → keyingisi.")),
    cta("Savollaringiz *bormi?*", "AI SEGMENT jamoasi biznesingizni tizimlashtirish va avtomatlashtirishda yordam beradi.",
        ["AI CREATORS kanalida har kuni yangi qo‘llanmalar", "Konsultatsiya uchun: @segment_admin"]),
]
GUIDES.append(("G1_tizimlashtirish-7-qadam", G, G1))

# ===== QO'LLANMA 2: Telegram + Claude 10 avtomatlashtirish =====
AUTOS = [
    ("Lidlar boti", "Saytdan yoki reklamadan kelgan arizani bot qabul qiladi, sizga Telegramda yuboradi va jadvalga yozadi.", "Claude Code"),
    ("Buyurtma xabarnomasi", "Yangi buyurtma tushganda guruhga avtomatik xabar: kim, nima, qachon, summa.", "Claude Code + bot"),
    ("FAQ bot", "Narx, manzil, ish vaqti kabi 20 ta savolga bot javob beradi, qolganini menejerga uzatadi.", "Claude Code + bot"),
    ("Kunlik hisobot", "Har kuni 19:00 da kunning tushumi, lidlar va vazifalar bo‘yicha qisqa hisobot.", "Jadval + Claude"),
    ("Javob shablonlari", "“Narxi qancha?”, “Qimmat”, “O‘ylab ko‘raman” — sotuvchilar uchun tayyor javoblar bazasi.", "Claude Project"),
    ("Yig‘ilish bayonnomasi", "Ovozli yozuvdan qarorlar, mas’ullar va muddatlar ro‘yxati.", "Claude"),
    ("Hujjat qoralamasi", "Shartnoma, tijorat taklifi va hisob-fakturaning birinchi varianti shablon asosida.", "Claude Project"),
    ("Xodimlar eslatmasi", "Muddati yaqinlashgan vazifalar haqida botdan shaxsiy eslatma.", "Claude Code + bot"),
    ("Admin bot", "Guruhda spam va reklamani o‘chiradi, yangi a’zolarni kutib oladi.", "Claude Code + bot"),
    ("Kontent avtopilot", "Kanal uchun postlar tayyorlanadi va jadval bo‘yicha rejalashtiriladi — xuddi AI CREATORS kabi.", "Claude + Telegram"),
]
G2 = [guide_cover("Telegram + Claude: *10 ta tayyor* avtomatlashtirish",
                  "Kichik biznes uchun: qo‘lda qilinadigan ishlarni bot va AI’ga topshiring.", 10,
                  ["Qanday ishlaydi: 3 ta vosita", "10 ta avtomatlashtirish g‘oyasi", "Qaysi biridan boshlash kerak", "Lidlar boti: qadam-baqadam", "Xavfsizlik qoidalari"])]
G2.append(page("Qanday *ishlaydi?*", plist([
    ("Telegram bot", "@BotFather’da 2 daqiqada yaratiladi — mijoz va xodimlar bilan aloqa nuqtasi."),
    ("Claude Code", "Bot kodini yozadi, sozlaydi va xatolarni tuzatadi. Dasturchi bo‘lish shart emas."),
    ("Jadval yoki CRM", "Barcha ma’lumot bir joyda: lidlar, buyurtmalar, hisobotlar.")]),
    "Asosiy g‘oya oddiy: *bot ma’lumot yig‘adi, Claude uni qayta ishlaydi, jadval saqlaydi.*"))
for i in range(0, 10, 4):
    G2.append(page(f"Avtomatlashtirishlar *{i+1}–{min(i+4,10)}*", plist([(t, d + f"  · {v}") for t, d, v in AUTOS[i:i+4]], i + 1)))
G2.append(page("Qaysi biridan *boshlash?*", tmpl("Oddiy qoida", "Har kuni takrorlanadi + qoidasi aniq + xato qimmatga tushadi = birinchi navbatda avtomatlashtiring.\n\nKo‘p bizneslar uchun eng tez foyda: 1) Lidlar boti, 2) Kunlik hisobot, 3) Javob shablonlari.", "TANLASH")))
G2.append(page("Lidlar boti: *qadam-baqadam*", plist([
    ("Bot yarating", "@BotFather → /newbot → nom → token (tokenni hech kimga bermang)"),
    ("Claude Code’ni oching", "Yangi papka yarating va unda Claude Code’ni ishga tushiring"),
    ("Promptni bering", "Keyingi sahifadagi promptni nusxa oling"),
    ("Sinab ko‘ring", "O‘zingiz ariza qoldiring, xabar va jadval yozuvini tekshiring"),
    ("Serverga joylang", "24/7 ishlashi uchun VPS — Claude sozlab beradi")])))
G2.append(prompt_slide("★", "Lidlar boti uchun prompt",
                       "Python va aiogram’da Telegram bot yoz: mijozdan ism, telefon va xizmat turini so‘raydi, ma’lumotni CSV jadvalga yozadi va menga (admin ID .env da) yangi lid haqida xabar yuboradi. Token .env faylda tursin. O‘rnatish va ishga tushirishni oddiy tilda qadamma-qadam tushuntir.",
                       "Claude kodni yozadi, siz faqat tokenni .env fayliga qo‘yasiz."))
G2.append(page("*Xavfsizlik* qoidalari", warn("Token — parol", "Bot tokenini kodga yozmang, GitHub’ga yuklamang, chatga tashlamang.") +
               warn("Minimal ruxsat", "Botga faqat kerakli huquqlarni bering. Mijoz ma’lumotlarini faqat kerakli joyda saqlang.") +
               warn("Sinovdan keyin ishga tushiring", "Avval test guruhida tekshiring, keyin mijozlarga oching.")))
G2.append(cta("Tayyor tizim *kerakmi?*", "AI SEGMENT biznesingiz uchun botlar va avtomatlashtirishni sozlab beradi.", ["Konsultatsiya: @segment_admin", "Bepul qo‘llanmalar: AI CREATORS kanali"]))
GUIDES.append(("G2_telegram-claude-10-avto", G, G2))

# ===== QO'LLANMA 3: 30 ta biznes prompt =====
PR = {
    "Sotuv": [("Tijorat taklifi", "[Mijoz] uchun [xizmat] bo‘yicha 1 sahifalik tijorat taklifi yoz: muammo, yechim, natija, narx, keyingi qadam."),
              ("Sotuv skripti", "Telefon orqali [mahsulot] sotish uchun 5 bosqichli skript yoz: salomlashish, ehtiyoj, taqdimot, e’tiroz, yopish."),
              ("E’tirozlar", "“Qimmat”, “O‘ylab ko‘raman”, “Boshqasidan arzon” e’tirozlariga 3 tadan javob varianti."),
              ("Qayta aloqa", "Javob bermagan lidga 3 bosqichli eslatma xabarlari: 1, 3 va 7 kundan keyin."),
              ("Lid saralash", "Quyidagi lidlar ro‘yxatini issiq/iliq/sovuq ga ajrat va har biriga keyingi qadamni yoz: [ro‘yxat].")],
    "Marketing": [("Kontent-reja", "[Soha] biznesi uchun 2 haftalik Telegram kontent-rejasi: post turi, mavzu, maqsad."),
                  ("Reklama matni", "[Mahsulot] uchun 3 xil reklama matni: muammo, natija va ijtimoiy isbot uslubida."),
                  ("Mijoz portreti", "Ideal mijozimizning portretini tuz: yoshi, og‘rig‘i, istagi, e’tirozlari, qayerda o‘tiradi."),
                  ("Raqobatchi tahlili", "Raqobatchilar postlari va narxlari: [ma’lumot]. Kuchli va zaif tomonlari, biz uchun 5 ta imkoniyat."),
                  ("Sharh so‘rash", "Xizmatdan keyin mijozdan sharh so‘raydigan qisqa, iliq xabar.")],
    "HR": [("Vakansiya", "[Lavozim] uchun vakansiya matni: vazifalar, talablar, shartlar, qanday murojaat qilish."),
           ("Intervyu savollari", "[Lavozim] uchun 10 ta intervyu savoli va har biriga yaxshi javob belgisi."),
           ("Onboarding", "Yangi xodimning birinchi 5 kunlik reja: kim o‘rgatadi, nima o‘rganadi, qanday tekshiriladi."),
           ("Lavozim yo‘riqnomasi", "[Lavozim] uchun vazifalar, KPI va mas’uliyat chegaralari."),
           ("Fikr-mulohaza", "Xodimga qiyin fikr-mulohazani hurmat bilan, aniq misollar bilan yetkazish matni.")],
    "Moliya": [("Xarajat tahlili", "Oylik xarajatlar: [ro‘yxat]. 3 ta qisqartirish imkoniyati va xavflarini ko‘rsat."),
               ("Narx hisob-kitobi", "[Mahsulot] tannarxi [x], raqobatchilar narxi [y]. 3 xil narx strategiyasi va marja."),
               ("Pul oqimi rejasi", "Keyingi 3 oy uchun tushum va xarajatlar jadvali: optimistik/real/pessimistik."),
               ("Qarzdorlik eslatmasi", "To‘lovni kechiktirgan mijozga muloyim, lekin aniq eslatma."),
               ("Oylik hisobot", "Quyidagi raqamlardan rahbar uchun 1 sahifalik oylik xulosa yoz: [raqamlar].")],
    "Operatsiya": [("SOP", "Ushbu jarayon tavsifidan 1 sahifalik SOP yoz: [tavsif]. Maqsad, qadamlar, natija, xatolar."),
                   ("Jarayon xaritasi", "[Jarayon]ni qadam | mas’ul | vosita | vaqt jadvaliga aylantir."),
                   ("Yig‘ilish kun tartibi", "30 daqiqalik haftalik yig‘ilish kun tartibi va qaror qayd etish shabloni."),
                   ("Muammo tahlili", "Muammo: [tavsif]. “5 ta nega” usulida asosiy sababni top va 3 ta yechim taklif qil."),
                   ("Vazifa taqsimoti", "Ushbu loyiha vazifalarini 4 kishiga muddati va mas’uli bilan taqsimla: [vazifalar].")],
    "Mijozlar xizmati": [("Shikoyatga javob", "Shikoyat: [matn]. Kechirim, sabab, yechim va muddat bilan javob."),
                         ("FAQ", "Biznesimiz haqida 15 ta tez-tez beriladigan savol va qisqa javoblar: [ma’lumot]."),
                         ("Kutib olish xabari", "Yangi mijoz uchun xush kelibsiz xabari va keyingi qadamlar."),
                         ("So‘rovnoma", "Mijoz qoniqishini o‘lchash uchun 5 savollik qisqa so‘rovnoma."),
                         ("Sodiqlik taklifi", "Doimiy mijozlar uchun sodiqlik dasturi g‘oyasi va e’lon matni.")],
}
G3 = [guide_cover("Kichik biznes uchun *30 ta tayyor* prompt",
                  "Sotuv, marketing, HR, moliya, operatsiya va mijozlar xizmati — nusxa oling, [qavs]ni to‘ldiring, ishlating.", 9,
                  list(PR.keys()))]
G3.append(page("Qanday *ishlatish?*", plist([
    ("Project oching", "Claude’da biznesingiz uchun Project yarating va narxlar, xizmatlar, uslub haqida ma’lumot yuklang."),
    ("[Qavs]ni to‘ldiring", "Qavs ichiga o‘z ma’lumotingizni yozing — natija shunchalik aniq bo‘ladi."),
    ("Sayqallang", "“Qisqaroq qil”, “rasmiyroq”, “3 variant ber” deb davom eting."),
    ("Tekshiring", "Raqam, narx va yuridik matnlarni doim o‘zingiz tekshiring.")])))
n = 1
for sec, items in PR.items():
    G3.append(page(f"*{sec}*", plist(items, n)))
    n += len(items)
G3.append(cta("Promptlar *ishladimi?*", "Natijani izohda yozing. Eng foydali promptlar asosida yangi qo‘llanmalar tayyorlaymiz.", ["Saqlab qo‘ying va jamoangizga yuboring", "Konsultatsiya: @segment_admin"]))
GUIDES.append(("G3_30-biznes-prompt", G, G3))

# ===== KARUSEL POSTLAR =====
POSTS = []
POSTS.append(("B1_egasiz-biznes", "BIZNES", [
    cover("BIZNES", "Biznesingiz *sizsiz* bir hafta ishlay oladimi?",
          "5 ta belgi — tizimlashtirish vaqti kelganini ko‘rsatadi. Va bepul qo‘llanma.",
          '<div style="font-family:Inter Display;font-weight:800;font-size:200px;line-height:.8;color:var(--a)">?</div>'),
    tips("", [("Hamma savol sizga keladi", "Xodimlar o‘zi qaror qila olmaydi, chunki qoidalar yozilmagan."),
              ("Yangi xodim 1 oyda o‘rganadi", "Yo‘riqnoma yo‘q — har safar og‘zaki tushuntirasiz."),
              ("Bir xil xato takrorlanadi", "Sabab topilmaydi, chunki jarayon ko‘rinmaydi.")], 1),
    tips("", [("Raqamlarni bilmaysiz", "Kecha qancha lid keldi, qanchasi sotib oldi — javob yo‘q."),
              ("Kun bo‘yi “o‘t o‘chirasiz”", "Strategiyaga vaqt qolmaydi — faqat kundalik muammolar.")], 4),
    step("✓", "Yechim — *tizim*", "Jarayon xaritasi → SOP → rollar → KPI → avtomatlashtirish. Claude bilan bu haftalar emas, kunlar oladi.",
         bullets(["7 qadamli yo‘riqnoma", "Har qadam uchun tayyor prompt", "1 haftalik boshlash rejasi"])),
    cta("Bepul *qo‘llanma*", "“Biznesni Claude bilan tizimlashtirish: 7 qadam” — 12 sahifalik PDF shu post ostida.",
        ["Saqlab qo‘ying", "Izohda yozing: nechta belgi sizda bor?"]),
]))
POSTS.append(("B2_jarayon-xaritasi", "BIZNES", [
    cover("BIZNES", "Jarayon xaritasi — *30 daqiqada*, Claude bilan",
          "Tizimlashtirishning birinchi qadami: ishingiz qanday bajarilishini ko‘rinadigan qiling.",
          '<div style="display:flex;align-items:center;gap:0">' + "".join(
              f'<div style="padding:16px 20px;border-radius:16px;border:3px solid var(--a);color:var(--a);font-weight:800;font-size:26px">{t}</div>' + ('<div style="width:30px;height:3px;background:var(--a)"></div>' if t != "Yopish" else '') for t in ["Lid", "Qo‘ng‘iroq", "Taklif", "Yopish"]) + '</div>'),
    step("01", "Jarayonni *tanlang*", "Eng ko‘p takrorlanadigan va eng ko‘p xato beradigan jarayondan boshlang: buyurtma, sotuv, yetkazib berish.",
         exs("“Butun biznesni bir kunda xaritaga solaman”", "“Bugun faqat buyurtma qabul qilish jarayoni”")),
    step("02", "Ovoz bilan *aytib bering*", "Telefonda 3–5 daqiqa gapiring: mijoz yozgandan to pul tushgunicha nima bo‘ladi. Matnga o‘girib Claude’ga bering."),
    prompt_slide("3", "Xaritaga aylantiring",
                 "Quyidagi tavsifni jarayon xaritasiga aylantir: qadam | mas’ul | vosita | vaqt | xato bo‘lishi mumkin joy. 8–12 qadam. Oxirida 3 ta takomillashtirish va avtomatlashtirish mumkin bo‘lgan 2 ta qadamni belgila. Tavsif: [matn]"),
    step("04", "*Tekshiring* va yuring", "Xaritani mas’ul xodim bilan 10 daqiqada ko‘rib chiqing — haqiqatda ham shundaymi? Keyin undan SOP yasaladi."),
    cta("Keyingi qadam — *SOP*", "Xaritadan har bir xodim tushunadigan yo‘riqnoma qanday yoziladi — keyingi postda.",
        ["Saqlab qo‘ying", "Qaysi jarayondan boshlaysiz? Izohda yozing"]),
]))
POSTS.append(("B3_sop-yozish", "BIZNES", [
    cover("BIZNES", "SOP: xodim *so‘ramasdan* to‘g‘ri bajarsin",
          "Standart ish tartibini Claude bilan 15 daqiqada yozish — tayyor shablon bilan.",
          '<div class="code" style="align-self:flex-start;font-size:28px">SOP-001 · Buyurtma qabul qilish<br><span class="c">versiya 1.2 · mas’ul: menejer</span></div>'),
    page("Yaxshi SOP’ning *6 qismi*", plist([("Maqsad", "Nima uchun bu ish bajariladi"), ("Vaqti", "Qachon va qanchalik tez-tez"), ("Kirishlar", "Kerakli vositalar va ma’lumotlar"),
                                             ("Qadamlar", "Raqamlangan, buyruq shaklida"), ("Natija", "Tayyor ish qanday ko‘rinadi"), ("Xatolar", "Ko‘p uchraydigan xatolar va yechimi")])),
    prompt_slide("★", "SOP uchun prompt",
                 "Ushbu jarayon xaritasidan 1 sahifalik SOP yoz: maqsad, vaqti, kirishlar, raqamlangan qadamlar (buyruq shaklida), tayyor natija mezonlari, 3 ta ko‘p uchraydigan xato. Til: oddiy, yangi xodim tushunadigan. Xarita: [xarita]"),
    tips("SOP *ishlashi* uchun", [("Bir sahifa", "Uzun SOP o‘qilmaydi."), ("Joyida tursin", "Xodim ish paytida ochadigan joyda: Telegram, Notion, papka."),
                                  ("Har oy yangilang", "Xato takrorlansa — SOP’ga qo‘shing.")]),
    cta("Bitta SOP — *bitta tinch kun*", "Eng ko‘p savol beriladigan ishdan boshlang.", ["Saqlab qo‘ying", "Jamoangizga yuboring"]),
]))
POSTS.append(("B4_telegram-avto", "BIZNES", [
    cover("BIZNES", "Telegram + Claude: biznes uchun *5 ta avtomatlashtirish*",
          "Qo‘lda qilinadigan ishlarni botga topshiring. To‘liq ro‘yxat — 10 ta, bepul qo‘llanmada.",
          chat_visual([("bot", "🆕 Yangi lid: Aziz, +998 90 ..., Brending"), ("me", "Qabul qildim, 10 daqiqada qo‘ng‘iroq qilaman"), ("bot", "📊 Bugungi hisobot: 12 lid, 4 sotuv")])),
    page("Avtomatlashtirishlar *1–3*", plist([(t, d) for t, d, v in AUTOS[:3]], 1)),
    page("Avtomatlashtirishlar *4–5*", plist([(t, d) for t, d, v in AUTOS[3:5]], 4) + '<p class="body" style="font-size:30px;color:#9C978F">Qolgan 5 tasi: yig‘ilish bayonnomasi, hujjat qoralamasi, xodim eslatmalari, admin bot, kontent avtopilot.</p>'),
    step("?", "Qanday *ishlaydi?*", "Bot ma’lumot yig‘adi, Claude uni qayta ishlaydi, jadval saqlaydi. Bot kodini Claude Code yozadi — dasturchi bo‘lish shart emas."),
    cta("Bepul *qo‘llanma*", "“Telegram + Claude: 10 ta tayyor avtomatlashtirish” — qadam-baqadam va tayyor prompt bilan.", ["Saqlab qo‘ying", "Qaysi biri sizga kerak? Raqamini izohda yozing"]),
]))
POSTS.append(("B5_kunlik-hisobot", "BIZNES", [
    cover("BIZNES", "Kunlik hisobot *o‘zi* yig‘ilsin",
          "Rahbar har kuni 19:00 da 5 qatorlik xulosa oladi — hech kimdan so‘ramasdan.",
          '<div style="display:grid;grid-template-columns:repeat(3,auto);gap:14px;align-self:flex-start">' + "".join(
              f'<div class="card" style="padding:18px 24px"><div class="stat" style="font-size:54px">{v}</div><div class="lbl" style="font-size:22px">{l}</div></div>' for v, l in [("12", "lid"), ("4", "sotuv"), ("3.2M", "tushum")]) + '</div>'),
    step("01", "Bitta *jadval*", "Hamma ma’lumot bitta jadvalga tushsin: sana | lid | manba | holat | summa. Bot yoki xodim to‘ldiradi."),
    step("02", "Ko‘rsatkichlarni *tanlang*", "Kunlik hisobotga 3–5 ta raqam yetarli:",
         bullets(["Yangi lidlar va manbasi", "Sotuvlar va konversiya", "Tushum", "Muammoli holatlar"])),
    prompt_slide("3", "Xulosa uchun prompt",
                 "Ushbu jadvaldan bugungi kun bo‘yicha rahbar uchun 5 qatorlik hisobot yoz: raqamlar, kechagi kun bilan farq, 1 ta xavf, 1 ta tavsiya. Jadval: [ma’lumot]"),
    step("04", "*Avtomatlashtiring*", "Keyingi bosqich: bot har kuni 19:00 da jadvalni o‘qib, Claude yozgan xulosani rahbarga yuboradi. Kodni Claude Code yozib beradi."),
    cta("Raqam bor joyda — *nazorat* bor", "Bugundan jadval yuritishni boshlang.", ["Saqlab qo‘ying", "Qaysi KPI’larni kuzatasiz? Izohda yozing"]),
]))
POSTS.append(("B6_ai-agent-kanal", "BIZNES", [
    cover("BIZNES", "Bu kanalni *AI agent* yuritadi",
          "Real keys: kontent qanday avtomatik tayyorlanadi va rejalashtiriladi. Biznesingizga ham shu yondashuv.",
          '<div style="display:flex;gap:14px;align-items:center">' + "".join(
              f'<div style="padding:16px 22px;border-radius:16px;background:var(--a);color:#0C0C10;font-weight:800;font-size:26px">{t}</div>' + ('<div style="color:var(--a);font-size:40px;font-weight:800">→</div>' if t != "Kanal" else '') for t in ["Tadqiqot", "Dizayn", "Kanal"]) + '</div>'),
    page("Tizim *qanday* ishlaydi", plist([
        ("Tadqiqot", "Claude yangiliklarni rasmiy manbalardan yig‘adi va faktlarni tekshiradi."),
        ("Kontent", "Karusel slaydlari va izohlar yagona dizayn tizimida yaratiladi."),
        ("Rejalashtirish", "Postlar kuniga 4 marta chiqadigan qilib Telegram’da rejalashtiriladi."),
        ("Nazorat", "Har bosqich tekshiriladi, inson faqat yo‘nalish beradi.")])),
    step("?", "Biznes uchun *saboq*", "Xuddi shu yondashuv har qanday takrorlanadigan ishga mos: hisobotlar, mijozlarga javob, hujjatlar, lidlar.",
         exs("“AI hammasini o‘zi qiladi”", "Aniq jarayon + tekshiruv + AI = barqaror natija")),
    cta("Sizga ham *shunday tizim* kerakmi?", "AI SEGMENT biznes jarayonlarini tizimlashtirish va avtomatlashtirishda yordam beradi.", ["Konsultatsiya: @segment_admin", "Bepul qo‘llanmalar — kanalda"]),
]))

if __name__ == "__main__":
    import json
    r1 = render(GUIDES, "/home/claude/smm/build_biz/guides")
    r2 = render(POSTS, "/home/claude/smm/build_biz/posts")
    print(json.dumps({**r1, **r2}, ensure_ascii=False))
