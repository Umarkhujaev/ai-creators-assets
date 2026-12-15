"""9-partiya: 16-dek 16:00, 20:00; 17-dek 08:00, 12:00."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []


def col(*parts, gap=40):
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">' + "".join(parts) + '</div>'


def bars(items):
    """items: (label, pct, highlight)"""
    rows = ""
    for label, pct, hl in items:
        c = "var(--a)" if hl else "#3A3A48"
        rows += (f'<div style="display:flex;flex-direction:column;gap:10px">'
                 f'<div style="display:flex;justify-content:space-between;font-size:30px;font-weight:600;color:#E4DFD6">'
                 f'<span>{esc(label)}</span><b style="color:{"var(--a)" if hl else "#F4EFE6"}">{pct}%</b></div>'
                 f'<div style="height:22px;border-radius:12px;background:#1A1A23;overflow:hidden">'
                 f'<div style="height:100%;width:{pct}%;background:{c};border-radius:12px"></div></div></div>')
    return f'<div style="display:flex;flex-direction:column;gap:30px">{rows}</div>'


def bigstats(items):
    cells = "".join(
        f'<div style="padding:28px 30px;border-radius:26px;background:#15151D;border:1px solid #2C2C38">'
        f'<div style="font-family:\'Inter Display\';font-size:64px;font-weight:800;color:var(--a);line-height:1;letter-spacing:-.02em">{esc(b)}</div>'
        f'<div style="font-size:27px;color:#B8B2A8;margin-top:12px;line-height:1.3">{esc(s)}</div></div>'
        for b, s in items)
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">{cells}</div>'


def tabs_visual():
    def t(name, sub, hl=False):
        bg = "var(--a)" if hl else "#1A1A23"
        fg = "#0C0C10" if hl else "#F4EFE6"
        sb = "#3A2A20" if hl else "#9C978F"
        return (f'<div style="padding:24px 26px;border-radius:24px;background:{bg};border:1px solid #2C2C38">'
                f'<div style="font-size:34px;font-weight:800;color:{fg}">{esc(name)}</div>'
                f'<div style="font-size:25px;color:{sb};margin-top:6px;line-height:1.3">{esc(sub)}</div></div>')
    return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">'
            + t("Chat", "Bitta doimiy suhbat", True)
            + t("Tasks", "Vazifalar va “Needs input”")
            + t("Make", "Hujjat, jadval, slayd")
            + t("Sessions", "Ishlayotgan jarayonlar")
            + '</div>')


# 16-dek 16:00 — YANGILIK: 490 074 suhbat
POSTS.append(("81_490k-suhbat", "YANGILIK", [
    stat_cover("YANGILIK", "490 074", "Odamlar AI’dan *aslida* nima istaydi?",
               "Anthropic 180 davlatdagi Claude foydalanuvchilari bilan suhbatlashdi. Tarixdagi eng katta sifatli tadqiqot — asosiy xulosalar."),
    step("01", "Qanday *o‘tkazildi?*", "",
         bullets(["Suhbatni *Claude o‘zi* olib bordi — Anthropic Interviewer vositasi",
                  "~15 daqiqa, *9 ta ochiq savol*; 29-sentabr — 7-oktabr 2026",
                  "Free, Pro va Max foydalanuvchilari, ixtiyoriy qatnashish",
                  "Natijalar *10-dekabr* e’lon qilindi; 187 098 ta suhbat ochiq ma’lumot sifatida berildi"])
         + warn("Eslatma", "Qatnashchilar — ixtiyoriy Claude foydalanuvchilari, natija butun aholini to‘liq aks ettirmaydi.")),
    col('<div class="num">02</div><h2>Eng ko‘p <em>so‘ralgani</em></h2>',
        bars([("Xavfsizroq AI", 32, True), ("Ko‘proq imkoniyat: arzon narx, katta limit", 27, False)]),
        '<p class="body" style="font-size:31px">Xavfsiz AI — dunyoning <em>barcha 12 mintaqasida</em> top-3 talab ichida.</p>', gap=40),
    col('<div class="num">03</div><h2>“Menga foyda, <em>boshqalarga zarar</em>”</h2>',
        bigstats([("76%", "o‘z moliyasi haqidagi hikoyalar — ijobiy"),
                  ("82%", "boshqalarga ta’siri haqidagi hikoyalar — salbiy"),
                  ("74%", "talabalar: AI o‘z o‘qishimga yordam berdi"),
                  ("34%", "…lekin sinfdoshlarimga yordam berdi")]),
        '<p class="body" style="font-size:30px;color:#9C978F">Odamlar o‘z tajribasini yaxshi, boshqalarnikini yomon ko‘radi.</p>', gap=30),
    col('<div class="num">04</div><h2>Eng katta <em>xavotir</em></h2>',
        '<div style="font-family:\'Inter Display\';font-size:130px;font-weight:800;color:var(--a);line-height:1;letter-spacing:-.03em">215 038</div>',
        '<p class="body">kishi o‘zi so‘ralmasdan <em>AI’ga haddan tashqari bog‘lanib qolish</em> haqida gapirgan. Ularning <em>62%</em>i buni o‘zida yoki atrofida ko‘rgan.</p>', gap=30),
    tips("Mintaqaviy *farqlar*", [
        ("Boy davlatlar", "Ko‘proq “xavfsizroq AI” so‘raydi."),
        ("Kambag‘alroq davlatlar", "Ko‘proq “AI juda qimmat” deydi — narx va limit eng katta to‘siq."),
        ("Ish joylari", "Qo‘l mehnati va xizmat ko‘rsatish xodimlari — ko‘proq foyda; media, dizayn va san’at — ko‘proq zarar ko‘rgan."),
    ]),
    tips("Kreator uchun *xulosa*", [
        ("Bog‘lanib qolmang", "Claude — yordamchi. Asosiy g‘oya, ovoz va ta’m sizniki bo‘lsin."),
        ("O‘rganish rejimida so‘rang", "“Javobni berma, avval o‘zim o‘ylashim uchun savol ber” — fikrlash ko‘nikmasi saqlanadi."),
        ("Ishonch — sizning ustunligingiz", "Auditoriya AI’dan xavotirda: qayerda AI ishlatganingizni ochiq ayting."),
    ]),
    cta("AI — *qanday* ishlatishga bog‘liq", "Yarim million kishi bir narsada hamfikr: foyda bor, lekin nazorat ham kerak.",
        ["Saqlab qo‘ying", "Izohda yozing: AI’dan siz nima istaysiz?"]),
]))

# 16-dek 20:00 — YANGILIK/QO'LLANMA: Claude Duet sozlash
POSTS.append(("82_duet-sozlash", "YANGILIK", [
    cover("YANGILIK", "Claude Duet: *ertaga* jamoalarga yoqiladi",
          "17-dekabr Team tariflarida avtomatik ishga tushadi. Duet nima, qanday sozlanadi va nazoratni qo‘ldan bermaslik.",
          tabs_visual()),
    step("01", "Duet *nima?*", "Ishni siz so‘ramasdan boshlaydigan agent: pochta, kalendar va hujjatlaringizni kuzatadi, tayyor qoralamalar beradi.",
         bullets(["Har kuni *ertalabki brif*: xulosa va eng muhim ishlar",
                  "Bir necha soatda ulangan ilovalarni tekshiradi",
                  "Katta ishlar (slayd, jadval) *Make* bo‘limida tayyor bo‘ladi"])),
    col('<div class="num">02</div><h2>Kimga va <em>qayerda?</em></h2>',
        bullets(["*Pro, Max, Ultra* va *Team* — qo‘shimcha to‘lovsiz",
                 "iPhone, Android, Mac yoki *claude.ai/duet*",
                 "153 davlat; EEA, Buyuk Britaniya va Shveytsariyada hozircha yo‘q",
                 "Free tarifda ishlamaydi, Enterprise — yopiq beta"]),
        warn("Limit", "Duet fonda ishlaydi va *haftalik limitdan* sarflaydi. Limit tugasa, brif va tekshiruvlar to‘xtaydi."), gap=34),
    tips("Birinchi *10 daqiqa*", [
        ("Kiring", "claude.ai/duet yoki ilova → Claude akkauntingiz bilan."),
        ("Ilovalarni ulang", "Profil → Connections. Claude’da ulangan konnektorlar o‘zi o‘tadi."),
        ("Qoidalarni yozing", "Profil → Rules → Add a rule. Vazifa berishdan *oldin* qiling."),
        ("Brifni sozlang", "Chatda yozing: “Har ish kuni 8:00 da kunlik xulosa yubor.”"),
    ]),
    prompt_slide("3", "Xavfsiz qoida",
                 "Qoida qo‘sh: email yuborish, uchrashuvni bekor qilish yoki biror narsa sotib olishdan oldin har doim mendan so‘ra. Qoralamalarni saqlashing mumkin.",
                 "Duet to‘lovdan oldin baribir doim so‘raydi — hatto qoida bo‘lsa ham."),
    tips("Nazorat — *sizda*", [
        ("Qaror kartalari", "Muhim ish oldidan tavsiya bilan karta chiqadi: “Allow once” — faqat bir marta ruxsat."),
        ("Brauzerni topshirish", "Duet bulutdagi brauzerda ishlaydi. Parol/karta kiritishdan oldin boshqaruvni o‘zingiz oling."),
        ("Pauza", "“Pause all scheduled tasks” — brif va tekshiruvlarni to‘xtatadi, ma’lumot saqlanadi."),
    ]),
    col('<div class="num">05</div><h2>Team egalari: <em>17-dekabrgacha</em></h2>',
        path("Organization settings", "Products", "Claude Duet"),
        bullets(["*Enable now* — hozir yoqish yoki *Keep disabled* — o‘chiq qoldirish",
                 "Tanlamasangiz — *17-dekabr* o‘zi yoqiladi",
                 "A’zolarning chat, loyiha va Claude Code sessiyalariga kirishini ham shu yerda boshqarasiz"]), gap=34),
    tips("Duet *qilmaydi*", [
        ("Qo‘ng‘iroq va SMS", "Telefon qilmaydi, SMS yubormaydi."),
        ("Moliya", "Aksiya savdosi va hisoblar orasida pul o‘tkazish — ruxsat bilan ham yo‘q."),
        ("Xatolar", "Shoshilinch narsani o‘tkazib yuborishi mumkin — qoralamalarni doim tekshiring."),
    ]),
    cta("Kotib emas — *sherik*", "17-dekabr, 11:00 PT (Toshkentda 18-dek 00:00) — Anthropic’ning “Meet Claude Duet” vebinari, yozuvini keyin ko‘rish mumkin.",
        ["Saqlab qo‘ying", "Izohda yozing: Duet’ga qaysi ishni topshirardingiz?"]),
]))

# 17-dek 08:00 — QO'LLANMA: Claude bilan o'qish
POSTS.append(("83_oqish-konspekt", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Claude bilan *2 barobar tez* o‘rganing: 6 prompt",
          "Kitob, ma’ruza yoki video — konspekt, kartochka, test va mustahkam bilim.",
          exs("“Shu mavzuni tushuntir”",
              "“Meni 3 ta savol bilan sinab, xatolarimni tushuntir”")),
    col('<h2>Asosiy <em>qoida</em></h2>',
        '<p class="body">Claude o‘rniga o‘ylasa — <em>unutasiz</em>. Siz o‘ylab, Claude tekshirsa — <em>eslab qolasiz</em>.</p>',
        '<p class="body" style="color:#9C978F;font-size:31px">Anthropic’ning 490 ming kishilik so‘rovida ham asosiy xavotir — AI’ga haddan tashqari bog‘lanib qolish.</p>', gap=36),
    prompt_slide("1", "Aqlli konspekt",
                 "Bu matndan konspekt tuz: 5 ta asosiy g‘oya, har biriga 1 misol, atamalar lug‘ati va oxirida “bir jumlada xulosa”. Faqat matndagi ma’lumotdan foydalan: [matn/PDF]",
                 "PDF, rasm yoki ma’ruza transkriptini to‘g‘ridan-to‘g‘ri yuklang."),
    prompt_slide("2", "Feynman usuli",
                 "Men [mavzu]ni o‘z so‘zlarim bilan tushuntiraman. Bilimimdagi bo‘shliqlar va xatolarni top, lekin to‘g‘ri javobni darhol aytma — yo‘naltiruvchi savol ber.",
                 "Tushuntira olsangiz — demak, tushungansiz."),
    prompt_slide("3", "Test-trenajyor",
                 "[Mavzu] bo‘yicha 10 ta savol ber — bittadan. Har javobimdan keyin baho va qisqa izoh ber. Oxirida eng zaif 2 mavzumni ayt.",
                 "O‘zini sinash — eng samarali o‘rganish usullaridan biri."),
    prompt_slide("4", "Kartochkalar",
                 "Bu konspektdan 20 ta kartochka yasa: old tomoni — savol, orqa tomoni — qisqa javob. Jadval ko‘rinishida, Anki’ga import qilsa bo‘ladigan CSV formatda.",
                 "Har kuni 10 daqiqa takrorlash — uzoq muddatli xotira."),
    prompt_slide("5", "Oddiydan murakkabga",
                 "[Mavzu]ni 3 darajada tushuntir: 12 yoshli bolaga, talabaga va mutaxassisga. Har darajada bitta hayotiy misol bo‘lsin.",
                 "Qiyin mavzuga kirish uchun eng yaxshi start."),
    prompt_slide("6", "O‘quv reja",
                 "Men [maqsad]ni [muddat]da o‘rganmoqchiman, kuniga [vaqt] bor. Haftalik reja tuz: mavzu, manba turi, amaliy topshiriq va haftalik o‘z-o‘zini tekshirish.",
                 "Reja tayyor bo‘lsa — Claude Projects’ga saqlab, har kuni davom ettiring."),
    tips("Ehtiyot *bo‘ling*", [
        ("Manbani tekshiring", "Sana, raqam va iqtiboslarni asl manbada tekshiring — Claude ham xato qiladi."),
        ("Imtihonda halol bo‘ling", "Claude — repetitor, javob ko‘chiradigan vosita emas."),
    ]),
    cta("O‘rganish — *tezroq va chuqurroq*", "Bitta prompt bilan konspekt, test va kartochka — qolgani sizning mehnatingiz.",
        ["Saqlab qo‘ying va talaba do‘stingizga yuboring", "Izohda yozing: hozir nimani o‘rganyapsiz?"]),
]))

# 17-dek 12:00 — STARTAP: email marketing
POSTS.append(("84_email-marketing", "STARTAP", [
    cover("STARTAP", "Ochiladigan *email*: Claude bilan 5 ta prompt",
          "Yangi mijoz, aksiya yoki yangilik — xatni o‘qitadigan va sotadigan tuzilma.",
          chat_visual([("bot", "📩 Mavzu: Sizga 48 soat qoldi ⏳"),
                       ("me", "Ochdim — chegirmani olish kerakmi?"),
                       ("bot", "Ha! Mana havola 👇")])),
    tips("Yaxshi xat *tuzilmasi*", [
        ("Mavzu satri", "6–9 so‘z: foyda yoki qiziqish. Aldamchi bo‘lmasin."),
        ("Preheader", "Mavzudan keyingi qisqa satr — mavzuni davom ettiradi."),
        ("Bitta g‘oya", "Bir xat — bitta maqsad, bitta tugma (CTA)."),
        ("Shaxsiy ohang", "Ism bilan murojaat va “siz” haqida yozish, “biz” haqida emas."),
    ]),
    prompt_slide("1", "Mavzu satrlari",
                 "Mahsulot: [tavsif]. Auditoriya: [kim]. 10 ta email mavzu satri yoz: 3 tasi foyda, 3 tasi qiziqish, 2 tasi shoshilinchlik, 2 tasi savol. Har biriga preheader qo‘sh.",
                 "Eng yaxshi 2 tasini A/B test qiling."),
    prompt_slide("2", "Xush kelibsiz seriyasi",
                 "Yangi obunachilar uchun 3 ta xatlik seriya yoz: 1-kun tanishuv va sovg‘a, 3-kun foydali maslahat, 6-kun mahsulot taklifi. Har xat 120 so‘zdan oshmasin.",
                 "Avtomatik seriya — birinchi taassurotni sizsiz yaratadi."),
    prompt_slide("3", "Aksiya xati",
                 "[Chegirma] haqida xat yoz: muammo → yechim → dalil (mijoz fikri) → taklif → muddat. Tugma matni uchun 3 variant ber. Bo‘rttirma va yolg‘on va’da bo‘lmasin.",
                 "Muddat va shartlarni aniq yozing — ishonch shundan."),
    prompt_slide("4", "Qayta faollashtirish",
                 "3 oydan beri xat ochmagan obunachilarga qisqa, samimiy xat yoz: nima o‘zgardi, ular uchun foyda va “obunani to‘xtatish” tanlovi.",
                 "Faol bo‘lmaganlarni tozalash — yetkazib berish ko‘rsatkichini yaxshilaydi."),
    prompt_slide("5", "Natijani tahlil",
                 "Mana oxirgi 5 xatim statistikasi (mavzu, ochilish %, bosish %): [jadval]. Qaysi mavzu va tuzilma ishlayapti? Keyingi xat uchun 3 ta aniq tavsiya ber.",
                 "Raqamlarni jadval yoki CSV qilib yuklang."),
    tips("Qoidalar *va xatolar*", [
        ("Faqat ruxsat bilan", "Faqat obuna bo‘lganlarga yozing va har xatda “obunani bekor qilish” havolasi bo‘lsin."),
        ("Spam so‘zlar", "KATTA HARFLAR, “BEPUL!!!” va ko‘p undov — spam papkaga tushiradi."),
        ("Telefonda tekshiring", "Ko‘pchilik xatni telefonda o‘qiydi: qisqa abzats, katta tugma."),
    ]),
    cta("Email — *o‘zingizning* kanalingiz", "Algoritm o‘zgarsa ham, obunachilar ro‘yxati sizda qoladi.",
        ["Saqlab qo‘ying", "Izohda yozing: biznesingizda email ishlatasizmi?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build9"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
