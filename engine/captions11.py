import json, sys
CAPTIONS = {
"88_claude-code-ovoz": """🎙 Claude Code endi ovozda gaplashadi

15-dekabrdan Claude Code'da "Talk to Claude" — vazifani og'zaki aytasiz, Claude ovozda javob beradi va so'rovni sessiyaga uzatadi.

▶️ Qanday: sessiyada prompt oynasidagi to'lqin belgili Talk to Claude tugmasi → gapiring → End call
👥 Kimga: Pro, Max, Ultra, Team — ochiq beta
💻 Qayerda: Claude desktop ilovasi (Code bo'limi) va claude.ai/code. Terminal CLI, VS Code va mobilda hozircha yo'q

⚠️ Ruxsat so'rovlari va reja tasdig'i baribir ekranda — og'zaki "ha" ularni almashtirmaydi.

💡 /voice bilan farqi: /voice faqat diktovka qiladi, Talk to Claude esa jonli suhbat.

Shu kuni yana: SSH sessiyalar (GA), MCP events (beta), Salesforce (GA).

Ovozda kod yozdirib ko'rasizmi? 👇

#Claude #ClaudeCode #Anthropic #AIyangiliklar""",

"89_vite-xavfsizlik": """🚨 Vite xatosi Claude Code loginlarini o'g'irlamoqda

CVE-2026-140097 (CVSS 9.1). 12-dekabrdan hujumchilar --host yoki server.host bilan tarmoqqa ochilgan Vite dev-serverlariga orqa eshik joylamoqda.

🎯 Nishon: ~/.claude/.credentials.json, ~/.claude.json, Codex va Gemini CLI tokenlari, .env, ~/.aws, SSH kalitlar.

✅ 5 daqiqalik tekshiruv:
1️⃣ npx vite --version — tuzatilgan versiyalar: 6.4.6, 7.3.8, 8.1.7, 8.2.5, 8.3.7 (vite-plus 1.5.1)
2️⃣ Kerak bo'lmasa --host ni olib tashlang, server.host: 'localhost'
3️⃣ Shubha bo'lsa: serverni to'xtating, authorized_keys ni tekshiring, Claude Code'da /logout → /login, API kalit va .env sirlarini almashtiring

📌 Faqat localhost'da ishlagan server bu hujumga ochiq emas.

Dasturchi do'stingizga yuboring. Vite ishlatasizmi? 👇

#Xavfsizlik #ClaudeCode #Vite #Foydali""",

"90_43k-agent": """🤖 Anthropic ichida 43 000 agent — 5 300 xodimga

15-dekabr: Anthropic ikki hisobot chiqardi.

📊 "Scaling agents":
• oktyabrda bir vaqtda ~43 000 agent ishlagan (avgustda ~30 000)
• asosiy kodga qo'shilgan o'zgarishlarning 90%+ ini agentlar yozgan
• bir haftalik agent ishini o'qish uchun muhandisga 10+ hafta kerak (may)
Saboq: model sifati jamoa hajmi kabi muhim, nazorat esa eng tor joy.

📈 Economic Index "Undercurrents":
• AI'ga eng ko'p tayanadigan sohalarda unumdorlik o'sishi 6 punkt tezlashgan — mualliflar: bu qisman AI ta'siri
• ishsizlik va maoshdagi farq o'zgarmagan
• "AI unumdorligimni juda oshiradi": 73% → 84%
• maosh oshishini kutadi: xodimlar 49%, biznes egalari 78%

ℹ️ Raqamlar Anthropic'ning o'z ma'lumoti.

Sizda nechta "AI yordamchi" ishlaydi? 👇

#Anthropic #Claude #AIagentlar #AIyangiliklar""",

"91_narx-belgilash": """💰 Xizmatingizga narx qo'yish: Claude bilan 5 prompt

Narx — taxmin emas, strategiya. Bir kechada narx siyosatini tuzing:

1️⃣ Minimal narx — xarajat, soat va soliqdan pastki chegara
2️⃣ Raqobatchilar xaritasi — 5 ta raqobatchi jadvali va bozordagi bo'sh joy
3️⃣ Qiymatga asoslangan narx — mijoz qancha pul/vaqt tejaydi
4️⃣ 3 ta paket — Start, Standart, Premium (ko'pchilik o'rtadagini tanlaydi)
5️⃣ Narxni oshirish xati — doimiy mijozlarga hurmat bilan

❌ Keng tarqalgan xatolar: "arzon = ko'p mijoz", narxni bir marta qo'yib unutish, hammaga bir xil narx.

⚠️ Claude bozordagi aniq narxlarni bilmaydi — raqobatchilar narxini o'zingiz yig'ib bering. Yakuniy qaror — sizniki.

To'liq promptlar karuselda — saqlab qo'ying 🔖
Narx qo'yishda eng qiyini nima? 👇

#Startap #Biznes #Claude #Narx""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items():
        print(k, len(v))
    json.dump(CAPTIONS, open(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/captions11.json", "w"), ensure_ascii=False, indent=1)
