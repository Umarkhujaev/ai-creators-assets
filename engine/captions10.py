import json, sys
CAPTIONS = {
"86_hafta-dayjest": """🗞 Claude'da bu hafta: 6 ta yangilanish (10–15-dekabr)

1️⃣ Chatlarni loyihaga ko'chirish — o'z chatlaringizni shaxsiy loyihalarga yig'ing (Pro, Max, Ultra, beta)
2️⃣ VS Code: "why did my build fail?" — Claude Code terminal natijasini o'zi ko'radi, xatoni nusxalash shart emas
3️⃣ Claude Code: /workflows → p bilan to'xtagan ishni davom ettirish, ctrl+x y/o bilan bloklangan amalga ruxsat, /eval-builder (beta), uy papkasini rm qilishdan himoya
4️⃣ Auto router (Enterprise, beta) — birinchi xabarga qarab Haiku, Sonnet yoki Opus 5.5 ni tanlaydi, qo'shimcha to'lovsiz
5️⃣ Plugins API va Organization Home — Enterprise adminlar uchun
6️⃣ Claude Tag Slack'da — Team va Enterprise uchun betadan chiqdi

💡 Bugun qilsa bo'ladigani: tarqoq chatlarni loyihalarga yig'ing — kontekst bir joyda turadi. Dasturchilar: Claude Code'ni yangilab, /changelog ni oching.

Qaysi yangilanish sizga kerak? Izohda yozing 👇

#Claude #Anthropic #AIyangiliklar #ClaudeCode""",

"87_instagram-caption": """✍️ Instagram caption: Claude uchun 6 ta tayyor prompt

Bir haftalik captionlarni 15 daqiqada tayyorlang — lekin o'z ovozingizda.

1️⃣ Brend ovozi — oxirgi 5 ta captioningizdan "ovoz qo'llanmasi" yasating
2️⃣ Ilmoq — birinchi qator uchun 10 variant: savol, raqam, fakt, xato
3️⃣ PAS tuzilmasi — Muammo → Kuchaytirish → Yechim, 120–180 so'z
4️⃣ Karusel uchun — slaydlarni takrorlamaydigan, varaqlashga undaydigan caption
5️⃣ Izoh yig'adigan CTA — A yoki B, bir so'zli javob, tajriba so'rash
6️⃣ Heshteg va alt matn — 3–5 ta aniq heshteg + har rasmga bir gaplik tavsif

📌 Maslahat: ovoz qo'llanmasini Claude Project ko'rsatmasiga saqlang — har safar qayta tushuntirmaysiz.

⚠️ Qoralama — Claude'dan, ovoz — sizdan. Shaxsiy hikoya qo'shing, raqam va narxlarni o'zingiz tekshiring.

To'liq promptlar karuselda — saqlab qo'ying 🔖
Qaysi promptni birinchi sinaysiz? 👇

#Instagram #SMM #Claude #Qollanma""",
}
if __name__ == "__main__":
    for k, v in CAPTIONS.items():
        print(k, len(v))
        assert len(v) <= 1000, k
    json.dump(CAPTIONS, open(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/captions10.json", "w"), ensure_ascii=False, indent=1)
