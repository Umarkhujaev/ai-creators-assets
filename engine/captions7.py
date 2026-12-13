import json, sys
CAPTIONS = {
"61_amodei-yil-odami": """🏆 Dario Amodei — TIME'ning 2026-yil odami

10-dekabrda TIME jurnali Anthropic bosh direktorini "2026-yil odami" deb e'lon qildi. Bosh muharrir uni "bu shiddatli davrning muallifi" deb atadi: AI'ni yaratib, bir paytda poygada o'zini "hakam" qilib qo'ygan rahbar.

📺 13-dekabr — CBS 60 Minutes'da katta intervyu (muxbir Ross Douthat):
• AI juda xavfli bo'lishidan oldin kim to'xtatadi?
• Jamiyat AI'ga qancha kuch berishi kerak?
• Razvedka, mudofaa va AI poygasi

💬 Eng qiziq gap: Amodei kompaniya qarorlari bo'yicha Claude'dan maslahat so'raydi — "u deyarli har doim afzallik va kamchiliklar ro'yxatini beradi". Ya'ni Claude qaror bermaydi, qarorni aniqroq ko'rishga yordam beradi.

Karuselda: Amodei kim, intervyu mavzulari va bizga nima.

⏰ Bugun 20:00 da — Claude bilan to'g'ri qaror qabul qilish: 5 ta prompt.

AI rivojini kim nazorat qilishi kerak? Izohda yozing 👇

#Anthropic #Claude #AIyangiliklar #TIME""",

"62_qaror-qabul-qilish": """🧭 Claude bilan to'g'ri qaror qabul qilish: 5 ta prompt

Dario Amodei Claude'dan javob emas, variantlar tahlilini so'raydi. Siz ham shunday qiling: "nima qilay?" emas — "qanday o'ylay?"

🔹 1. Avval savol bersin — maslahatdan oldin 5 ta aniqlashtiruvchi savol
🔹 2. Vaznli jadval — mezonlar, sizning vazningiz, umumiy ball
🔹 3. Pre-mortem — "1 yildan keyin bu qaror muvaffaqiyatsiz bo'ldi. Nega?"
🔹 4. Raqib advokat — siz tanlamagan variantni eng kuchli dalillar bilan himoya qilsin
🔹 5. 10·10·10 — 10 daqiqa, 10 oy va 10 yildan keyingi oqibat

⚠️ Ehtiyot bo'ling:
• "Meni maqtama, kamchiliklarni ochiq ayt" deb qo'shing
• Narx va raqamlarni o'zingiz tekshiring
• Sog'liq, huquq va katta pul qarorlarida — mutaxassis bilan

Tayyor promptlar karuselda — nusxalab ishlating.

📌 Saqlab qo'ying! Hozir qanday qaror oldida turibsiz? Izohda yozing 👇

#Claude #Prompt #Foydali #Qaror""",

"63_rezyume-cv": """📄 Ishga oladigan rezyume — Claude bilan bir kechada

Nega CV javobsiz qoladi? Hammaga bir xil rezyume, natija o'rniga vazifalar, kalit so'zlar yo'q va 3–4 sahifa.

✅ 5 ta tayyor prompt:
1️⃣ Vakansiyani o'qish — talablar, kalit so'zlar, yashirin talablar
2️⃣ Tajribani qayta yozish — "natija + raqam + qanday qildim"
3️⃣ Vakansiyaga moslash — 1 sahifa, o'zgarishlar ro'yxati bilan
4️⃣ Cover letter — 150 so'z, shablon iboralarsiz
5️⃣ Sinov intervyu — Claude HR rolida savol beradi va baholaydi

📎 Oxirida Claude'dan rezyumeni hujjat qilib berishni so'rang — Word yoki PDF sifatida yuklab olasiz.

⚠️ O'ylab topilgan yutuq yozmang va ortiqcha shaxsiy ma'lumot (pasport raqami va h.k.) kiritmang.

📌 Saqlab qo'ying! Qaysi lavozimga ariza topshiryapsiz? Izohda yozing 👇

#Rezyume #Ish #Claude #Qollanma""",

"64_reels-subtitr": """🎬 Reels'ga chiroyli subtitr: Claude + FFmpeg

Ovozsiz ko'rayotganlar ham videoni tushunishi uchun — bepul zanjir:

1️⃣ Transkript — Whisper (bepul, kompyuterda) yoki ElevenLabs Speech-to-Text
whisper video.mp4 --language uz --output_format srt

2️⃣ Tuzatish — Claude imlo, atama va o'/g' harflarini to'g'rilaydi, vaqtga tegmaydi

3️⃣ Reels formati — bloklar 1–2 qator, qatorda ≤32 belgi, 0,8–2 soniya

4️⃣ Yopishtirish — FFmpeg subtitles filtri: shrift, kontur va pastdan masofa (MarginV)

🎨 Uslub: qalin shrift + qora kontur, pastki tugmalar zonasidan yuqoriroq, har gapda 1 ta rangli kalit so'z.

💡 Buyruqni Claude'ga yozdiring: OS, video o'lchami va kerakli uslubni ayting. Xato chiqsa — xato matnini tashlang.

Promptlar va buyruqlar karuselda.

📌 Saqlab qo'ying! Qaysi dasturda montaj qilasiz? Izohda yozing 👇

#Montaj #Reels #Claude #FFmpeg""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items():
        print(k, len(v))
        assert len(v) <= 1000, k
    json.dump(CAPTIONS, open(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/captions7.json", "w"), ensure_ascii=False, indent=1)
