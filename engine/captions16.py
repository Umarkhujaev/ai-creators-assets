import json
C = {
"109_mini-app-dokon": """📱 Kod yozmasdan Telegram Mini App: do‘koningiz katalogi bir kechada

Mijoz ilova o‘rnatmaydi — botdagi tugmani bosadi va katalog Telegram ichida ochiladi.

Ichida:
• Mini App nima va biznesga nima beradi
• 4 qadam: prompt → Claude’da ko‘rish → bepul joylash → @BotFather’da ulash
• Promptning qisqa varianti
• Joylashdan oldin nimani tekshirish kerak

📎 To‘liq prompt — keyingi xabarda .txt faylda.

💾 Saqlab qo‘ying va do‘koni bor do‘stingizga yuboring.""",
"110_ovoz-firibgarlik": """🎭 «Rahbar ovozi» bilan pul so‘rashsa: AI ovoz firibgarligidan himoya

AI bir necha soniyalik yozuvdan ovozni nusxalay oladi. Firibgar rahbar yoki hamkor ovozida buxgalterga «tezda o‘tkazib yubor» deydi.

Ichida:
• Firibgarlikni qanday tanish mumkin
• 4 qoida: qayta qo‘ng‘iroq, maxfiy so‘z, ikki tasdiq, rekvizit faqat yozma
• To‘lov xavfsizligi SOP’ini Claude bilan yozish prompti

Bugun jamoa bilan kelishib oling — 10 daqiqa oladi. Oilangiz bilan ham maxfiy so‘z tanlang.

📤 Buxgalteringizga yuboring.""",
"111_ai-seriya-reklama": """🎬 Reklama emas, seriya: mahsulotingiz haqida 3 qismli AI-hikoya

Odamlar reklamani o‘tkazib yuboradi, hikoyani esa oxirigacha ko‘radi.

Ichida:
• Nega seriya reklamadan yaxshi ishlaydi
• 3 qism tuzilmasi: muammo → burilish → natija
• Montaj qoidalari: kadr uzunligi, bir xil qahramon, subtitr
• Ssenariy va kadr promptlarini Claude’ga yozdirish prompti

💬 Izohda mahsulotingizni yozing — qaysi qahramon mos kelishini maslahat beramiz.""",
"112_halol-baho-prompt": """🧐 AI sizni maqtayaptimi? Biznes g‘oyangizga halol baho olish uchun 5 prompt

AI ko‘pincha gapingizga qo‘shilib ketadi. Savolni boshqacha bersangiz, javob ham halolroq bo‘ladi.

Ichida:
• «Investor rad etdi» prompti
• Mijoz nigohi
• Raqamlarni so‘roq qilish
• Ball qo‘ydirish
• Har suhbatda ishlaydigan doimiy qoida

💾 Saqlab qo‘ying. Qaysi prompt eng ko‘p narsa ochib berdi? Izohda yozing.""",
}
for k,v in C.items(): print(k,len(v))
json.dump(C, open("captions16.json","w"), ensure_ascii=False, indent=1)
