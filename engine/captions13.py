import json, sys
CAPTIONS = {
"96_quick-write-ovoz": """🎙 Endi yozmang — gapiring: matnni Claude teradi

17-dekabrdan beta: "Quick write". Telegram, pochta yoki brauzerda kursorni qo'yasiz, tugmani bosib turib gapirasiz — matn o'sha joyda paydo bo'ladi.

🇺🇿 Eng yaxshi xabar: Claude diktovkasi endi 60 tilda, rasmiy ro'yxatda o'zbekcha ham bor (beta). Ovozli suhbat rejimida esa o'zbekcha hali yo'q.

💻 Mac, Windows, Linux (X11)
👥 Free, Pro, Max, Ultra

⚙️ Yoqish: Settings → Desktop app → Quick write → Dictate anywhere

⌨️ Windows'da:
• O'ng Ctrl — diktovka
• O'ng Ctrl + O'ng Shift — Claude'ga topshiriq
• O'ng Alt — yozma topshiriq
(Mac tugmalari karuselda)

⏱ Bitta yozuv 2 daqiqagacha. Tozalangan diktovka tarif limitidan sarflanadi.
🔒 Audio saqlanmaydi, tozalangan matn saqlanadi — o'chirish yo'li ham karuselda.

Sinab ko'ring: o'zbekchani qanchalik to'g'ri tushundi? 👇

#Claude #Anthropic #AIyangiliklar #Diktovka""",

"97_podkast-montaj": """🎧 1 soatlik podkastni Claude + FFmpeg bilan montaj qiling

4 ta buyruq — tayyor epizod:

1️⃣ Shovqinni tozalash — highpass + afftdn
2️⃣ Ortiqcha joylarni kesish — Claude transkriptdan ro'yxat tuzadi, siz tasdiqlaysiz, FFmpeg kesadi
3️⃣ Uzun jimliklarni qisqartirish — silenceremove
4️⃣ Ovoz balandligi — loudnorm, −16 LUFS (Apple Podcasts tavsiyasi)

🤖 Ichida 3 prompt: nimani kesish, buyruqni tuzish va butun papka uchun bitta skript.

⚠️ Bu usul faqat ovoz uchun. Video podkastda shu ro'yxat bo'yicha montaj dasturida kesing, aks holda ovoz va tasvir mos kelmay qoladi.

💡 Har bir kesikni o'zingiz eshitib tasdiqlang va asl faylni o'chirmang.

Saqlab qo'ying — keyingi epizodda kerak bo'ladi. Podkastda sizni eng ko'p nima bezovta qiladi? 👇

#Montaj #Podkast #FFmpeg #Claude""",

"98_claude-conjectures": """🧬 Claude 270 ta ilmiy taxmin topdi — hammaga ochiq

17-dekabr: Anthropic "Claude Conjectures" katalogini ochdi. Minglab Claude agenti taxminan ikki oy ochiq DNK va oqsil bazalarini o'rgangan.

🦈 Akulalarning hid retseptorlari e'tibordan chetda qolgan oiladan bo'lishi mumkin
🐦 Kolibrilar CD8 T-hujayralarini yo'qotgan bo'lishi mumkin
🐭 Ba'zi qo'shoyoqlarda bitta T-hujayra turi yo'q bo'lishi mumkin

📊 18-dekabr holati: 4 tasi tajribada dastlabki tasdiq olgan (Anthropic'ning o'zi tekshirgan), 18 tasi tekshirilmoqda, 248 tasi hali kutmoqda. Ya'ni bu — taxminlar, kashfiyot emas.

💰 Jami $100 mln gacha grant: har loyihaga $120 000 + $100 000 Claude krediti. Universitet va notijorat tashkilot olimlari uchun.

🔗 conjectures.claude.com

Karuselda shu usulni o'z g'oyalaringizga qo'llash prompti ham bor.

AI bilan qaysi sohada kashfiyot kutyapsiz? 👇

#Claude #Anthropic #Ilmfan #Qiziqarli""",

"99_yangi-yil-savdosi": """🎄 Yangi yilgacha 11 kun: savdo uchun 6 prompt

Hali kech emas — bugun kechqurun Claude bilan tayyorlab, ertaga birinchi postni chiqaring:

1️⃣ Bayram taklifi — 3 variant va har birida qoladigan foyda
2️⃣ 11 kunlik reja — post va stories
3️⃣ Eski mijozlarga 3 ta samimiy xabar
4️⃣ "Kimga nima sovg'a qilish" karuseli
5️⃣ Bayram oldi 10 ta savolga tayyor javob
6️⃣ Yanvar ko'prigi — ikkinchi xarid uchun reja

⚠️ Avval hisob, keyin e'lon: katta chegirma zarar keltirishi mumkin. Narx va foyda foizini Claude'ga o'zingiz bering va natijani tekshiring.

🤝 Soxta "eski narx" yozmang — ishonch bir aksiyadan qimmatroq.

Saqlab qo'ying va biznesi bor do'stingizga yuboring. Siz nima sotasiz? Izohda yozing 👇

#Biznes #YangiYil #Claude #Promptlar""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items():
        print(k, len(v), len(v.encode('utf-16-le'))//2)
        assert len(v.encode('utf-16-le'))//2 <= 1000, k
    json.dump(CAPTIONS, open(sys.argv[1] if len(sys.argv) > 1 else "captions13.json", "w"), ensure_ascii=False, indent=1)
