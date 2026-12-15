"""8-partiya: 15-dek 16:00, 20:00; 16-dek 08:00, 12:00."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []


def col(*parts, gap=40):
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">' + "".join(parts) + '</div>'


def chips(items):
    return '<div style="display:flex;gap:16px;flex-wrap:wrap">' + "".join(
        f'<div style="padding:16px 26px;border-radius:18px;border:2px solid var(--a);font-size:30px;font-weight:800;color:{"#0C0C10" if hl else "#F4EFE6"};background:{"var(--a)" if hl else "transparent"}">{esc(t)}</div>'
        for t, hl in items) + '</div>'


def two_lists(t1, items1, t2, items2):
    def box(t, items, good):
        c = "rgba(120,230,160," if good else "rgba(255,90,90,"
        mk = "✓" if good else "✕"
        col_ = "#78E6A0" if good else "#FF5A5A"
        li = "".join(f'<div style="display:flex;gap:16px;font-size:31px;line-height:1.35;color:#E4DFD6;font-weight:500"><b style="color:{col_};flex:none">{mk}</b><span>{rich(x)}</span></div>' for x in items)
        return (f'<div style="padding:28px 32px;border-radius:24px;background:{c}.07);border:1px solid {c}.28)">'
                f'<div style="font-size:30px;font-weight:800;letter-spacing:.1em;color:{col_};margin-bottom:18px">{esc(t)}</div>'
                f'<div style="display:flex;flex-direction:column;gap:14px">{li}</div></div>')
    return box(t1, items1, True) + box(t2, items2, False)


def widget_grid():
    def w(big, small, span=1, hl=False):
        bg = "var(--a)" if hl else "#1A1A23"
        fg = "#0C0C10" if hl else "#F4EFE6"
        sub = "#3A2A20" if hl else "#9C978F"
        return (f'<div style="grid-column:span {span};height:190px;border-radius:40px;background:{bg};border:1px solid #2C2C38;'
                f'padding:26px 30px;display:flex;flex-direction:column;justify-content:space-between">'
                f'<div style="font-size:24px;font-weight:700;color:{sub};letter-spacing:.04em">{esc(small)}</div>'
                f'<div style="font-family:\'Inter Display\';font-size:52px;font-weight:800;letter-spacing:-.02em;color:{fg};line-height:1">{esc(big)}</div></div>')
    return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">'
            + w("14:00 · Zoom", "KEYINGI UCHRASHUV", 2, True)
            + w("6 kun", "KURS BOSHLANISHI")
            + w("3 / 4", "BUGUNGI POSTLAR")
            + '</div>')


# 15-dek 16:00 — YANGILIK: Claude Home Screen vidjetlari
POSTS.append(("71_claude-vidjetlar", "YANGILIK", [
    cover("YANGILIK", "Claude endi telefoningizga *vidjet* yasaydi",
          "14-dekabr: iPhone va Android asosiy ekrani uchun shaxsiy vidjetlar (beta). Nima, kimga va qanday.",
          widget_grid()),
    step("01", "Bu *nima?*", "Claude’ga oddiy matn bilan yozasiz — u asosiy ekran (Home Screen) uchun *o‘zingizga mos vidjet* yasab beradi.",
         bullets(["Ulangan *bitta ilovadan* ma’lumot oladi (masalan, kalendar)",
                  "Ilova yopiq bo‘lsa ham *o‘zi yangilanadi*",
                  "Yoqmasa — “rangini o‘zgartir” deb yozasiz, Claude qayta yasaydi"])),
    col('<div class="num">02</div><h2>Kimga <em>ochiq?</em></h2>',
        chips([("PRO", True), ("MAX", True), ("ULTRA", True), ("BETA", False)]),
        bullets(["iPhone: *iOS 26.4* yoki yangiroq",
                 "Android: *Android 12* yoki yangiroq",
                 "Claude ilovasining *eng so‘nggi* versiyasi"]),
        warn("Beta", "Claude vidjetni birinchi urinishda to‘g‘ri yasamasligi mumkin — o‘zgartirishni so‘rang."), gap=34),
    tips("3 qadamda *yasash*", [
        ("Ilovani yangilang", "App Store yoki Google Play’da Claude’ni oxirgi versiyaga yangilang."),
        ("Vidjet so‘rang", "“Asosiy ekran uchun vidjet yasa…” deb, nima ko‘rinishi va qanday ko‘rinishini yozing."),
        ("Ekranga qo‘shing", "Tayyor vidjetni telefon asosiy ekraniga joylang (keyingi slayd)."),
    ]),
    col('<div class="num">03</div><h2>iPhone’da <em>joylash</em></h2>',
        path("Ekranni bosib turing", "Edit", "Add Widget", "Claude"),
        path("Widgets", "Add Widget", "Choose", "Vidjetingiz"),
        '<h2 style="font-size:52px;margin-top:10px">Android’da <em>bonus</em></h2>',
        bullets(["Ro‘yxatni vidjet ichida *aylantirish*",
                 "Vidjetga to‘g‘ridan-to‘g‘ri *yozish*",
                 "Ranglarni *fon rasmiga* moslash"]), gap=32),
    prompt_slide("4", "Kreator vidjeti",
                 "Asosiy ekranim uchun vidjet yasa: kanalimga keyingi post chiqishigacha qolgan vaqt va bugungi 3 ta vazifa. Qora fon, to‘q sariq urg‘u, katta raqamlar.",
                 "Yana g‘oyalar: uchrashuvga tayyorgarlik, kurs boshlanishigacha countdown, kunlik inglizcha so‘z, suv ichish hisobi."),
    tips("Bilib *qo‘ying*", [
        ("Limitdan sarflanadi", "Vidjet yasash va uning Claude’ga so‘rovlari tarif limitingizga kiradi — ilova yopiq bo‘lsa ham."),
        ("Yangilanish", "Odatda har 15–60 daqiqada. Ilovani 7 kun ochmasangiz, yangilanish to‘xtaydi."),
        ("Cheklovlar", "Vidjetni hozircha ulashib bo‘lmaydi; sog‘liq va moliya konnektorlarining aksariyati ishlamaydi."),
    ]),
    cta("Telefon — endi *shaxsiy panel*", "Har kuni ko‘radigan narsangizni Claude bir jumla bilan vidjetga aylantiradi.",
        ["Saqlab qo‘ying", "Izohda yozing: qanday vidjet yasagan bo‘lardingiz?"]),
]))

# 15-dek 20:00 — YANGILIK: Claude Science ilovasi 16-dekabrda yopiladi
POSTS.append(("72_claude-science-16dek", "YANGILIK", [
    stat_cover("YANGILIK", "16-DEK", "Claude Science ilovasi *ertaga* yopiladi",
               "Tadqiqotchi, talaba yoki analitikmisiz? Ishingiz o‘chmaydi, lekin o‘zi ko‘chmaydi. Nima qilish kerak — 3 qadamda."),
    step("01", "Nima *o‘zgaryapti?*", "",
         bullets(["Alohida Claude Science desktop ilovasiga kirish *16-dekabr* tugaydi (Enterprise — 8-yanvar 2027)",
                  "Claude Science yo‘qolmaydi — endi *Claude ichida plagin* (beta): claude.ai/science",
                  "Ilovani endi yuklab olib ham, qayta o‘rnatib ham bo‘lmaydi"])),
    col('<div class="num">02</div><h2>Ishingiz <em>qayerda?</em></h2>',
        '<p class="body">Loyiha, chat va fayllar Claude akkauntingizda emas — <em>kompyuteringizda</em>, uy papkasidagi <em>.claude-science</em> ichida.</p>',
        warn("O‘chirmang!", "*.claude-science* papkasini o‘chirmang va kompyuterni tozalamang — bu ishingizning yagona nusxasi bo‘lishi mumkin."), gap=40),
    tips("3 qadamda *ko‘chirish*", [
        ("Ilovadan to‘liq chiqing", "Oynani yopish yetmaydi — ilovani butunlay yoping (Quit)."),
        ("Ko‘chirish sahifasi", "O‘sha kompyuterda *claude.ai/move-claude-science* ni oching, to‘g‘ri akkauntda ekaningizni tekshiring."),
        ("orgs papkasini tanlang", ".claude-science ichidagi *orgs* papkasini ko‘rsating va kerakli loyihalarni belgilang."),
    ]),
    col('<h2>Nima <em>ko‘chadi?</em></h2>',
        two_lists("KO‘CHADI", ["Chatlar — davom ettirsa bo‘ladi", "Saqlangan fayllar: grafiklar, PDF",
                              "Loyiha ko‘rsatmalari va xotirasi", "Tanlasangiz: skill’lar, xotiralar"],
                  "KO‘CHMAYDI", ["API kalitlar va parollar", "Notebook’dagi kod — oldin *.ipynb* qilib yuklab oling",
                                 "250 MB dan katta fayllar", "Fayllarning eski versiyalari"]), gap=26),
    col('<div class="num">04</div><h2>Kimga va <em>qancha?</em></h2>',
        bullets(["Claude ichida: *Pro, Max, Ultra*, Team va Enterprise (beta; jamoada admin yoqishi kerak)",
                 "Narx o‘zgarmaydi — tarifga kiradi, *umumiy limitdan* foydalanadi",
                 "Kod sukut bo‘yicha *bulutda* ishlaydi; o‘z kompyuteringiz yoki klasteringizni ham ulash mumkin"]),
        warn("Shoshilmang, lekin kechiktirmang", "Ishni kirish tugagach ham qo‘shish mumkin. Ammo uzilishsiz davom etish uchun bugun ko‘chirgan ma’qul."), gap=32),
    cta("Ilm — endi *Claude ichida*", "Ma’lumot tahlili, adabiyot sharhi va grafiklar — hammasi bitta joyda.",
        ["Saqlab qo‘ying va hamkasbingizga yuboring", "Izohda yozing: Claude’ni tadqiqotda ishlatasizmi?"]),
]))

# 16-dek 08:00 — FOYDALI: matn tahriri promptlari
POSTS.append(("73_matn-tahriri", "FOYDALI", [
    cover("FOYDALI", "Matningizni *professional* qiling: 6 ta tahrir prompti",
          "Post, xat, maqola yoki ssenariy — Claude bilan 2 daqiqada toza, qisqa va ta’sirli.",
          exs("Assalomu alaykum, sizlarga shuni aytmoqchi edimki, bizda yangi kurs ochilayotgani haqida…",
              "Yangi kurs ochildi: 4 haftada AI bilan montaj. Joylar soni — 20 ta.")),
    col('<h2>Oltin <em>qoida</em></h2>',
        '<p class="body">Claude’ga matn <em>kim uchun</em> va <em>nima uchun</em> yozilganini ayting — tahrir shunga qarab o‘zgaradi.</p>',
        exs("“Matnni to‘g‘irla”",
            "“Bu Telegram post, o‘quvchi — yosh tadbirkorlar. Grammatikani to‘g‘irla, ohangni saqla.”")),
    prompt_slide("1", "Faqat xatolar",
                 "Matndagi imlo, tinish belgisi va grammatika xatolarini to‘g‘irla. Uslub va so‘zlarni o‘zgartirma. Oxirida nimani tuzatganingni ro‘yxat qil: [matn]",
                 "Ro‘yxat bo‘lsa — har bir o‘zgarishni nazorat qilasiz."),
    prompt_slide("2", "Qisqartirish",
                 "Bu matnni ma’nosini yo‘qotmasdan 40% qisqartir. Takror, “suv” va keraksiz kirish so‘zlarini olib tashla. 2 variant ber: qisqa va juda qisqa.",
                 "Telegram va Instagram’da qisqa matn ko‘proq o‘qiladi."),
    prompt_slide("3", "Ohang",
                 "Shu matnni 3 xil ohangda qayta yoz: rasmiy (rahbarga), do‘stona (mijozga), qisqa va dadil (Telegram post uchun).",
                 "Bitta matn — uch xil auditoriya."),
    prompt_slide("4", "Sarlavha va ilmoq",
                 "Bu post uchun 7 ta sarlavha va 3 ta birinchi jumla variantini yoz. Har biri qiziqish uyg‘otsin, lekin aldamchi bo‘lmasin.",
                 "Birinchi jumla — o‘qiladimi yo‘qmi, shuni hal qiladi."),
    prompt_slide("5", "Muharrir ko‘zi",
                 "Professional muharrir sifatida matnimni bahola: tushunarlilik, tuzilish, ishonarlilik (1–10). Eng zaif 3 joyni ko‘rsat, lekin o‘zing qayta yozma.",
                 "O‘zingiz tuzatsangiz — yozish mahoratingiz o‘sadi."),
    prompt_slide("6", "O‘z uslubingiz",
                 "Mana 3 ta eski postim: [...]. Uslubimni tahlil qil (jumla uzunligi, so‘zlar, emoji) va yangi matnni aynan shu uslubda tahrirla.",
                 "Matn “AI yozgandek” emas, sizdek chiqadi."),
    tips("Ehtiyot *bo‘ling*", [
        ("Faktlarga tegmasin", "“Raqam, ism va sanalarni o‘zgartirma” deb qo‘shib qo‘ying."),
        ("O‘zbekchani tekshiring", "o‘/g‘ harflari va atamalarni oxirida bir ko‘zdan kechiring."),
        ("Avval — keyin", "“O‘zgarishlarni jadvalda ko‘rsat” desangiz, farqni bir qarashda ko‘rasiz."),
    ]),
    cta("Yaxshi matn = *ko‘proq ishonch*", "Har bir post, xat va taklifingiz endi professional ko‘rinadi.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi prompt sizga eng kerak?"]),
]))

# 16-dek 12:00 — BOT: Telegram bot + Stars to'lov
POSTS.append(("74_stars-tolov-bot", "BOT", [
    cover("BOT", "Telegram bot + *Stars* to‘lov 1 kechada",
          "PDF, kurs yoki prompt to‘plamini bot orqali soting. Kod, qoidalar va tayyor prompt.",
          chat_visual([("bot", "📘 Prompt to‘plami — 50 ⭐  [To‘lash]"),
                       ("me", "To‘landi ✅"),
                       ("bot", "Rahmat! Mana faylingiz 📎")])),
    step("01", "Nega *Stars?*", "",
         bullets(["Telegram qoidasi: *raqamli* tovar va xizmatlar uchun to‘lov — faqat *Telegram Stars* (valyuta kodi *XTR*)",
                  "To‘lov provayderini ulash shart emas — *provider_token* bo‘sh qoladi",
                  "Foydalanuvchi Telegram’dan chiqmasdan, bir necha bosishda to‘laydi"])),
    tips("To‘lov *qanday ishlaydi*", [
        ("Hisob (invoice)", "Bot XTR’da narxi yozilgan hisob yuboradi."),
        ("Tekshiruv", "pre_checkout_query’ga *10 soniya* ichida javob bermasa — to‘lov bekor bo‘ladi."),
        ("Tasdiq", "Tovarni faqat *successful_payment* kelgandan keyin bering."),
        ("Qaytarish", "Kerak bo‘lsa — refundStarPayment bilan pulni qaytarasiz."),
    ]),
    prompt_slide("2", "Claude Code’ga prompt",
                 "Python aiogram 3 da bot yoz: /buy 50 Stars (XTR) lik hisob yuborsin, pre_checkout_query’ga darhol ok bersin, to‘lov kelganda PDF yuborsin va uni SQLite’ga yozsin. /terms va /paysupport ham bo‘lsin. Token .env dan.",
                 "Claude Code fayllarni yaratadi, kutubxonalarni o‘rnatadi va ishga tushiradi."),
    col('<div class="num">03</div><h2>Kodning <em>yuragi</em></h2>',
        code("# /buy — hisob yuborish\nawait message.answer_invoice(\n  title=\"Prompt to‘plami\",\n  description=\"50 ta prompt (PDF)\",\n  payload=\"pack_50\",\n  currency=\"XTR\",\n  prices=[LabeledPrice(\n    label=\"PDF\", amount=50)])", 29),
        '<p class="body" style="font-size:31px;color:#9C978F">amount — Stars soni. provider_token yozilmaydi.</p>', gap=30),
    col('<div class="num">04</div><h2>To‘lovni <em>qabul qilish</em></h2>',
        code("@dp.pre_checkout_query()\nasync def pre(q: PreCheckoutQuery):\n    await q.answer(ok=True)\n\n@dp.message(F.successful_payment)\nasync def paid(m: Message):\n    await m.answer_document(\n        FSInputFile(\"pack.pdf\"))", 29),
        '<p class="body" style="font-size:31px;color:#9C978F">To‘lov ma’lumotlari: m.successful_payment ichida.</p>', gap=30),
    tips("Majburiy *qoidalar*", [
        ("/terms", "Foydalanish shartlari — xariddan oldin ko‘rsatilishi kerak."),
        ("/paysupport", "To‘lov muammolariga javob berishingiz shart."),
        ("Javobgarlik", "Telegram qoidasiga ko‘ra nizolarni dasturchi hal qiladi — halol bo‘ling."),
    ]),
    col('<div class="num">05</div><h2>Sinov va <em>ishga tushirish</em></h2>',
        bullets(["Avval o‘zingiz *1 ⭐* narx bilan sinab ko‘ring",
                 "Xato chiqsa — xato matnini Claude Code’ga tashlang, tuzatadi",
                 "Bot doim ishlashi uchun serverga (VPS) joylang — Claude Code xizmat faylini ham yozadi",
                 "Yig‘ilgan Stars — Telegram Ads yoki mukofotga; shartlari Bot Developer Terms’da"]), gap=36),
    cta("Bilim → *daromad*", "Bitta PDF yoki kursni avtomatik sotadigan bot — kanalingizning birinchi raqamli mahsuloti.",
        ["Saqlab qo‘ying", "Izohda yozing: botingizda nima sotgan bo‘lardingiz?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build8"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
