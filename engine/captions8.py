import json, sys
CAPTIONS = {
"71_claude-vidjetlar": """📱 Claude endi telefoningizga vidjet yasaydi

14-dekabr: Claude iPhone va Android asosiy ekrani uchun shaxsiy vidjetlar yasashni o'rgandi (beta). Nima ko'rishni xohlasangiz — matn bilan yozasiz, Claude yasab beradi.

✅ Nima qila oladi:
• Ulangan bitta ilovadan ma'lumot oladi (masalan, kalendar)
• Ilova yopiq bo'lsa ham o'zi yangilanadi (odatda 15–60 daqiqada)
• "Rangini o'zgartir" desangiz — qayta yasaydi
• Android'da: aylantirish, vidjetga yozish, fon rasmiga moslash

👤 Kimga: Pro, Max, Ultra. iOS 26.4+ yoki Android 12+, Claude ilovasining oxirgi versiyasi.

⚠️ Bilib qo'ying: vidjet so'rovlari tarif limitingizdan sarflanadi (ilova yopiq bo'lsa ham). Ilovani 7 kun ochmasangiz, yangilanish to'xtaydi. Hozircha ulashib bo'lmaydi.

💡 Kreator g'oyasi: keyingi postgacha qolgan vaqt + bugungi 3 vazifa. Tayyor prompt karuselda.

Qanday vidjet yasagan bo'lardingiz? Izohda yozing 👇

#Claude #AIyangiliklar #Vidjet #Anthropic""",

"72_claude-science-16dek": """🔬 Claude Science ilovasi ertaga — 16-dekabrda yopiladi

Alohida Claude Science desktop ilovasiga kirish 16-dekabr tugaydi (Enterprise — 8-yanvar 2027). Claude Science yo'qolmaydi: endi u Claude ichida plagin (beta) — claude.ai/science.

📂 Muhim: loyiha, chat va fayllaringiz akkauntda emas, kompyuteringizdagi .claude-science papkasida. Uni o'chirmang!

➡️ 3 qadamda ko'chirish:
1. Ilovadan to'liq chiqing (oynani yopish yetmaydi)
2. O'sha kompyuterda claude.ai/move-claude-science ni oching
3. .claude-science ichidagi orgs papkasini tanlab, loyihalarni belgilang

✅ Ko'chadi: chatlar, saqlangan fayllar, loyiha ko'rsatmalari va xotirasi
❌ Ko'chmaydi: API kalitlar, Notebook kodi (oldin .ipynb qilib yuklab oling), 250 MB dan katta fayllar

💰 Narx o'zgarmaydi — Pro, Max, Ultra, Team va Enterprise tarifiga kiradi.

Ishni kirish tugagach ham qo'shish mumkin, lekin uzilishsiz davom etish uchun bugun ko'chiring.

Claude'ni tadqiqotda ishlatasizmi? 👇

#Claude #ClaudeScience #AIyangiliklar""",

"73_matn-tahriri": """✍️ Matningizni professional qiling: 6 ta tahrir prompti

Post, xat, maqola yoki ssenariy — Claude bilan 2 daqiqada toza, qisqa va ta'sirli.

🔑 Oltin qoida: matn kim uchun va nima uchun yozilganini ayting.

🔹 1. Faqat xatolar — uslubga tegmasdan, tuzatishlar ro'yxati bilan
🔹 2. Qisqartirish — 40% qisqa, "suv"siz, 2 variant
🔹 3. Ohang — rasmiy, do'stona va dadil versiyalar
🔹 4. Sarlavha va ilmoq — 7 sarlavha + 3 birinchi jumla
🔹 5. Muharrir ko'zi — 1–10 baho va 3 zaif joy
🔹 6. O'z uslubingiz — eski postlaringiz asosida tahrir

⚠️ Ehtiyot bo'ling:
• "Raqam, ism va sanalarni o'zgartirma" deb qo'shing
• O'zbekcha o'/g' harflarini oxirida tekshiring
• "O'zgarishlarni jadvalda ko'rsat" — farqni bir qarashda ko'rasiz

Tayyor promptlar karuselda — nusxalab ishlating.

📌 Saqlab qo'ying! Qaysi prompt sizga eng kerak? 👇

#Claude #Promptlar #Qollanma #Kopirayting""",

"74_stars-tolov-bot": """⭐ Telegram bot + Stars to'lov: Claude bilan 1 kechada

PDF, kurs yoki prompt to'plamini bot orqali avtomatik soting.

🔹 Nega Stars? Telegram qoidasiga ko'ra raqamli tovar va xizmatlar uchun to'lov faqat Telegram Stars'da (valyuta XTR). To'lov provayderi shart emas — provider_token bo'sh qoladi.

⚙️ Qanday ishlaydi:
1. Bot XTR'da hisob (invoice) yuboradi
2. pre_checkout_query'ga 10 soniya ichida javob beradi
3. successful_payment kelgandan keyingina tovarni beradi
4. Kerak bo'lsa — refundStarPayment bilan qaytaradi

📋 Majburiy: /terms (shartlar) va /paysupport (to'lov yordami).

🤖 Karuselda: Claude Code uchun tayyor prompt (aiogram 3 + SQLite) va kodning asosiy qismlari.

💡 Avval 1 ⭐ narx bilan o'zingiz sinab ko'ring, so'ng serverga joylang.

📌 Saqlab qo'ying! Botingizda nima sotgan bo'lardingiz? 👇

#Bot #TelegramBot #ClaudeCode #Startap""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items():
        print(k, len(v))
        assert len(v) <= 1000, k
    json.dump(CAPTIONS, open(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/captions8.json", "w"), ensure_ascii=False, indent=1)
