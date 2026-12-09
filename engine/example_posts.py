"""NAMUNA: 7 ta karusel (dekabr 2026). Yangi partiya uchun shu formatda batch.py yozing."""
import asyncio, json
from pathlib import Path
from playwright.async_api import async_playwright
from kit import *




POSTS = []

# ---------- 1. ElevenLabs'ni Claude'ga ulash ----------
POSTS.append(("11_elevenlabs-ulash", "INTEGRATSIYA", [
    cover("INTEGRATSIYA", "ElevenLabs’ni Claude’ga *2 daqiqada* ulang",
          "Claude matn yozadi — ElevenLabs ovoz beradi. Endi ikkalasi bitta chatda.",
          '<div style="display:flex;gap:10px;align-items:center;height:150px">' +
          "".join(f'<div style="width:22px;height:{h}px;border-radius:12px;background:var(--a);opacity:{o}"></div>'
                  for h, o in [(40, .4), (90, .6), (140, .9), (70, .5), (150, 1), (100, .7), (50, .45), (120, .85), (80, .6), (30, .35), (110, .8), (60, .5)]) + "</div>"),
    step("01", "Bu sizga *nima beradi?*", "Ulangandan keyin Claude’ning o‘zidan so‘raysiz:",
         bullets(["Post yoki ssenariyga *ovozli izoh* (voiceover)", "Reels uchun *ovoz effektlari*", "Tavsif bo‘yicha *yangi ovoz* yaratish (Voice Design)", "Audio’ni *matnga* o‘girish"])),
    step("02", "1-usul: *Connectors* orqali", "Eng oson yo‘l — ElevenLabs Claude’ning connector katalogida bor:",
         path("Settings", "Connectors", "ElevenLabs", "Connect") +
         '<p class="body" style="font-size:34px;margin-top:8px">Keyin ElevenLabs akkauntingiz bilan kirasiz va ruxsat berasiz. <em>API kalit kerak emas.</em></p>'),
    step("03", "2-usul: *Custom connector*", "Agar katalogda ko‘rinmasa — qo‘lda qo‘shing:",
         path("Customize", "Connectors", "+", "Add custom connector") +
         code("Nomi:  ElevenLabs\nURL:   https://api.elevenlabs.io/v1/mcp")),
    step("04", "Claude Code uchun", "Terminalda bitta buyruq, so‘ng sessiya ichida /mcp orqali kirish:",
         code("claude mcp add --transport http \\\n  elevenlabs https://api.elevenlabs.io/v1/mcp\n\n# sessiya ichida:\n/mcp")),
    warn("Eski usuldan foydalanmang", "Internetdagi ko‘p qo‘llanmalar API kalitni JSON faylga yozishni o‘rgatadi. U eski lokal server — endi ElevenLabs’ning rasmiy *hosted* serveri ishlatiladi.").join(
        ['<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px"><div class="num">05</div><h2>Muhim <em>ogohlantirish</em></h2>', '</div>']),
    prompt_slide("✓", "Sinab ko‘ring",
                 "Mana 30 soniyalik Reels ssenariyim: [matn]. Uni ElevenLabs’da tabiiy, energiyali erkak ovozida o‘qib ber va menga audio faylni ko‘rsat.",
                 "Claude ssenariyni tayyorlaydi va ElevenLabs orqali ovozlashtiradi."),
    cta("Ovozli kontent — *endi oson*", "Keyingi postda: ElevenLabs’dan bepul 10 000 kredit qanday olinadi va ularni qanday tejash mumkin.",
        ["Saqlab qo‘ying", "Montajchi do‘stingizga yuboring"]),
]))

# ---------- 2. Bepul 10 000 kredit ----------
POSTS.append(("12_elevenlabs-bepul-10000", "INTEGRATSIYA", [
    stat_cover("INTEGRATSIYA", "10 000", "ElevenLabs’dan *bepul* kredit oling",
               "Har oy, kartasiz. Va uni Claude’ga ulab, to‘g‘ridan-to‘g‘ri chatda ishlating."),
    step("01", "10 000 kredit — *bu qancha?*", "Matnni ovozga aylantirishda 1 belgi ≈ 1 kredit. Demak:",
         '<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">'
         '<div class="card"><div class="stat">~10</div><div class="lbl">daqiqa ovoz<br>har oy</div></div>'
         '<div class="card"><div class="stat">~20</div><div class="lbl">ta 30 soniyalik<br>Reels ovozi</div></div></div>'),
    step("02", "Ro‘yxatdan *o‘ting*", "",
         bullets(["*elevenlabs.io* saytiga kiring", "*Sign up* — Google yoki email orqali", "*Free* tarifini tanlang — karta so‘ralmaydi", "Kreditlar har oy avtomatik yangilanadi"], "✓")),
    step("03", "Claude’ga *ulang*", "Bepul akkaunt bilan ham ishlaydi:",
         path("Claude", "Settings", "Connectors", "ElevenLabs", "Connect") +
         '<p class="body" style="font-size:34px;margin-top:8px">ElevenLabs akkauntingiz bilan kiring — tamom. Endi Claude sizning 10 000 kreditingizdan foydalanadi.</p>'),
    tips("Kreditni *tejash* sirlari", [
        ("Avval matnni sayqallang", "Claude’da ssenariyni to‘liq tayyorlang. Ovozni faqat yakuniy matnga bering."),
        ("Qisqa sinov qiling", "Ovozni tanlashda 1–2 gapdan foydalaning, butun matndan emas."),
        ("Keraksiz so‘zlarni olib tashlang", "Har bir belgi — kredit. “Assalomu alaykum, hurmatli...” o‘rniga darhol mavzuga o‘ting."),
    ]),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:32px"><div class="num">05</div><h2>Bepul tarifning <em>cheklovlari</em></h2>' +
    exs("*Tijorat litsenziyasi yo‘q* — pullik loyihalarga ishlatib bo‘lmaydi") +
    exs("Nashr qilsangiz, *elevenlabs.io* yoki *11.ai* ni ko‘rsatish kerak") +
    exs("Ovozni klonlash bepul tarifda yo‘q") +
    exs("Ishlatilmagan kredit keyingi oyga *o‘tmaydi*") + "</div>",
    warn("Qachon pullik tarifga o‘tish kerak?", "Kontentdan pul ishlay boshlasangiz yoki kredit tez tugasa. Eng arzon pullik tarif tijorat litsenziyasini beradi.").join(
        ['<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px"><div class="num">06</div><h2>Keyingi <em>qadam</em></h2>', '</div>']),
    cta("Bugunoq *sinab ko‘ring*", "10 000 kredit — birinchi 20 ta Reels’ingizga yetadi.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi ovoz yoqdi?"]),
]))

# ---------- 3. Claude'da limitni tejash ----------
POSTS.append(("13_claude-limit-tejash", "FOYDALI", [
    cover("FOYDALI", "Claude limiti *tez tugayaptimi?*",
          "Muammo ko‘p ishlatishda emas — noto‘g‘ri ishlatishda. 8 ta usul bilan limitingizni ancha uzoqqa yetkazing.",
          '<div style="width:100%;max-width:640px"><div style="display:flex;justify-content:space-between;font-size:26px;color:#9C978F;font-weight:700;margin-bottom:14px"><span>USAGE</span><span>92%</span></div>'
          '<div style="height:26px;border-radius:14px;background:#22222B;overflow:hidden"><div style="width:92%;height:100%;background:linear-gradient(90deg,var(--a),#FF5A5A)"></div></div></div>'),
    step("01", "Limitni *nima* yeydi?", "Har bir xabar bir xil “narx”da emas. Sarfga ta’sir qiladi:",
         bullets(["Xabar va *chat uzunligi*", "Yuklangan *fayllar hajmi*", "*Model* va *effort* darajasi", "Qidiruv, Research va boshqa *vositalar*", "Artifact va ko‘p bosqichli ishlar"])),
    tips("", [
        ("Yangi mavzu — yangi chat", "Chat qanchalik uzun bo‘lsa, har bir yangi xabar shunchalik ko‘p limit yeydi."),
        ("Savollarni bitta xabarga jamlang", "3 ta alohida savol o‘rniga bitta aniq, to‘liq xabar yozing."),
    ], 1),
    tips("", [
        ("Xato bo‘lsa — tahrirlang", "“Yo‘q, unday emas” deb yangi xabar yozmang. Asl xabaringizni tahrirlab, qayta yuboring."),
        ("Faqat keragini yuklang", "200 betlik PDF o‘rniga faqat kerakli bo‘limni bering."),
    ], 3),
    tips("", [
        ("Project’lardan foydalaning", "Project’ga yuklangan fayllar keshlanadi — qayta ishlatilganda limitdan kamroq yeydi."),
        ("Vazifaga mos model", "Oddiy ishga Haiku yoki Sonnet yetarli. Opus va Fable’ni murakkab vazifalarga qoldiring."),
    ], 5),
    tips("", [
        ("Effort’ni pasaytiring", "Oddiy savollarga yuqori effort shart emas — u ko‘proq limit sarflaydi."),
        ("Keraksiz vositalarni o‘chiring", "Web search yoki Research kerak bo‘lmasa — o‘chirib qo‘ying."),
    ], 7),
    step("✓", "Limitni *kuzatib* boring", "Pullik tariflarda ikki xil limit bor: har *5 soatda* yangilanadigan sessiya limiti va *haftalik* limit.",
         path("Settings", "Usage") + '<p class="body" style="font-size:32px;margin-top:6px">Katta ish boshlashdan oldin qancha qolganini tekshiring.</p>'),
    cta("Kamroq xabar — *ko‘proq natija*", "Maqsad ko‘p yozish emas, bitta aniq prompt bilan to‘g‘ri natija olish.",
        ["Saqlab qo‘ying", "Qaysi usul sizga yangilik bo‘ldi? Izohda yozing"]),
]))

# ---------- 4. Professional taqdimot ----------
def slide_thumb(t, w=150):
    return f'<div style="width:{w}px;height:{int(w*0.5625)}px;border-radius:12px;background:#1A1A22;border:2px solid var(--a);padding:12px"><div style="height:10px;width:60%;background:var(--a);border-radius:6px;margin-bottom:8px"></div><div style="height:6px;width:85%;background:#3A3A46;border-radius:4px;margin-bottom:6px"></div><div style="height:6px;width:70%;background:#3A3A46;border-radius:4px"></div></div>'
POSTS.append(("14_professional-taqdimot", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Professional taqdimot — *10 daqiqada*",
          "Claude Slides: g‘oyadan tayyor PowerPoint’gacha. Dizayner va soatlab vaqt shart emas.",
          '<div style="display:flex;gap:14px;flex-wrap:wrap;max-width:700px">' + "".join(slide_thumb(i) for i in range(8)) + "</div>"),
    step("01", "Claude Slides *nima?*", "Claude chat yonida tahrirlanadigan taqdimot yaratadi. Uni Claude ichida ko‘rsatasiz yoki yuklab olasiz:",
         bullets(["*PowerPoint* (.pptx)", "*PDF*", "*Google Slides* — tahrirlanadigan nusxa", "Slayd rasmi (*PNG*)"], "✓")),
    prompt_slide("1", "So‘rang — to‘g‘ri formulada",
                 "[Mavzu] bo‘yicha [auditoriya] uchun 10 slaydli taqdimot yarat. Maqsad: [ishontirish / o‘rgatish / sotish]. Uslub: minimal, ko‘p bo‘sh joy, har slaydda bitta asosiy fikr. Ranglar: [brend ranglari].",
                 "Auditoriya va maqsadni yozsangiz — tuzilma darhol professional bo‘ladi."),
    step("02", "Kuchli *tuzilma*", "Ko‘p taqdimotlar uchun ishlaydigan formula:",
         '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px 30px">' + "".join(
             f'<div class="li" style="font-size:32px"><b style="font-size:32px">{i:02d}</b><span>{t}</span></div>' for i, t in enumerate(
                 ["Sarlavha", "Muammo", "Nega hozir?", "Yechim", "Qanday ishlaydi", "Natijalar / raqamlar", "Misol / keys", "Taqqoslash", "Reja", "Chaqiriq"], 1)) + "</div>"),
    step("03", "O‘zingiz *tahrirlang*", "Slayd ichidagi istalgan elementni qo‘lda o‘zgartirasiz yoki Claude’ga yozasiz:",
         exs(None, "“4-slayddagi matnni qisqartir va o‘ngga diagramma qo‘sh”") + exs(None, "“Barcha sarlavhalarni bir xil uslubga keltir”")),
    tips("Professional ko‘rinish *sirlari*", [
        ("Bitta slayd — bitta fikr", "Matnni kamaytiring. Tafsilotni og‘zaki aytasiz."),
        ("Raqamlarni ko‘rsating", "“O‘sish katta” emas — “3 oyda +240%” va diagramma."),
        ("Bir xil uslub", "2–3 rang, 1–2 shrift. Claude’ga brend ranglaringizni bering."),
    ]),
    step("04", "*Eksport* qiling", "Tayyor bo‘lgach:",
         path("Share", "Export", "PowerPoint") +
         '<p class="body" style="font-size:33px;margin-top:6px">Yoki Claude ichidan to‘g‘ridan-to‘g‘ri ko‘rsating — fayl ham kerak emas.</p>'),
    cta("Keyingi taqdimotingiz — *Claude bilan*", "Pitch, dars, hisobot yoki mijozga taklif — formula bir xil.",
        ["Saqlab qo‘ying", "Taqdimot qiladigan do‘stingizga yuboring"]),
]))

# ---------- 5. Startap bosqichlari ----------
STAGES = [
    ("G‘oya va muammo", "Kimning qanday og‘rig‘ini hal qilasiz?", "“Bu g‘oyadagi 5 ta eng katta xavfni ayt — ochiq va tanqidiy bo‘l”"),
    ("Bozor tahlili", "Raqobatchilar, narxlar, bozor hajmi.", "“[Soha] bo‘yicha O‘zbekistondagi raqobatchilarni va ularning zaif tomonlarini top”"),
    ("Mijoz bilan suhbat", "Taxmin emas — haqiqiy fikr yig‘ing.", "“Mijozlar bilan intervyu uchun 10 ta savol tuz — yo‘naltiruvchi savollarsiz”"),
    ("MVP", "Eng kichik ishlaydigan versiya.", "“Shu g‘oya uchun oddiy landing sahifa va ro‘yxatdan o‘tish formasini yasa”"),
    ("Brend", "Nom, ranglar, ohang.", "“Startapim uchun 10 ta nom varianti va brend ohangini taklif qil”"),
    ("Moliyaviy model", "Xarajat, narx, qachon foydaga chiqasiz.", "“12 oylik daromad va xarajat jadvalini tuz: 3 xil ssenariy”"),
    ("Pitch deck", "Investor yoki hamkor uchun taqdimot.", "“10 slaydli pitch deck yarat: muammo, yechim, bozor, model, jamoa”"),
    ("Ishga tushirish", "Birinchi 100 ta mijoz.", "“Birinchi 100 ta mijozni topish uchun 30 kunlik marketing reja tuz”"),
]
s5 = [cover("STARTAP", "Startapni Claude bilan *8 bosqichda* quring",
            "G‘oyadan birinchi mijozgacha — har bosqich uchun tayyor prompt bilan.",
            '<div style="display:flex;align-items:center;gap:0">' + "".join(
                f'<div style="width:54px;height:54px;border-radius:50%;background:{"var(--a)" if i == 0 else "transparent"};border:3px solid var(--a);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:24px;color:{"#0C0C10" if i == 0 else "var(--a)"}">{i+1}</div>' +
                ('<div style="width:26px;height:3px;background:var(--a);opacity:.5"></div>' if i < 7 else '') for i in range(8)) + "</div>")]
for i in range(0, 8, 2):
    blk = ""
    for j in (i, i + 1):
        t, d, p = STAGES[j]
        blk += f'''<div style="display:flex;flex-direction:column;gap:18px"><div class="step"><div class="badge">{j+1}</div><h2 style="font-size:58px">{t}</h2></div>
<p class="body" style="font-size:34px">{d}</p><div class="card" style="padding:26px 30px"><div class="tag" style="margin-bottom:10px">PROMPT</div><p style="font-size:30px;color:#F4EFE6;line-height:1.4">{esc(p)}</p></div></div>'''
    s5.append(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:56px">{blk}</div>')
s5.append(warn("Claude — sherik, lekin qaror sizniki", "Claude tahlil qiladi, yozadi va yasaydi. Lekin mijoz bilan gaplashish, raqamlarni tekshirish va yakuniy qaror — sizning ishingiz.").join(
    ['<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px"><h2 style="font-size:80px">Eng muhim <em>qoida</em></h2>', '</div>']))
s5.append(cta("G‘oyangiz bormi? *Bugun boshlang*", "1-bosqichdagi promptni nusxa oling va g‘oyangizni Claude’ga tanqid qildiring.",
              ["Saqlab qo‘ying", "Izohda g‘oyangizni bir gapda yozing 👇".replace(" 👇", "")]))
POSTS.append(("15_startap-bosqichlari", "STARTAP", s5))

# ---------- 6. SMM bot ----------
POSTS.append(("16_smm-bot", "BOT", [
    cover("BOT", "O‘zingizga *SMM bot* yasang",
          "Telefoningizdan Telegram orqali Claude’ga yozasiz — u post tayyorlaydi, rasm yasaydi va natijani yuboradi.",
          chat_visual([("me", "Ertangi post uchun 3 ta g‘oya ber"), ("bot", "Tayyor! 1) Claude Slides bilan taqdimot..."), ("me", "2-sini karusel qil")])),
    step("01", "Bu qanday *ishlaydi?*", "Claude Code’ning *Channels* funksiyasi Telegram botingizni Claude sessiyasiga ulaydi:",
         bullets(["Siz botga yozasiz", "Xabar kompyuteringizdagi Claude’ga keladi", "Claude ishlaydi va javobni bot orqali qaytaradi"])),
    step("02", "Bot *yarating*", "Telegram’da @BotFather’ni oching:",
         code("/newbot\n# 1. Bot nomi:      AI Creators SMM\n# 2. Username:      ...._bot bilan tugaydi\n# 3. Token'ni nusxa oling — u maxfiy!")),
    step("03", "Plaginni *o‘rnating*", "Kompyuteringizda Claude Code’ni oching va yozing:",
         code("/plugin install telegram@claude-plugins-official\n/reload-plugins\n/telegram:configure <BOT_TOKEN>", 25)),
    step("04", "Telegram rejimida *ishga tushiring*", "Claude Code’dan chiqib, kanal bayrog‘i bilan qayta oching:",
         code("claude --channels plugin:telegram@claude-plugins-official", 23)),
    step("05", "Akkauntingizni *ulang*", "Botga istalgan xabar yozing — u 6 belgili kod beradi. Claude Code’da:",
         code("/telegram:access pair <kod>\n\n# begonalar yozolmasligi uchun:\n/telegram:access policy allowlist")),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:30px"><div class="num">06</div><h2>Muhim <em>qoidalar</em></h2>' +
    warn("Terminal ochiq tursin", "Bot faqat Claude Code sessiyasi ishlab turganda javob beradi. Kompyuter yoqiq va terminal yopilmagan bo‘lishi kerak.") +
    warn("Token — parol kabi", "Uni hech kimga bermang va ochiq joyga yozmang. Oshkor bo‘lsa — @BotFather’da /revoke qiling.") + "</div>",
    cta("Kanalingizni *botga topshiring*", "Bot tayyor g‘oya, matn va karusellarni sizga yuboradi — siz faqat tasdiqlaysiz.",
        ["Saqlab qo‘ying", "Savollaringizni izohda yozing"]),
]))

# ---------- 7. Administrator bot ----------
POSTS.append(("17_admin-bot", "BOT", [
    cover("BOT", "Administrator bot bilan *Telegram’ni tartibga* soling",
          "Spam, reklama, qoidabuzarlar va takroriy savollar — bularni bot hal qiladi. Kodni esa Claude yozadi.",
          '<div style="display:grid;grid-template-columns:repeat(3,auto);gap:14px;align-self:flex-start">' + "".join(
              f'<div style="padding:16px 24px;border-radius:18px;border:2px solid var(--a);color:var(--a);font-weight:800;font-size:28px">{t}</div>' for t in ["Anti-spam", "Salomlashish", "Qoidalar", "Statistika", "Rejali post", "FAQ"]) + "</div>"),
    step("01", "Admin bot *nima qila oladi?*", "",
         bullets(["Yangi a’zolarni *kutib oladi* va qoidalarni yuboradi", "Havola va reklamani *avtomatik o‘chiradi*", "Qoidabuzarni *ogohlantiradi*, keyin bloklaydi", "*/faq* — ko‘p beriladigan savollarga javob", "Haftalik *statistika* yuboradi"], "✓")),
    step("02", "Bot *yarating*", "@BotFather’da:",
         code("/newbot          # bot yaratish → token\n/mybots → Bot Settings\n  → Group Privacy → Turn off")),
    step("03", "Guruhga *admin* qiling", "Bot o‘chira olishi va bloklay olishi uchun:",
         path("Guruh", "Boshqaruv", "Administratorlar", "Admin qo‘shish") +
         '<p class="body" style="font-size:33px;margin-top:6px">Faqat keraklisini yoqing: <em>xabarlarni o‘chirish</em> va <em>foydalanuvchilarni bloklash</em>.</p>'),
    prompt_slide("4", "Kodni Claude yozadi",
                 "Python va aiogram’da Telegram admin bot yoz: yangi a’zoni kutib olish, havola va reklamani o‘chirish, 3 ta ogohlantirishdan keyin bloklash, /rules va /faq buyruqlari. Token .env faylda tursin. O‘rnatish va ishga tushirishni qadamma-qadam tushuntir.",
                 "Claude Code’da bu prompt bilan butun loyiha papkasi tayyor bo‘ladi."),
    step("05", "Sinab, *ishga tushiring*", "Avval test guruhida sinang. Keyin bot 24/7 ishlashi uchun:",
         bullets(["*VPS* yoki bulutli serverga joylang", "Claude’dan so‘rang: “Buni serverda doim ishlaydigan qilib sozla”", "Xatolar bo‘lsa — log’ni Claude’ga tashlang"])),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:30px"><div class="num">06</div><h2><em>Xavfsizlik</em></h2>' +
    warn("Minimal huquq", "Botga faqat kerakli admin huquqlarini bering. “Admin qo‘shish” huquqini hech qachon bermang.") +
    warn("Token kodda emas", "Tokenni .env faylda saqlang va GitHub’ga yuklamang.") + "</div>",
    cta("Guruhingiz — *endi tartibda*", "Bot ishni bajaradi, siz kontent va odamlar bilan shug‘ullanasiz.",
        ["Saqlab qo‘ying", "Guruh admini do‘stingizga yuboring"]),
]))



if __name__ == "__main__":
    print(render(POSTS, "build_example"))
