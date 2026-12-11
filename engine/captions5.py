import json, sys
CAPTIONS = {
"41_claude-duet": """🆕 Claude Duet endi ochiq — kutish ro'yxatisiz

10-dekabrda Anthropic Claude Duet'ni tadqiqot rejimidan chiqardi. Bu alohida ilova: pochta va kalendarni kun bo'yi kuzatadi, so'ramasangiz ham ishni boshlaydi va siz yo'qligingizda ham davom etadi.

🔹 Har kuni ertalab brif: ustuvor ishlar va uchrashuvlarga tayyorgarlik
🔹 Uchrashuv vaqti, slaydlar, xat qoralamalari
🔹 Ruxsat so'rashi uchdan bir qismga kamaydi, doimiy qoidalar qo'shildi
🔹 Tariflar: Pro, Max, Ultra, Team
🔹 iOS, Android, Mac va veb (claude.ai/duet)

⚠️ To'lov va o'chirish — faqat sizning ruxsatingiz bilan. Limit Claude va Claude Code bilan umumiy.

Karuselda: Duet qanday ishlaydi, kimga ochiq va birinchi topshiriq uchun tayyor prompt.

Duet'ga birinchi qaysi ishni berardingiz? Izohda yozing 👇

#Claude #ClaudeDuet #AIyangiliklar""",

"42_excel-promptlar": """📊 Excel formulasini yodlamang — Claude'ga so'zda ayting

SUMIF, XLOOKUP, IFERROR... Hammasini eslab qolish shart emas. Nima kerakligini aniq yozsangiz, Claude formulani yozib, tushuntirib beradi.

Karuselda 5 ta tayyor prompt:
1️⃣ Hisoblash — har mijozning jami summasi
2️⃣ Boshqa varaqdan qidirish (XLOOKUP / VLOOKUP)
3️⃣ Telefon raqamlarini bir xil ko'rinishga keltirish
4️⃣ #N/A xatosini tuzatish
5️⃣ Faylni yuklab, sotuvni tahlil qilish

💡 Oltin qoida: Claude jadvalingizni ko'rmaydi — ustunlar nomi va qatorlarni aniq yozing.

⚠️ Formulani avval nusxada sinang.

📌 Saqlab qo'ying! Excel'da qaysi ish ko'p vaqtingizni oladi? Izohda yozing 👇

#Excel #Claude #Foydali #Prompt""",

"43_mitti-sayyora": """🔭 Claude 5 soatda mitti sayyora nomzodini topdi

Toronto universiteti doktoranti Claude Fable 5.2'ga "Planet 9 ni top" deb yozdi. Claude NASA'ning ochiq TESS arxivini oldi, kadrlarni minglab yo'l bo'ylab siljitib ustma-ust qo'yadigan kod yozdi va xira nuqtani topdi.

🪐 Diametri ~700–900 km (Plutonning uchdan biricha)
🪐 Eng uzoq nuqtasi Plutonnikidan deyarli 2 baravar uzoq
🪐 MIT jamoasi ham xuddi shu obyektni mustaqil topgan — ikki jamoa birga orbitani 4 baravar aniqroq hisobladi

⚠️ Bu hali nomzod: rasmiy belgilanmagan, yangi kuzatuv yo'q. Va bu — Planet 9 emas.

Saboq: katta maqsad + ochiq ma'lumot + mutaxassis tekshiruvi.

Claude bilan qaysi ochiq ma'lumotni o'rganardingiz? Izohda yozing 👇

#Claude #Fanda #Qiziqarli""",

"44_landing-sinov": """🚀 G'oyani 1 kunda sinang: landing sahifa Claude bilan

Ko'p startaplar oylab mahsulot yasaydi, keyin mijoz yo'qligini bilib qoladi. Avval talabni tekshiring:

1️⃣ Taklif — sarlavha, 3 ta foyda va narx (3 variant)
2️⃣ Sahifa — Claude artefakt sifatida yasaydi, havola bilan ulashasiz
3️⃣ Yozilish — tugma Telegram yoki Google Forms'ga olib boradi
4️⃣ Trafik — 3 xil e'lon matni
5️⃣ O'lchash — mezonni oldindan qo'ying (masalan, 100 ko'rishdan 10 yozilish)

⚠️ Halol bo'ling: mahsulot hali tayyorlanayotganini ochiq yozing, oldindan pul olmang.

Karuselda har bosqich uchun tayyor prompt bor.

📌 Izohda g'oyangizni 1 gapda yozing — sarlavha taklif qilamiz!

#Startap #Biznes #Claude #Landing""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items(): print(k, len(v))
    json.dump(CAPTIONS, open(sys.argv[1], "w"), ensure_ascii=False)
