import json, sys
CAPTIONS = {
"51_xavf-hisoboti": """⚠️ Anthropic o'z AI xavfi bahosini oshirdi

10-dekabrda Anthropic avgustdagi xavf hisobotiga 2 ta yangilanish chiqardi:

🔹 Nomuvofiqlik (misalignment) xavfi: "juda past" deyishga endi dalil yetmaydi — baho "past"
🔹 AI tadqiqotni avtomatlashtirish xavfi: "past" → "noaniq"

Sabab — ichki Model 7: u Claude Fable 5.2'dan ancha kuchli va moslik sinovlarida yaxshiroq natija ko'rsatgan, lekin kuchliroq modelni oldindan baholash qiyinroq. Baho biror hodisa sababli o'zgarmagan.

🛡 Choralar:
• Keyingi eng kuchli modelni o'qitish kamida 6 haftaga surildi
• Yangi model AI tadqiqotida ishlatilishidan oldin 14 kun kutiladi

💡 Bizga nima? Gap ichki model haqida — hozirgi Claude bilan ishlash o'zgarmaydi. Yangi model biroz kechroq chiqishi mumkin.

Karuselda: nima o'zgardi, nega va Anthropic nima qilyapti.

AI rivoji sekinlashishi kerakmi? Izohda fikringizni yozing 👇

#Anthropic #Claude #AIxavfsizlik #AIyangiliklar""",

"52_dispatch-yopildi": """📦 Dispatch yopildi — ma'lumotlaringizni saqlab qoling

11-dekabrda Anthropic Cowork'dagi Dispatch fon agentini xizmatdan chiqardi. O'chirish har akkauntga navbat bilan, 7 kun oldin ogohlantirish chiqadi.

💾 Qanday saqlash:
Claude Desktop → Settings → Desktop app → Dispatch kartasi
• Copy to project — Pro, Max, Ultra
• Download files (ZIP) — barcha tariflar (HIPAA tashkilotlaridan tashqari)

⏳ Saqlash tugmalari ogohlantirishdan keyin kamida 30 kun ishlaydi.

🔁 Muqobillar: Projects (beta), Cowork bulutda, Claude Code Remote Control. Kompyuterdagi rejali vazifalar to'xtaydi — ularni qayta yarating.

📌 Eslatma: ertaga, 14-dekabrda eski claude.ai/design manzili yopiladi — Claude Design endi Claude ichida.

Karuselda: qadamma-qadam saqlash, tariflar va nima bilan almashtirish.

Dispatch'dan qaysi ish uchun foydalanardingiz? Izohda yozing 👇

#Claude #Dispatch #AIyangiliklar #Cowork""",

"53_til-organish": """🇬🇧 Claude — shaxsiy ingliz tili ustozingiz

Kurs uchun pul to'lashdan oldin sinab ko'ring: to'g'ri prompt bilan Claude sabrli ustozga aylanadi.

Karuselda 6 ta tayyor prompt:
1️⃣ Darajani aniqlash (A1–C2)
2️⃣ Suhbat sherigi — rolli o'yin
3️⃣ Xatolar ustida ishlash — jadval va mashqlar
4️⃣ So'z yodlash — kartochka o'yini
5️⃣ IELTS Writing — taxminiy ball va maslahat
6️⃣ Kundalik 15 daqiqalik dars

💡 Oltin qoida: rol, daraja va format bering. "Ingliz tilini o'rgat" emas, "Sen sabrli ustozsan, darajam A2, har javobimdan keyin 1 ta xatoni o'zbekcha tushuntir".

🎙 Telefonda ovozli rejimda gapirsangiz — talaffuz ham mashq bo'ladi. Hammasini bitta Project ichida qiling — Claude oldingi darslarni eslaydi.

📌 Saqlab qo'ying! Qaysi tilni o'rganmoqchisiz? Izohda yozing 👇

#Claude #InglizTili #Qollanma #Prompt""",

"54_tijoriy-taklif": """💼 Mijoz "ha" deydigan tijoriy taklif — Claude bilan

Ko'p taklif "Kompaniyamiz 2018-yildan beri..." bilan boshlanadi. Mijozni esa o'z muammosi qiziqtiradi.

✅ Ishlaydigan tuzilish:
1. Muammo — mijozning o'z so'zlari bilan
2. Yechim va natija — raqam bilan
3. 3 ta paket — "qilamizmi?" emas, "qaysi biri?"
4. Muddat va keyingi qadam

Karuselda 4 ta tayyor prompt:
🔹 Suhbat yozuvidan taklifgacha
🔹 Start / Biznes / Premium paketlari
🔹 5 ta e'tirozga javob
🔹 Bosimsiz kuzatuv xati

📄 Matn tayyor bo'lgach, Claude'dan hujjat qilib berishni so'rang — PDF yoki Word sifatida yuklab olasiz.

⚠️ Narx, muddat va va'dalarni yuborishdan oldin o'zingiz tekshiring.

📌 Saqlab qo'ying! Qaysi xizmatingizga taklif kerak? Izohda yozing 👇

#Startap #Biznes #Claude #Sotuv""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items():
        print(k, len(v))
        assert len(v) <= 1000, k
    json.dump(CAPTIONS, open(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/captions6.json", "w"), ensure_ascii=False, indent=1)
