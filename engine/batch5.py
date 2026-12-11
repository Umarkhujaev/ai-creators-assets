"""5-partiya: 12-dek 16:00, 20:00; 13-dek 08:00, 12:00."""
import sys
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []


def col(*parts, gap=40):
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">' + "".join(parts) + '</div>'


def scard(big, lbl):
    return f'<div class="card" style="padding:32px 38px"><div class="stat" style="font-size:84px">{big}</div><div class="lbl">{rich(lbl)}</div></div>'


# 12-dek 16:00 — YANGILIK: Claude Duet
POSTS.append(("41_claude-duet", "YANGILIK", [
    cover("YANGILIK", "Claude *Duet* endi ochiq",
          "O‘zi ishni boshlaydigan AI-yordamchi tadqiqot rejimidan chiqdi, kutish ro‘yxati yo‘q. Nima qiladi va kimga ochiq?",
          chat_visual([("bot", "Ertalabki brif: bugun 3 ta uchrashuv, 2 ta xat javob kutyapti"),
                       ("me", "Payshanbaga uchrashuv vaqtini taklif qil")])),
    step("01", "Duet *nima?*", "Alohida ilova. Pochta, kalendar kabi ulangan vositalaringizni kun bo‘yi kuzatadi va *so‘ramasangiz ham* ishni boshlaydi.",
         bullets(["O‘z bulutli kompyuteri va brauzeri bor — siz yo‘qligingizda ham ishlaydi", "Standart model: *Claude Opus 5.5*"])),
    tips("Bir kun *qanday o‘tadi*", [
        ("Ertalab — brif", "Ustuvor ishlar, tundagi yangiliklar va uchrashuvlarga tayyorgarlik."),
        ("Kun davomida — signal", "Shoshilinch narsani o‘zi belgilab, sizga aytadi."),
        ("Topshiriq — natija", "Uchrashuv vaqtini taklif qiladi, slayd yasaydi, uchrashuv yozuvidan sayt prototipini chizadi."),
    ]),
    step("03", "Nima *yangilandi?*", "",
         bullets(["Ruxsat so‘rashi *uchdan bir qismga* kamaydi, so‘raganda tavsiya ham beradi",
                  "*Doimiy qoidalar*: masalan, Slack kanalga so‘ramasdan yozish",
                  "Brauzerini *kuzatish* va boshqaruvni olish mumkin",
                  "Yangi *Tasks* bo‘limi va Claude Code sessiyalarini ishga tushirish"])),
    col('<div class="num">04</div><h2>Kimga va <em>qayerda?</em></h2>',
        '<div class="card"><div class="tag" style="margin-bottom:14px">TARIFLAR</div><h3>Pro, Max, Ultra, Team</h3>'
        '<p>Enterprise — hozircha xususiy beta, sotuv bo‘limi orqali.</p></div>'
        '<div class="card"><div class="tag" style="margin-bottom:14px">PLATFORMA</div><h3>iOS, Android, Mac, veb</h3>'
        '<p>Vebda: claude.ai/duet. 150 dan ortiq mamlakat. Yevropa iqtisodiy hududi, Buyuk Britaniya va Shveytsariyada hali yo‘q.</p></div>', gap=30),
    col('<div class="num">05</div><h2>Xavfsizlik va <em>limit</em></h2>',
        warn("To‘lov va o‘chirish — faqat ruxsat bilan", "Muhim harakatlarni alohida klassifikator so‘rovingizga mosligini tekshiradi. Parollaringizni ko‘rmaydi."),
        '<p class="body" style="font-size:34px">Duet Claude va Claude Code bilan <em>umumiy limitdan</em> foydalanadi — murakkab vazifa ko‘proq sarflaydi.</p>', gap=34),
    prompt_slide("★", "Birinchi topshiriq",
                 "Har kuni ertalab menga qisqa brif tayyorla: javob kutayotgan xatlar, bugungi uchrashuvlar va ularga nima tayyorlash kerak. Xat yuborishdan oldin har doim mendan so‘ra.",
                 "Bitta vazifa emas, *maqsad* bering — Duet uni kun bo‘yi kuzatadi."),
    step("06", "Kreatorga *nima beradi?*", "",
         bullets(["*Mijoz xatlari* unutilmaydi — javob qoralamasi tayyor turadi",
                  "*Uchrashuvlar* — vaqt kelishish va tayyorgarlik o‘zi",
                  "Siz kontent qilasiz, *rutina* Duet’da",
                  "Lekin: yuborish tugmasi doim *sizda* qolsin"])),
    cta("Chatdan *hamkasbga*", "Claude endi faqat javob bermaydi — o‘zi nima muhimligini topib keladi.",
        ["Saqlab qo‘ying", "Izohda yozing: Duet’ga birinchi qaysi ishni berardingiz?"]),
]))

# 12-dek 20:00 — FOYDALI: Excel formulalari
POSTS.append(("42_excel-promptlar", "FOYDALI", [
    cover("FOYDALI", "Excel formulasini *yodlamang* — Claude’ga so‘zda ayting",
          "5 ta tayyor prompt: hisoblash, qidirish, tozalash, xatoni tuzatish va tahlil.",
          code("=SUMIF(A:A; F2; C:C)\n=XLOOKUP(A2; Narx!A:A; Narx!B:B)", 34)),
    col('<h2>Oltin <em>qoida</em></h2>',
        '<p class="body">Claude jadvalingizni ko‘rmaydi. Ustunlar nima ekanini va qaysi qatordan boshlanishini <em>aniq yozing</em>.</p>',
        exs("“Menga summa formulasini yoz”",
            "“A ustunda mijoz, C ustunda summa, ma’lumot 2-qatordan 500-qatorgacha”")),
    prompt_slide("1", "Hisoblash",
                 "Excel’da A ustunda mijoz ismi, C ustunda summa (2–500 qatorlar). F ustunda mijozlar ro‘yxati bor. G ustunga har mijozning jami summasini chiqaradigan formula yoz va har qismini tushuntir.",
                 "Natija: SUMIF formulasi va uning izohi."),
    prompt_slide("2", "Boshqa varaqdan qidirish",
                 "“Narx” varag‘ida A ustunda mahsulot kodi, B ustunda narx. Asosiy varaqdagi kod bo‘yicha narxni olib kel. Excel 365 uchun XLOOKUP, eski versiya uchun VLOOKUP variantini ber.",
                 "Excel versiyangizni ayting — formula shunga moslanadi."),
    prompt_slide("3", "Ma’lumotni tozalash",
                 "Mana 10 qatorlik namuna: [joylang]. Telefon raqamlarini +998 XX XXX XX XX ko‘rinishiga keltiradigan formula yoz, ortiqcha bo‘sh joy va belgilarni olib tashla.",
                 "Namunani bersangiz, Claude hamma holatni hisobga oladi."),
    prompt_slide("4", "Xatoni tuzatish",
                 "Bu formula #N/A qaytaryapti: [formula]. Sababini tushuntir, tuzat va topilmasa bo‘sh katak chiqaradigan qil.",
                 "Ko‘p hollarda yechim: IFERROR yoki qidiruv qiymatidagi ortiqcha bo‘sh joy."),
    prompt_slide("5", "Faylni tahlil qilish",
                 "Jadvalni yuklayman. Oylar bo‘yicha sotuvni hisobla, eng ko‘p sotilgan 5 ta mahsulotni top va qaysi diagramma eng yaxshi ko‘rsatishini ayt.",
                 "Faylni (XLSX yoki CSV) chatga biriktiring — Claude o‘zi o‘qib, hisoblaydi."),
    col('<h2>Ishonchli natija <em>uchun</em></h2>',
        warn("Avval nusxada sinang", "Formulani asl faylga qo‘yishdan oldin nusxada tekshiring va 3–4 qatorni qo‘lda solishtiring."),
        bullets(["Google Sheets ishlatsangiz — promptda albatta ayting", "Ajratuvchi *;* yoki *,* — Excel tilingiz sozlamasiga bog‘liq"])),
    cta("Formula — *gap* bilan", "Endi “bu qanday yoziladi?” deb qidirish shart emas: nima kerakligini so‘zda ayting.",
        ["Saqlab qo‘ying", "Izohda yozing: Excel’da qaysi ish ko‘p vaqtingizni oladi?"]),
]))

# 13-dek 08:00 — QIZIQARLI: mitti sayyora nomzodi
POSTS.append(("43_mitti-sayyora", "QIZIQARLI", [
    stat_cover("QIZIQARLI", "5 soat", "Claude ochiq ma’lumotda *mitti sayyora* nomzodini topdi",
               "Galaktikalarni o‘rganadigan doktorant bitta qisqa topshiriq berdi. Nima bo‘ldi va bundan qanday saboq olamiz?"),
    step("01", "Qanday *boshlandi?*", "Toronto universiteti doktoranti Claude Fable 5.2’ga qisqa topshiriq berdi:",
         code("“Please find Planet 9”", 34) +
         '<p class="body" style="font-size:34px">Topilmasa — Neptundan naridagi yorqinroq obyektlarni qidirishni so‘radi.</p>'),
    step("02", "Claude *nima qildi?*", "",
         bullets(["NASA’ning *TESS* teleskopi arxivini oldi — ochiq, bepul ma’lumot",
                  "*Shift-and-stack* usulini kodladi: kadrlarni 25 000 tagacha ehtimoliy yo‘l bo‘ylab siljitib, ustma-ust qo‘yadi — xira nuqta ko‘rinadi",
                  "Topilmani ZTF va Pan-STARRS arxivlari bilan tekshirdi"])),
    col('<div class="num">03</div><h2>Topilma <em>raqamlarda</em></h2>',
        scard("700–900 km", "Taxminiy diametri — Plutonning qariyb uchdan biri"),
        scard("~2×", "Quyoshdan eng uzoq nuqtasi Plutonnikidan deyarli ikki baravar uzoq"),
        scard("&lt;5 soat", "Butun qidiruv shuncha vaqt oldi"), gap=26),
    step("04", "MIT ham *topgan edi*", "MIT jamoasi TESS’ning 8 yillik ma’lumotida xuddi shu obyektni mustaqil topgan va maqola chiqargan edi.",
         exs(None, "Ikki jamoa o‘lchovlarni birlashtirib, orbitani 4 baravar aniqroq hisobladi. Doktorant MIT maqolasiga hammuallif bo‘ldi.")),
    col('<div class="num">05</div><h2>Hali <em>rasmiy emas</em></h2>',
        warn("Bu — nomzod", "Minor Planet Center rasmiy belgilamagan, yangi teleskop kuzatuvi hali yo‘q, Anthropic maqolasi taqrizdan o‘tmagan."),
        '<p class="body" style="font-size:34px">Va bu obyekt — <em>Planet 9 emas</em>.</p>'),
    tips("Bizga *saboq*", [
        ("Katta maqsad bering", "“Planet 9 ni top” — dadil boshlanish, yo‘lda real natija chiqdi."),
        ("Ochiq ma’lumot — xazina", "NASA va boshqa arxivlar bepul. Claude ularni tahlil qila oladi."),
        ("Mutaxassisga ko‘rsating", "Doktorant astronomlarga yozdi — ular qo‘shimcha arxivni tavsiya qilishdi."),
    ]),
    cta("AI — *yangi ko‘z*", "Lekin topilmani tasdiqlash hamon inson va ilm ishi.",
        ["Saqlab qo‘ying", "Izohda yozing: Claude bilan qaysi ochiq ma’lumotni o‘rganardingiz?"]),
]))

# 13-dek 12:00 — STARTAP: landing bilan g'oyani sinash
POSTS.append(("44_landing-sinov", "STARTAP", [
    cover("STARTAP", "G‘oyani *1 kunda* sinang: landing sahifa Claude bilan",
          "Mahsulot yasashdan oldin odamlar unga yozilishini tekshiring. 3 ta prompt va o‘lchash qoidasi.",
          '<div style="width:300px;border-radius:26px;border:3px solid var(--a);padding:22px;display:flex;flex-direction:column;gap:12px">'
          '<div style="height:22px;width:70%;border-radius:8px;background:var(--a)"></div><div style="height:12px;width:90%;border-radius:6px;background:#2C2C38"></div>'
          '<div style="height:12px;width:60%;border-radius:6px;background:#2C2C38"></div><div style="height:40px;width:50%;border-radius:12px;background:var(--a);margin-top:8px"></div></div>'),
    step("01", "Nega *avval* landing?", "Bitta sahifa: va’da, narx va “Ro‘yxatga yozilish” tugmasi. Odamlar yozilsa — talab bor.",
         exs("3 oy ilova yasab, keyin mijoz qidirish", "1 kunda sahifa, 1 haftada javob: yozilishyaptimi yoki yo‘q")),
    prompt_slide("1", "Taklifni shakllantirish",
                 "G‘oyam: [1 gap]. Mijozim: [kim]. Uning eng katta muammosini aniqlab, landing uchun sarlavha, 3 ta foyda va narx taklifini yoz. 3 xil variant ber.",
                 "Har variant boshqa muammoga urg‘u bersin — keyin solishtirasiz."),
    prompt_slide("2", "Sahifani yasash",
                 "Shu matnlar bilan bir sahifalik landing yasa: sarlavha, 3 ta foyda, narx va “Erta ro‘yxatga yozilish” tugmasi. Telefonda chiroyli ko‘rinsin, o‘zbek tilida.",
                 "Claude uni artefakt sifatida yasaydi — e’lon qilib, havolani ulashasiz."),
    step("03", "Yozilishlarni *yig‘ing*", "Tugma Telegram’ingizga yoki Google Forms’ga olib borsin — har bir qiziqqan odam sizda qoladi.",
         path("Landing", "Tugma", "Telegram / Forma") +
         '<p class="body" style="font-size:34px">Har yozilgan odamga 1–2 savol bering: muammosi qanchalik og‘ir?</p>'),
    prompt_slide("3", "Odam olib kelish",
                 "Shu landing uchun Telegram va Instagram’ga 3 ta e’lon matni yoz: biri muammo bilan, biri natija bilan, biri savol bilan boshlansin.",
                 "Uchalasini sinab, qaysi biri ko‘proq yozilish berishini ko‘ring."),
    tips("Natijani *o‘lchang*", [
        ("Mezonni oldindan qo‘ying", "Masalan: 100 kishi ko‘rsa, kamida 10 tasi yozilsin."),
        ("Bitta narsani o‘zgartiring", "Natija past bo‘lsa — avval sarlavhani almashtirib, qayta sinang."),
        ("Raqamni Claude’ga bering", "“Mana natijalar — nima o‘zgartiray?” deb tahlil so‘rang."),
    ]),
    col('<h2>Halol <em>bo‘ling</em></h2>',
        warn("Yo‘q mahsulotni sotmang", "Sahifada mahsulot hali tayyorlanayotganini ochiq yozing: “Erta ro‘yxat — birinchilarga chegirma”. Oldindan pul olmang."),
        exs("Soxta sharhlar va “1000 ta mijoz” degan yozuv", "Haqiqiy va’da va ishga tushish sanasi")),
    cta("Avval *talab*, keyin mahsulot", "Bir kunlik sinov oylab vaqt va pulni tejaydi.",
        ["Saqlab qo‘ying", "Izohda g‘oyangizni 1 gapda yozing — sarlavha taklif qilamiz"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build5"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
    print(contact_sheet(out, out + "/../sheet5.png"))
