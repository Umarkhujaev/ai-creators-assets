import json, sys
CAPTIONS = {
"81_490k-suhbat": """📊 490 074 kishi: odamlar AI'dan aslida nima istaydi?

10-dekabr: Anthropic 180 davlatdagi Claude foydalanuvchilari bilan o'tkazilgan suhbatlar natijasini e'lon qildi. Suhbatlarni Claude o'zi olib borgan.

🔹 Eng ko'p so'ralgani: xavfsizroq AI — 32%, ko'proq imkoniyat (arzon narx, katta limit) — 27%
🔹 O'z moliyasi haqidagi hikoyalarning 76% i ijobiy, boshqalarga ta'siri haqidagilarning 82% i salbiy
🔹 Talabalarning 74% i: "AI o'qishimga yordam berdi", sinfdoshlari haqida — atigi 34%
🔹 215 038 kishi o'zi so'ralmasdan AI'ga haddan tashqari bog'lanib qolishdan xavotir bildirgan

🌍 Boy davlatlar ko'proq xavfsizlik, kambag'alroq davlatlar ko'proq arzon narx so'raydi.

💡 Kreator uchun xulosa: Claude — yordamchi, g'oya va ovoz sizniki bo'lsin. AI'dan qayerda foydalanganingizni ochiq ayting — bu ishonch beradi.

⚠️ Qatnashchilar ixtiyoriy Claude foydalanuvchilari, natija butun aholini to'liq aks ettirmaydi.

AI'dan siz nima istaysiz? Izohda yozing 👇

#Claude #Anthropic #AIyangiliklar""",

"82_duet-sozlash": """🤝 Claude Duet: ertaga — 17-dekabrda jamoalarga yoqiladi

Duet — ishni siz so'ramasdan boshlaydigan agent: pochta, kalendar va hujjatlarni kuzatadi, ertalabki brif va tayyor qoralamalar beradi.

👤 Kimga: Pro, Max, Ultra va Team (qo'shimcha to'lovsiz). iPhone, Android, Mac yoki claude.ai/duet. 153 davlat; EEA, Buyuk Britaniya va Shveytsariyada hozircha yo'q.

⚙️ Birinchi 10 daqiqa:
1. claude.ai/duet ga kiring
2. Profil → Connections — ilovalarni ulang
3. Profil → Rules — qoidalarni vazifadan OLDIN yozing
4. Chatda: "Har ish kuni 8:00 da kunlik xulosa yubor"

🛡 Nazorat: muhim ishdan oldin qaror kartasi chiqadi, to'lovdan oldin har doim so'raydi. "Pause all scheduled tasks" — hammasini to'xtatadi.

🏢 Team egalari: Organization settings → Products → Claude Duet → Enable now yoki Keep disabled. Tanlamasangiz — 17-dekabr o'zi yoqiladi.

⚠️ Fonda ishlaydi va haftalik limitdan sarflaydi.

Duet'ga qaysi ishni topshirardingiz? 👇

#Claude #ClaudeDuet #AIyangiliklar #Anthropic""",

"83_oqish-konspekt": """📚 Claude bilan 2 barobar tez o'rganing: 6 ta prompt

Kitob, ma'ruza yoki video — konspekt, kartochka, test va mustahkam bilim.

🔑 Asosiy qoida: Claude o'rningizga o'ylasa — unutasiz. Siz o'ylab, Claude tekshirsa — eslab qolasiz.

1️⃣ Aqlli konspekt — 5 g'oya, misollar, lug'at va bir jumlali xulosa
2️⃣ Feynman usuli — o'z so'zingiz bilan tushuntirasiz, Claude bo'shliqlarni topadi
3️⃣ Test-trenajyor — 10 savol, har javobga baho va izoh
4️⃣ Kartochkalar — Anki uchun CSV formatda 20 ta karta
5️⃣ Oddiydan murakkabga — 3 darajada tushuntirish
6️⃣ O'quv reja — maqsad va vaqtingizga mos haftalik reja

⚠️ Sana, raqam va iqtiboslarni asl manbada tekshiring. Claude — repetitor, javob ko'chiradigan vosita emas.

Tayyor promptlar karuselda — nusxalab ishlating.

📌 Saqlab qo'ying va talaba do'stingizga yuboring! Hozir nimani o'rganyapsiz? 👇

#Claude #Promptlar #Qollanma #Talim""",

"84_email-marketing": """📩 Ochiladigan email: Claude bilan 5 ta prompt

Yangi mijoz, aksiya yoki yangilik — xatni o'qitadigan va sotadigan tuzilma.

✅ Yaxshi xat:
• Mavzu satri 6–9 so'z, foyda yoki qiziqish bilan
• Preheader mavzuni davom ettiradi
• Bir xat — bitta maqsad, bitta tugma
• "Biz" haqida emas, "siz" haqida

🔹 1. Mavzu satrlari — 10 variant + preheader, A/B test uchun
🔹 2. Xush kelibsiz seriyasi — 1, 3 va 6-kun xatlari
🔹 3. Aksiya xati — muammo → yechim → dalil → taklif → muddat
🔹 4. Qayta faollashtirish — uzoq vaqt ochmaganlarga
🔹 5. Natijani tahlil — statistikadan 3 ta aniq tavsiya

⚠️ Faqat obuna bo'lganlarga yozing, har xatda "obunani bekor qilish" havolasi bo'lsin. KATTA HARF va "BEPUL!!!" spam papkaga tushiradi.

💡 Algoritm o'zgarsa ham, obunachilar ro'yxati sizda qoladi.

📌 Saqlab qo'ying! Biznesingizda email ishlatasizmi? 👇

#Startap #Marketing #Claude #Promptlar""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items():
        print(k, len(v))
        assert len(v) <= 1000, k
    json.dump(CAPTIONS, open(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/captions9.json", "w"), ensure_ascii=False, indent=1)
