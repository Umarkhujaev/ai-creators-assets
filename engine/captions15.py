import json
C = {
"102_dekabr-yakuni": """🗞 Claude’da dekabr: 6 ta muhim o‘zgarish

Bayramda o‘tkazib yuborgan bo‘lsangiz — hammasi bitta karuselda:
• Opus 5.6 va Sonnet 5.6 (21-dek) — narx o‘sha, bepul tarifda standart model Sonnet 5.6
• Claude 3D Builds — so‘z bilan tasvirlaysiz, 3D model tayyor
• Loyihalar bir-biriga yozadi (beta)
• Sheets va Whiteboards — hamma tariflarda, bepulida ham
• Claude Code’ga ovozli topshiriq
• ⚠️ Claude Desktop’ni yangilang: 20.3155.2 yoki yangiroq

👉 Varaqlang, saqlab qo‘ying. Qaysi biri eng foydali? Izohda yozing.""",
"103_skill-yaratish": """🧩 Claude’ga o‘z ishingizni o‘rgating: skill yaratish

Har chatda bir xil narsani qayta tushuntiryapsizmi? Skill bir marta yoziladi — Claude kerak bo‘lganda o‘zi eslaydi.

Ichida:
• Skill nima va nima beradi
• Tayyor SKILL.md namunasi (tijorat taklifi)
• Qadoqlash va yuklash: Customize → Skills → Add
• Skillni Claude’ning o‘ziga yozdirish prompti
• Begona skillar bilan xavfsizlik

💾 Saqlab qo‘ying. Izohda yozing: qaysi ishingiz uchun skill kerak?""",
"104_reels-7-qoida": """🎬 Reels’ni oxirigacha ko‘rdiradigan 7 ta montaj qoidasi

Tomoshabin birinchi soniyalardayoq qoladimi-yo‘qmi, qaror qiladi. Montajdagi asosiy qoidalar:
• 0–3 soniyada ilmoq
• Har 1–2,5 soniyada yangi vizual
• So‘zma-so‘z subtitr
• Pauza va takrorlarni kesish
• To‘g‘ri joyda ovoz effekti
• Musiqa nutqdan 18–22 dB past
• Yakuniy ovoz −14 LUFS (tayyor FFmpeg buyrug‘i ichida)

+ Claude bilan montaj rejasini tuzish prompti.

💾 Saqlab qo‘ying va montaj qiladigan do‘stingizga yuboring.""",
"105_yanvar-tizim-oyi": """🗂 Yanvar — tizim oyi: 4 haftada biznesni tartibga soling

Yil boshida bir marta tartib o‘rnatsangiz, qolgan 11 oy biznes sizsiz ham yuradi.

Ichida:
• 1-hafta: jarayon xaritasi
• 2-hafta: 3 ta SOP
• 3-hafta: 5 ta asosiy raqam
• 4-hafta: bitta avtomatlashtirish
• Har bosqich uchun tayyor Claude prompti

💾 Saqlab qo‘ying va jamoangizga yuboring.
Tizimni biznesingizga moslab birga quramiz: @segment_mijozlar""",
"106_startap-goyalar-2027": """🚀 2027 uchun 6 ta AI-startap g‘oyasi

Katta investitsiyasiz boshlasa bo‘ladigan, O‘zbekiston bozori uchun g‘oyalar:
1. Klinika uchun Telegram-administrator
2. Vakansiya va tender kuzatuvchisi
3. Kichik do‘konlar uchun SMM
4. Shartnoma tekshiruvchi
5. Repetitor-bot
6. Biznes hisobot agenti

+ G‘oyani 7 kunda sinash rejasi va tekshirish prompti.

👇 Qaysi g‘oya sizniki? Izohda raqamini yozing — eng ko‘p tanlangani bo‘yicha batafsil qo‘llanma chiqaramiz.""",
"107_claude-maxfiylik": """🔐 Claude va maxfiylik: 5 daqiqalik tekshiruv

Dekabr oxirida Anthropic ikkita maxfiylik xatosini tan oldi: Claude Desktop’dagi qurilma ma’lumotlarini yig‘gan test (15–27-dek) va chat sarlavhalarining tashqi xizmatga ketishi. To‘liq suhbatlar ketmagan, Anthropic ma’lumotni o‘chiryapti.

Siz nima qilasiz:
• Claude Desktop’ni 20.3155.2 yoki yangiroqqa yangilang
• Model o‘qitish sozlamasini tekshiring
• Maxfiy savollarni inkognito chatda bering
• Chat sarlavhasida mijoz ma’lumoti qolmasin
• Keraksiz ulanishlarni o‘chiring

💾 Saqlab qo‘ying va jamoangizga yuboring.""",
"108_loyihalar-xabar": """🔗 Claude loyihalari endi bir-biriga yozadi

22-dekabrdan beta (Pro, Max, Ultra): har bo‘lim o‘z loyihasida ishlaydi, loyihalar esa o‘zaro ma’lumot almashadi.

Ichida:
• Bu biznesga nima beradi
• 3 ssenariy: Sotuv → Moliya, SMM → Mijozlar xizmati, Rahbar hisoboti
• Rahbar loyihasi uchun tayyor prompt
• Ruxsatlar bilan xavfsizlik

Har loyiha uchun tayyor ko‘rsatma — kanaldagi «6 ta AI xodim» PDF’ida.

💬 Qaysi bo‘limingizga AI xodim kerak? Izohda yozing.""",
}
for k,v in C.items(): print(k, len(v))
json.dump(C, open("captions15.json","w"), ensure_ascii=False, indent=1)
