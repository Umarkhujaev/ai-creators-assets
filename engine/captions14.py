import json, sys
CAPTIONS = {
"100_claude-office": """📎 Claude endi Word, Excel, PowerPoint va Outlook ichida ishlaydi

16-dekabr yangilanishi nima berdi:

📝 Word — Claude'ning barcha tahrirlari bitta ro'yxatda, har birini qabul qilasiz yoki rad etasiz
📊 PowerPoint — bir nechta slaydni birdan quradi, birinchi slayd uslub namunasi bo'ladi
📧 Outlook — "juda rasmiy" desangiz, keyingi qoralamalarda ham eslab qoladi

⚙️ O'rnatish: Microsoft Marketplace → Claude for Microsoft 365 → Get it now. So'ng Word'da Home → Add-ins.

👥 Pro, Max, Team, Enterprise. Office 2016/2019 da ishlamaydi — Microsoft 365 obunasi yoki brauzerdagi Word kerak.

🤖 Karuselda 2 ta tayyor prompt: shartnomadagi xavfli bandlarni topish va Excel'dan 6 slaydli hisobot.

⚠️ Notanish odamdan kelgan faylda Claude'ga yashirin buyruq bo'lishi mumkin. Faqat ishonchli hujjatlar bilan ishlang va har tahrirni o'qib chiqing.

Qaysi biri ko'p vaqtingizni oladi: Word, Excel, PowerPoint yoki Outlook? 👇

#Claude #Anthropic #AIyangiliklar #Office""",

"101_biznes-avtopilot": """⚙️ Biznesingizning 5 ta ishini Claude o'zi bajarsin

Kod kerak emas. Claude'da "rejali vazifa" bor: topshiriqni bir marta yozasiz, u belgilangan vaqtda o'zi ishlaydi — kompyuter o'chiq bo'lsa ham.

Tayyor promptlar ichida:
1️⃣ Dushanba 08:00 — savdo hisoboti
2️⃣ Har ish kuni — pochtani saralash va javob qoralamasi
3️⃣ Qarzdorlarga muloyim eslatma
4️⃣ Haftalik kontent g'oyalari
5️⃣ Ombor qoldig'i nazorati

📍 Yo'li: Scheduled → New task → Create with Claude (pullik tariflarda)

🛡 Ishonch 3 bosqichda quriladi: avval solishtirasiz, keyin tasdiqlaysiz, so'ng faqat xavfsiz ishlarni o'ziga qo'yasiz. Pul o'tkazish va shartnoma imzolash har doim odamda qoladi.

🧮 Misol: 120 daqiqalik hisobot + 15 daqiqa tekshirish, oyiga 4 marta = 7 soat tejaladi.

Beshalasini birdan yoqmang — bugun bittasidan boshlang.

💬 Qaysi ish eng ko'p vaqtingizni oladi? Izohda yozing, promptini birga tuzamiz 👇

#Biznes #Avtomatlashtirish #Claude #Qollanma""",

"102_claude-username": """🏷 Claude'da o'z @nomingizni band qiling

15-dekabrdan Max tarifida ham ochiq profil bor (beta): claude.ai/u/sizning-nomingiz. Claude'da yasagan sahifa, kalkulyator va vositalaringiz bitta havolada — portfolio kabi.

⚙️ Ochish: chap pastda ismingiz → Create Claude profile

✅ 2–30 belgi: kichik lotin harflari, raqam va chiziqcha
✅ 100 tagacha ish, 3 tasini tepaga qadash mumkin
❗ Nomni o'zingiz almashtira olmaysiz — imlosini oldindan tekshiring

🔓 Muhim: profilga qo'shilgan ish profil yopiq bo'lsa ham hammaga ochiladi. Mijoz ismi, telefon va narxlarni oldin olib tashlang.

👥 Hozircha faqat Max va Ultra, kompyuterda. Free, Pro va Team'da yo'q, nomni oldindan band qilib bo'lmaydi.

💡 Maslahat: Instagram va Telegram'dagi nomingizni oling. Vitrina uchun 3 ta ish g'oyasini beradigan prompt — karuselda.

Siz qanday nom olardingiz? 👇

#Claude #Anthropic #AIyangiliklar #Portfolio""",

"103_kichik-biznes-plagini": """🧰 Kichik biznes uchun 43 ta tayyor ish jarayoni — Claude ichida

"Small Business" plagini: promptni noldan yozmaysiz, buyruqni tanlaysiz.

Eng foydalilari:
• /monday-brief — pul, savdo, kechikkan to'lovlar
• /speed-to-lead — yangi so'rovga tez javob
• /proposal-builder — tijoriy taklif
• /marketing-monday — haftalik marketing
• /reactivate — eski mijozlarni qaytarish
• /close-month — oy yakuni

⚙️ O'rnatish: Customize → Plugins → Discover → Small Business → Add (barcha pullik tariflarda)

🇺🇿 O'zbekiston uchun halol tahlil: QuickBooks, Gusto va /tax-prep AQSh tizimiga mo'ljallangan. Google Workspace, Canva va Excel yuklash esa bemalol yaraydi. 1C'dan Excel'ga eksport qilib bering.

🛡 Yuborish, joylash va to'lovdan oldin Claude sizdan tasdiq so'raydi.

Boshlash uchun bitta Excel fayl va /monday-brief yetarli — tayyor prompt karuselda.

Qaysi buyruqni birinchi sinaysiz? 👇

#Biznes #Claude #Integratsiya #Avtomatlashtirish""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items(): print(k, len(v.encode('utf-16-le'))//2)
    json.dump(CAPTIONS, open('captions14.json','w'), ensure_ascii=False, indent=1)
