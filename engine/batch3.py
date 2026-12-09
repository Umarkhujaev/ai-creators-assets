"""3-partiya: 10-dekabr slotlari (02, 06, 10, 14, 18, 22)."""
import sys
sys.path.insert(0, "/home/claude/smm")
from kit import *

POSTS = []

# 02:00 — MONTAJ: Reels ssenariy formulasi
POSTS.append(("21_reels-ssenariy", "MONTAJ", [
    cover("MONTAJ", "30 soniyalik Reels: *ko‘rilmasdan* o‘tib ketmasin",
          "Claude bilan ssenariy yozishning 5 bosqichli formulasi — ilmoqdan chaqiriqqacha.",
          '<div style="display:flex;gap:10px;align-items:flex-end;height:170px">' + "".join(
              f'<div style="width:56px;height:{h}px;border-radius:12px;background:var(--a);opacity:{o}"></div>' for h, o in [(170, 1), (120, .7), (120, .7), (120, .7), (80, .45)]) + '</div>'),
    step("01", "Ilmoq — *birinchi 3 soniya*", "Odam to‘xtaydimi yo‘qmi, shu yerda hal bo‘ladi. Savol, kutilmagan fakt yoki natijani boshida ko‘rsating.",
         exs("“Salom, bugun sizga AI haqida gapirib beraman”", "“Bu prompt menga har kuni 2 soat tejaydi — mana qanday”")),
    step("02", "Muammo — *3–8 soniya*", "Tomoshabin o‘zini taniydigan og‘riqni ayting. U “bu men haqimda” deb o‘ylashi kerak.", exs("“Ko‘pchilik AI’dan foydalanadi”", "“Har kuni post yozishga 2 soat ketadimi?”") + '<p class="body" style="font-size:34px">Muammo qancha aniq bo‘lsa, oxirigacha ko‘rish shuncha oshadi.</p>'),
    step("03", "Yechim — *8–25 soniya*", "3 ta qisqa, ko‘rinadigan qadam. Har qadam — alohida kadr va ekranda katta yozuv.",
         bullets(["Ekranda: nima bosiladi", "Ovozda: nega bu muhim", "Matnda: 3–5 so‘zli sarlavha"])),
    step("04", "Chaqiriq — *oxirgi 3 soniya*", "Bitta aniq harakat so‘rang. Ikkita emas.",
         exs(None, "“To‘liq promptni kanalda qoldirdim — saqlab qo‘ying”")),
    prompt_slide("★", "Claude uchun prompt",
                 "[Mavzu] haqida 30 soniyalik Reels ssenariysi yoz. Tuzilma: 3 soniyalik ilmoq → muammo → 3 qadamli yechim → bitta chaqiriq. Har kadr uchun: vaqt, ekrandagi yozuv (5 so‘zgacha), ovozdagi matn. Uslub: jonli, qisqa gaplar, o‘zbekcha.",
                 "Natijani ElevenLabs’da ovozlashtirib, CapCut’da montaj qiling."),
    cta("Formula *eslab qoling*", "Ilmoq → Muammo → Yechim → Chaqiriq. Har bir Reels uchun.",
        ["Saqlab qo‘ying", "Izohda mavzuingizni yozing — ssenariy g‘oyasini beramiz"]),
]))

# 06:00 — FOYDALI: 6 ta xato prompt
BAD = [
    ("Juda qisqa so‘rov", "“Logo haqida yoz”", "“Kafe uchun logo konsepsiyasi: 3 variant, har biriga rang va shrift tavsiyasi”"),
    ("Auditoriyani aytmaslik", "“Kurs haqida post yoz”", "“16–20 yoshli abituriyentlar uchun IELTS kursi haqida post yoz”"),
    ("Bir xabarda 5 ta vazifa", "“Post, ssenariy, reklama va 20 ta g‘oya ber”", "Avval reja so‘rang, keyin har bir vazifani alohida bajaring"),
    ("Natijani tekshirmaslik", "Raqam va sanalarni shunday ko‘chirish", "“Bu faktlarning manbasini ko‘rsat” — va o‘zingiz tekshiring"),
    ("Formatni aytmaslik", "Uzun, tartibsiz matn olish", "“Jadval qilib ber: ustunlar — vazifa, muddat, mas’ul”"),
    ("Birinchi javobda to‘xtash", "Qoniqmasangiz ham ishlatish", "“Qisqaroq qil”, “ohangni do‘stona qil”, “3 xil variant ber”"),
]
s = [cover("FOYDALI", "Claude’ga yoziladigan *6 ta xato* prompt",
           "Va ularning to‘g‘ri varianti. Natija sifati 80% promptga bog‘liq.",
           '<div style="display:flex;gap:16px">' + "".join(
               f'<div style="width:88px;height:88px;border-radius:24px;border:3px solid {"#FF5A5A" if i % 2 == 0 else "#78E6A0"};display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:900;color:{"#FF5A5A" if i % 2 == 0 else "#78E6A0"}">{"✕" if i % 2 == 0 else "✓"}</div>' for i in range(4)) + '</div>')]
for i in range(0, 6, 2):
    blk = ""
    for j in (i, i + 1):
        t, b, g = BAD[j]
        blk += f'<div style="display:flex;flex-direction:column;gap:16px"><div class="step"><div class="badge" style="width:80px;height:80px;font-size:40px">{j+1}</div><h2 style="font-size:54px">{t}</h2></div>{exs(b, g)}</div>'
    s.append(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:60px">{blk}</div>')
s.append(cta("Qaysi xatoni *ko‘p qilasiz?*", "Izohda raqamini yozing — eng ko‘p tanlangani bo‘yicha alohida qo‘llanma tayyorlaymiz.",
             ["Saqlab qo‘ying", "Do‘stingizga yuboring"]))
POSTS.append(("22_xato-promptlar", "FOYDALI", s))

# 10:00 — YANGILIK: kriptoanaliz taqiqi
POSTS.append(("23_kriptoanaliz-taqiqi", "YANGILIK", [
    cover("YANGILIK", "Anthropic Claude’ga *shifrni buzishni* taqiqladi",
          "8-dekabrdagi yangi qoida nimani o‘zgartiradi — va oddiy foydalanuvchiga ta’sir qiladimi?",
          '<div style="width:150px;height:150px;border-radius:36px;border:6px solid var(--a);display:flex;align-items:center;justify-content:center"><div style="width:60px;height:46px;border-radius:10px;background:var(--a);position:relative;top:14px"></div></div>'),
    step("01", "Nima *taqiqlandi?*", "Anthropic foydalanish qoidalariga (Usage Policy) yangi band qo‘shdi:",
         bullets(["Keng qo‘llaniladigan shifrlashni buzishning *yangi yoki yaxshilangan* usullarini ishlab chiqish", "Shifr xavfsizligi tayangan *matematik masalalarni* yechish", "Kvant davriga mo‘ljallangan yangi algoritmlarga hujum ham kiradi"])),
    step("02", "Nimaga *ruxsat bor?*", "Oddiy dasturchilar va o‘quvchilar uchun deyarli hech narsa o‘zgarmaydi:",
         exs(None, "Kriptografiyani o‘rganish va tushuntirish") + exs(None, "Ilovaga shifrlash qo‘shish") +
         exs(None, "Kriptografiya kodidagi xatolarni topish va tuzatish") + exs(None, "Eskirgan sozlamalarni zamonaviy usulga yangilash")),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px"><div class="num">03</div><h2>Raqamlarda</h2>'
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">'
    '<div class="card"><div class="stat">0.006%</div><div class="lbl">Opus sessiyalarining taxminan shunchasiga ta’sir qiladi</div></div>'
    '<div class="card"><div class="stat">3</div><div class="lbl">model: Opus 5.5, Fable 5.2 va Mythos 5.2</div></div></div>'
    '<p class="body" style="font-size:34px">Ya’ni, 100 000 ta sessiyadan taxminan 6 tasi.</p></div>',
    step("04", "Nega *hozir?*", "Anthropic buni ilg‘or modellarning matematik qobiliyati tez o‘sayotgani bilan izohladi. Qoida tasdiqlangan xavfsizlik mutaxassislariga ham bir xil amal qiladi."),
    warn("Xato bilan bloklansangizmi?", "Himoya ba’zan ruxsat etilgan ishni ham to‘xtatishi mumkin. Claude Code’da /feedback orqali xabar bering. Bloklanish o‘z-o‘zidan qoidabuzarlik degani emas.").join(
        ['<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px"><div class="num">05</div><h2>Agar <em>sizga</em> tegsa</h2>', '</div>']),
    cta("Xulosa: *xavotirga* o‘rin yo‘q", "Kundalik ish, kontent va oddiy dasturlash uchun hech narsa o‘zgarmadi. Taqiq faqat shifrni buzishga qaratilgan.",
        ["Saqlab qo‘ying", "Fikringizni izohda yozing"]),
]))

# 14:00 — QO'LLANMA: Claude Projects
POSTS.append(("24_claude-projects", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Claude Projects: har safar *qaytadan tushuntirmang*",
          "Fayllar, qoidalar va uslub bir joyda — loyihadagi har bir chat ularni biladi.",
          '<div style="display:flex;gap:14px;align-items:flex-end">' + "".join(
              f'<div style="width:{w}px;height:{h}px;border-radius:14px;border:3px solid var(--a);background:rgba(183,156,255,{o})"></div>' for w, h, o in [(120, 150, .15), (120, 180, .3), (120, 210, .5)]) + '</div>'),
    step("01", "Project *nima?*", "Bir mavzu bo‘yicha ishchi papka. Ichida uchta narsa bo‘ladi:",
         bullets(["*Bilim bazasi* — yuklangan fayllar va matnlar", "*Ko‘rsatmalar* — Claude doim amal qiladigan qoidalar", "*Chatlar* — hammasi shu kontekst bilan ishlaydi"])),
    step("02", "Yarating", "", path("Projects", "New project", "Nom va tavsif") +
         '<p class="body" style="font-size:34px;margin-top:8px">Masalan: “AI CREATORS kanali”, “Mijoz — Zarin Residence”, “IELTS kursi”.</p>'),
    step("03", "Bilim bazasini *to‘ldiring*", "Claude bilishi kerak bo‘lgan hamma narsani yuklang:",
         bullets(["Brend qo‘llanmasi, narxlar, xizmatlar ro‘yxati", "Eng yaxshi 5–10 ta postingiz (uslub namunasi)", "Ko‘p beriladigan savollar va javoblar"])),
    prompt_slide("4", "Ko‘rsatmalarni yozing",
                 "Sen [brend] kanalining SMM muharririsan. Auditoriya: [kim]. Uslub: qisqa gaplar, do‘stona, o‘zbek lotin. Har postda: kuchli sarlavha, 3 ta amaliy maslahat, oxirida savol. Bilim bazasidagi namunalarga moslash. Faktni bilmasang — o‘ylab topma, so‘ra.",
                 "Bu matnni Project instructions maydoniga qo‘ying."),
    tips("Project’dan *to‘liq* foydalaning", [
        ("Har mijozga alohida Project", "Kontekst aralashmaydi, javoblar aniqroq bo‘ladi."),
        ("Bilim bazasini yangilab turing", "Narx yoki xizmat o‘zgarsa — faylni almashtiring."),
        ("Limitni ham tejaydi", "Project fayllari keshlanadi va qayta ishlatilganda kamroq limit sarflaydi."),
    ]),
    cta("Bugun *birinchi Project’ingizni* yarating", "10 daqiqa sarflaysiz — har kuni soatlab vaqt tejaysiz.",
        ["Saqlab qo‘ying", "Qaysi loyiha uchun ochasiz? Izohda yozing"]),
]))

# 18:00 — QIZIQARLI: wellbeing tadqiqoti
POSTS.append(("25_ongli-foydalanish", "QIZIQARLI", [
    stat_cover("QIZIQARLI", "2 192", "Claude foydalanuvchisi o‘rganildi. *Natija kutilmagan*",
               "Anthropic tadqiqoti: AI’dan qancha ko‘p emas, qanday foydalanish muhimroq."),
    step("01", "Tadqiqot *qanday* o‘tdi?", "Anthropic’ning Societal Impacts jamoasi 2 dekabrda natijalarni e’lon qildi:",
         bullets(["Mart oyida 2 192 nafar pullik Claude.ai foydalanuvchisi so‘rovdan o‘tdi", "Sentabrda ulardan 624 nafari qayta so‘raldi", "So‘rovnoma, AI bilan intervyu va haqiqiy foydalanish ma’lumotlari"])),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px"><div class="num">02</div><h2>Asosiy <em>raqamlar</em></h2>'
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">'
    '<div class="card"><div class="stat">80%</div><div class="lbl">AI’ga umuman ijobiy qaraydi</div></div>'
    '<div class="card"><div class="stat">70%</div><div class="lbl">“hayotim yaxshi yoki juda yaxshi” degan</div></div></div></div>',
    step("03", "Eng muhim *xulosa*", "Daqiqalar, chatlar soni yoki staj farovonlik bilan *deyarli bog‘liq chiqmadi*. Eng ko‘p ishlatadigan 5% ham yomonroq natija ko‘rsatmagan.",
         warn("Hal qiluvchi omil — ongli foydalanish", "AI’ni maqsad bilan, nazorat ostida ishlatganlar o‘zini anglash, munosabatlar va qobiliyat bo‘yicha yuqoriroq ball olgan.")),
    step("04", "Yoshlar uchun *signal*", "18–24 yoshlilarda o‘z qobiliyatiga baho 6 oy ichida umumiy ko‘rsatkichdan 3 baravar ko‘p pasaygan. Mualliflar buni Claude sababli deb isbotlanmaganini alohida ta’kidlagan."),
    tips("Ongli foydalanish — *amalda*", [
        ("Maqsad bilan oching", "“Nima qilmoqchiman?” — chatni ochishdan oldin bir gap."),
        ("Fikrlashni topshirmang", "Avval o‘zingiz o‘ylang, keyin Claude bilan solishtiring."),
        ("Natijani tekshiring", "Javobni ko‘r-ko‘rona ko‘chirmang — tushunib ishlating."),
    ]),
    cta("AI — *qurol*, tayanch emas", "Qancha emas, qanday ishlatishingiz muhim.",
        ["Saqlab qo‘ying", "Siz AI’ni qanday ishlatasiz? Izohda yozing"]),
]))

# 22:00 — STARTAP: mijozlarga javob shablonlari
POSTS.append(("26_mijoz-javoblari", "STARTAP", [
    cover("STARTAP", "Mijozlarga javob: *Claude bilan* 5 ta shablon",
          "“Narxi qancha?”, “Qimmat ekan”, “O‘ylab ko‘raman” — har biriga sotadigan javob.",
          chat_visual([("bot", "Narxi qancha?"), ("me", "Assalomu alaykum! Avval bitta savol: sizga qaysi natija muhim?..."), ("bot", "Qimmat ekan 🤔")])),
    prompt_slide("1", "“Narxi qancha?”",
                 "Mijoz DM’da faqat “Narxi qancha?” deb yozdi. [Xizmat] narxi [summa]. Narxni darhol aytib, keyin qiymatini 2 gapda tushuntiradigan va bitta savol bilan suhbatni davom ettiradigan javob yoz. Do‘stona, qisqa."),
    prompt_slide("2", "“Qimmat ekan”",
                 "Mijoz “qimmat ekan” dedi. Narxni tushirmasdan, natija va qaytadigan foydani ko‘rsatadigan, bosimsiz javob yoz. 2 variant: biri hisob-kitob bilan, biri mijoz natijasi misoli bilan."),
    prompt_slide("3", "“O‘ylab ko‘raman”",
                 "Mijoz “o‘ylab ko‘raman” dedi. Uni bezovta qilmasdan, qaror uchun kerakli 1 ta qo‘shimcha ma’lumot beradigan va 2 kundan keyin yoziladigan eslatma xabarini ham tayyorla."),
    prompt_slide("4", "Shikoyat",
                 "Mijoz shikoyat qildi: [vaziyat]. Kechirim so‘raydigan, aybni boshqaga ag‘darmaydigan, aniq yechim va muddat beradigan javob yoz. Ohang: xotirjam, hurmatli."),
    prompt_slide("5", "Qayta sotuv",
                 "Xizmatimizdan [vaqt] oldin foydalangan mijozga yangi [taklif] haqida qisqa xabar yoz: avvalgi natijasini eslat, 1 ta foyda, aniq taklif, javob berish oson bo‘lsin."),
    warn("Shablonni moslang", "Claude’ning javobini o‘z so‘zlaringiz bilan sayqallang. Mijoz robot bilan emas, siz bilan gaplashayotganini his qilsin.").join(
        ['<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px"><h2 style="font-size:80px">Muhim <em>qoida</em></h2>', '</div>']),
    cta("Sotuv — *to‘g‘ri so‘zlar* bilan", "5 ta shablonni saqlang va bugun birinchi mijozingizga sinab ko‘ring.",
        ["Saqlab qo‘ying", "Sotuv bilan shug‘ullanadigan do‘stingizga yuboring"]),
]))

if __name__ == "__main__":
    print(render(POSTS, "/home/claude/smm/build3"))
    print(contact_sheet("/home/claude/smm/build3", "/home/claude/smm/cs3.png"))
