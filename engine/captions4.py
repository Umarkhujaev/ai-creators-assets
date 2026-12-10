import json
CAPTIONS = {
"31_claude-explore": """🆕 Claude'da Explore: tayyor ilovalar galereyasi

9-dekabrda Anthropic yangi sahifa ochdi. Unda odamlar Claude bilan yasagan artefaktlarni (mini-ilova, tracker, interaktiv sahifa) topib, o'z versiyangizni yasaysiz.

🔹 Kompaniya sahifasi — Team va Enterprise uchun, faqat hamkasblar ko'ra oladigan ishlar
🔹 Ommaviy sahifa — Anthropic tanlagan ishlar, hamma ko'ra oladi
🔹 Ulashish ixtiyoriy: e'lon qilishda "Show on Explore" belgisi
🔹 Holati: beta, veb va desktop

⚠️ Akkaunt ulashdan oldin artefakt qaysi ma'lumotga kirish so'rayotganini tekshiring.

Karuselda: qanday ishlaydi, nimadan ehtiyot bo'lish kerak va kreatorga nima beradi.

Qanday mini-ilova yasagan bo'lardingiz? Izohda yozing 👇

#Claude #Anthropic #AIyangiliklar""",

"32_kontent-reja-30kun": """📅 Claude bilan 30 kunlik kontent-reja — 1 soatda

"Bugun nima joylayman?" degan savolni bir marta hal qiling. Karuselda 5 ta ketma-ket prompt bor:

1️⃣ Brend pasporti — kimga, nima, qanday ohangda
2️⃣ Kontent ustunlari — 4 ta doimiy rubrika
3️⃣ 30 kunlik jadval — sana, format, sarlavha, ilmoq
4️⃣ Har post uchun brif va matn
5️⃣ Haftalik tahlil — raqamlarga qarab rejani yangilash

💡 Asosiy qoida: 30 ta postni bitta promptda yozdirmang. Avval reja, keyin har kun alohida.

📌 Saqlab qo'ying va izohda sohangizni yozing — rubrika g'oyasini beramiz!

#SMM #Kontent #Claude #Foydali""",

"33_design-14-dekabr": """⏳ 14-dekabrda eski Claude Design sayti yopiladi

Claude Design endi Claude ichida — barcha tariflarda artefakt turi sifatida. Alohida manzil claude.ai/design esa 14-dekabrda yopiladi.

Nima qilish kerak:
✅ Loyihani ochib "Move to Claude" ni bosing (faqat loyiha egasi)
✅ Tugma hali chiqmagan bo'lsa — loyihani ZIP qilib yuklab oling
✅ Kerakli promptlar va izohlarni alohida saqlang

⚠️ Ko'chirishni qaytarib bo'lmaydi. Chatlar va izohlar ko'chmaydi.

Karuselda: qadamma-qadam qo'llanma va Design'ni Claude ichida sinash uchun tayyor prompt.

📌 Design'dan foydalanadigan do'stingizga yuboring!

#ClaudeDesign #Claude #AIyangiliklar""",

"34_youtube-paket": """🎬 Bitta videodan to'liq YouTube paketi

Video tayyor, lekin sarlavha, tavsif va taymkodlarga yana bir soat ketadimi? Claude bilan 10 daqiqada:

1️⃣ Transkript (SRT) oling
2️⃣ 10 ta sarlavha varianti
3️⃣ Qidiruvga mos tavsif
4️⃣ Taymkodlar — YouTube boblari
5️⃣ Shorts uchun 3 ta kuchli lahza

💡 Boblar ishlashi uchun: birinchi taymkod 00:00, kamida 3 ta, har bob kamida 10 soniya.

Karuselda har bosqich uchun tayyor prompt bor.

📌 Saqlab qo'ying! Qaysi bosqich sizga ko'p vaqt oladi? Izohda yozing 👇

#YouTube #Montaj #Claude #Kreator""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items():
        print(k, len(v))
    json.dump(CAPTIONS, open("/tmp/claude-0/-home-claude-ai-creators-assets/33a4dcaa-8d4f-5707-ab30-bd2cacd615ac/scratchpad/b4/captions.json", "w"), ensure_ascii=False)
