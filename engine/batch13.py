"""13-partiya: 20-dek 08:00, 12:00, 16:00, 20:00."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []


def col(*parts, gap=40):
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">' + "".join(parts) + '</div>'


def hd(n, t):
    return f'<div class="num">{n}</div><h2>{rich(t)}</h2>'


def pb(t, style=""):
    return f'<p class="body"{style}>{rich(t)}</p>'


def bigstats(items):
    cells = "".join(
        f'<div style="padding:30px 30px;border-radius:24px;background:#15151D;border:1px solid #2C2C38">'
        f'<div style="font-family:\'Inter Display\';font-size:72px;font-weight:800;letter-spacing:-.03em;color:var(--a);line-height:1">{esc(n)}</div>'
        f'<div style="font-size:29px;font-weight:600;color:#C9C3B9;margin-top:14px;line-height:1.3">{esc(t)}</div></div>'
        for n, t in items)
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{cells}</div>'


def groups(rows):
    """[(guruh nomi, [nomlar...]), ...] -> nomlar chiplari guruhlab."""
    out = '<div style="display:flex;flex-direction:column;gap:26px">'
    for i, (g, names) in enumerate(rows):
        chips_ = "".join(
            f'<span style="padding:12px 20px;border-radius:14px;background:{"var(--a)" if i == 0 else "#1A1A22"};'
            f'border:1px solid {"transparent" if i == 0 else "#2E2E3A"};font-size:28px;font-weight:700;'
            f'color:{"#0C0C10" if i == 0 else "#F4EFE6"}">{esc(n)}</span>' for n in names)
        out += (f'<div><div style="font-size:25px;font-weight:700;color:#9C978F;margin-bottom:12px;letter-spacing:.04em">{esc(g)}</div>'
                f'<div style="display:flex;flex-wrap:wrap;gap:10px">{chips_}</div></div>')
    return out + '</div>'


def two_cols(lt, litems, rt, ritems):
    def box(t, items, good):
        c = "#9BE15D" if good else "#FF7A7A"
        mk = "✓" if good else "✕"
        li = "".join(f'<div style="display:flex;gap:14px;font-size:30px;line-height:1.35;color:#E9E1CF;font-weight:500">'
                     f'<b style="color:{c};flex:none">{mk}</b><span>{rich(x)}</span></div>' for x in items)
        return (f'<div style="flex:1;padding:30px 28px;border-radius:24px;background:#15151D;border:1px solid #2C2C38;display:flex;flex-direction:column;gap:20px">'
                f'<div style="font-size:34px;font-weight:800;color:{c}">{esc(t)}</div>{li}</div>')
    return f'<div style="display:flex;gap:18px">{box(lt, litems, True)}{box(rt, ritems, False)}</div>'


def keys(rows):
    """[(klavish, nima qiladi), ...] -> klaviatura tugmalari jadvali."""
    out = '<div style="display:flex;flex-direction:column;gap:16px">'
    for ks, t in rows:
        caps = '<span style="color:#8C8A93;font-weight:700;font-size:30px">+</span>'.join(
            f'<span style="padding:14px 20px;border-radius:14px;background:#22222C;border:1px solid #3A3A48;border-bottom-width:5px;'
            f'font-size:29px;font-weight:700;white-space:nowrap">{esc(k)}</span>' for k in ks)
        out += (f'<div style="display:flex;flex-direction:column;gap:16px;padding:24px 28px;border-radius:22px;background:#15151D;border:1px solid #2C2C38">'
                f'<div style="font-size:33px;font-weight:600;color:#E9E1CF">{rich(t)}</div>'
                f'<div style="display:flex;gap:12px;align-items:center">{caps}</div></div>')
    return out + '</div>'


# 20-dek 08:00 — YANGILIK: Quick write + o'zbekcha diktovka
POSTS.append(("96_quick-write-ovoz", "YANGILIK", [
    cover("YANGILIK", "Endi yozmang — *gapiring*: matnni Claude teradi",
          "17-dekabr, beta: “Quick write” kompyuterdagi deyarli har qanday ilovada ovozni matnga aylantiradi. Bepul tarifda ham.",
          chat_visual([("me", "Uchrashuv soat 3 da, yo‘q, 4 da bo‘lsin"),
                        ("ai", "Uchrashuv soat 4 da bo‘lsin.")])),
    step("01", "Bu *nima*?",
         "Telegram, pochta yoki brauzerda kursorni qo‘yasiz, tugmani bosib turib gapirasiz — matn o‘sha joyda paydo bo‘ladi. Claude takror va tuzatishlarni tozalaydi.",
         bullets(["*Mac, Windows, Linux* (X11) — Claude desktop ilovasi",
                  "Tariflar: *Free, Pro, Max, Ultra*",
                  "Team va Enterprise — hozircha *yo‘q*"])),
    col(hd('02', "*O‘zbekcha* ham bor"),
        pb("Diktovka tillari 23 tadan *60 taga* ko‘paydi. Rasmiy ro‘yxatda o‘zbek, qozoq, rus va turk tillari bor — barcha tariflarda."),
        two_cols("Diktovka: o‘zbekcha bor", ["Gapirasiz — *matn* chiqadi", "Telefonda ham: chatdagi *mikrofon*", "Ingliz tilidan boshqasi — *beta*"],
                 "Ovozli suhbat: hali yo‘q", ["Voice mode 50 tilda, lekin *o‘zbekchasiz*", "Telefondagi *jonli tarjima* ham shu 50 tilda"]), gap=34),
    col(hd('03', "Qanday *yoqiladi*"),
        path("Settings", "Desktop app", "Quick write", "Dictate anywhere"),
        bullets(["Ilovani yangilang: versiya *19.28495.0* yoki yangiroq",
                 "Mac: *Microphone* va *Accessibility* ruxsatini bering (macOS 14+)",
                 "Ish kompyuterida admin ruxsati kerak bo‘lishi mumkin"]),
        pb("Eski ko‘rinishda: Settings → System.", ' style="font-size:30px;color:#9C978F"'), gap=38),
    col('<h2 style="font-size:64px">' + rich("3 ta *tugma* (Windows)") + '</h2>',
        keys([(["O‘ng Ctrl"], "*Diktovka:* bosib turing va gapiring"),
              (["O‘ng Ctrl", "O‘ng Shift"], "*Topshiriq:* “muloyim rad javobi yoz”"),
              (["O‘ng Alt"], "*Yozma topshiriq* — gapirish noqulay joyda"),
              (["Esc"], "Bekor qilish")]),
        pb("Mac: o‘ng Command · o‘ng Command + o‘ng Option · o‘ng Option.", ' style="font-size:30px;color:#9C978F"'), gap=30),
    tips("Kreator uchun *3 usul*", [
        ("Izohga javob", "Izohni belgilang va ayting: “samimiy, 2 gapli javob yoz”."),
        ("Ssenariy qoralamasi", "G‘oyani og‘zaki aytib chiqing. Bitta yozuv — *2 daqiqagacha*, keyin tugmani qayta bosing."),
        ("Brend nomlari", "Sozlamadagi *Words to recognize* ga ismlar, brendlar va atamalarni qo‘shing — xato kamayadi."),
    ]),
    col(hd('04', "Bilib *qo‘ying*"),
        bullets(["Parol maydoni va *terminalda* ishlamaydi",
                 "Tozalangan diktovka va topshiriqlar tarif *limitidan* sarflanadi",
                 "Faqat tugma bosilganda eshitadi, skrinshot olmaydi",
                 "Audio *saqlanmaydi*, tozalangan matn esa saqlanadi"]),
        warn("O‘chirish yo‘li", "Settings → Privacy → Your data → Quick write → Manage. Maxfiy ma’lumotni baribir ovoz bilan aytmang."), gap=34),
    cta("Bugun *sinab* ko‘ring", "Bitta uzun xabarni yozmang — gapirib yuboring va qancha vaqt ketganini solishtiring.",
        ["Yuborishdan oldin matnni *o‘qib chiqing*: o‘zbekcha hali beta", "Izohda yozing: o‘zbekchani qanchalik to‘g‘ri tushundi?"]),
]))

# 20-dek 12:00 — MONTAJ: podkast
POSTS.append(("97_podkast-montaj", "MONTAJ", [
    cover("MONTAJ", "1 soatlik podkastni *Claude + FFmpeg* bilan montaj qiling",
          "Shovqin, jimlik, ortiqcha gaplar va ovoz balandligi: 4 ta tayyor buyruq va 3 prompt. Dasturlar bepul.",
          chat_visual([("me", "58 daqiqa yozuv, ortiqchasi ko‘p"),
                        ("ai", "Kesiladigan joylar ro‘yxati tayyor ✓")])),
    tips("Butun *zanjir*", [
        ("Tozalash", "Past gumburlash va fon shovqinini olib tashlaymiz."),
        ("Kesish", "Claude transkriptdan ortiqcha joylarni topadi, FFmpeg kesadi."),
        ("Zichlash", "Uzun jimliklar avtomatik qisqaradi."),
        ("Balandlik", "Apple tavsiyasi: *−16 LUFS* atrofida."),
    ]),
    col(hd('01', "*Shovqinni* tozalash"),
        code("ffmpeg -i podkast.wav -af\n\"highpass=f=80,afftdn=nf=-25\"\ntoza.wav", 34),
        bullets(["*highpass=f=80* — stol urilishi, gumburlash",
                 "*afftdn* — konditsioner va kompyuter shovqini",
                 "Ovoz “suv ostida”dek chiqsa, −25 o‘rniga *−35* yozing"]),
        pb("Buyruqni bitta qatorda yozing.", ' style="font-size:30px;color:#9C978F"'), gap=34),
    prompt_slide("1", "Nimani *kesamiz*?",
                 "Mana podkast transkripti, vaqt belgilari bilan: [SRT]. Takror, mavzudan chetga chiqish va bo‘sh gaplarni top. Jadval ber: boshlanish va tugash (soniyada), sabab, ishonch darajasi. Mazmunni o‘zgartiradigan joyni kesma.",
                 "Transkript: Whisper yoki ElevenLabs. Har bir kesikni o‘zingiz eshitib tasdiqlang."),
    col(hd('02', "Tanlangan joylarni *kesish*"),
        code("ffmpeg -i toza.wav -af\n\"aselect='not(between(t,185,212)\n+between(t,940,1005))',\nasetpts=N/SR/TB\" kesilgan.wav", 31),
        pb("*between(t,185,212)* — 185-soniyadan 212-soniyagacha olib tashlash. Yana joy bo‘lsa, *+between(...)* qo‘shing."),
        pb("Prompt 2: “Tasdiqlagan jadvalimdan shu buyruqni tuzib ber”.", ' style="font-size:31px;color:#9C978F"'), gap=34),
    col(hd('03', "Jimlikni *qisqartirish*"),
        code("ffmpeg -i kesilgan.wav -af\n\"silenceremove=stop_periods=-1:\nstop_duration=1.2:\nstop_silence=0.4:\nstop_threshold=-40dB\" zich.wav", 32),
        pb("Uzun jimlik 0,4 soniyaga tushadi. Gap oxiri yeyilsa, *−50dB* qo‘ying."),
        warn("Video podkast bo‘lsa", "Bu usul faqat ovozni kesadi — tasvir mos kelmay qoladi. Videoni shu ro‘yxat bo‘yicha montaj dasturida kesing."), gap=24),
    col(hd('04', "Balandlik va *eksport*"),
        code("ffmpeg -i zich.wav -af\nloudnorm=I=-16:TP=-1.5:LRA=11\n-ar 48000 -c:a aac -b:a 128k\npodkast_final.m4a", 32),
        bullets(["Apple: *−16 LKFS* (±1), cho‘qqi −1 dB dan oshmasin",
                 "Natija: hamma epizod bir xil balandlikda eshitiladi"]),
        pb("Prompt 3: “Shu 4 buyruqni papkadagi barcha .wav uchun bitta .bat skript qil”.", ' style="font-size:31px;color:#9C978F"'), gap=34),
    cta("4 buyruq — *tayyor* epizod", "Asl faylni hech qachon o‘chirmang: har qadam yangi fayl yaratadi, xatoni qaytarish oson.",
        ["Saqlab qo‘ying", "Izohda yozing: podkastda sizni eng ko‘p nima bezovta qiladi?"]),
]))

# 20-dek 16:00 — QIZIQARLI: Claude Conjectures
POSTS.append(("98_claude-conjectures", "QIZIQARLI", [
    stat_cover("QIZIQARLI", "270", "Claude topgan *taxminlar* — olimlarga ochiq",
               "17-dekabr: Anthropic “Claude Conjectures” katalogini ochdi va taxminlarni laboratoriyada tekshirishga $100 mln gacha grant ajratdi."),
    step("01", "Bu *nima*?",
         "Minglab Claude agenti taxminan ikki oy ochiq DNK va oqsil bazalarini o‘rgandi. Claude bir o‘qishda 64 000 tagacha DNK harfini ko‘ra oladi.",
         bullets(["O‘n minglab nomzod → *270 taxmin*",
                  "Har birida dalil va tekshirish yo‘li bor",
                  "Hammaga ochiq: *conjectures.claude.com*"])),
    tips("Eng *qiziq* taxminlar", [
        ("Akula qanday hid biladi?", "Hid retseptorlarining ko‘pi e’tibordan chetda qolgan oilaga mansub bo‘lishi mumkin. Chikago universiteti *tekshirmoqda*."),
        ("Kolibri immuniteti", "Virusli hujayralarni yo‘q qiladigan CD8 T‑hujayralarini butunlay yo‘qotgan bo‘lishi mumkin."),
        ("Qo‘shoyoqlar ham bor", "Ba’zi qo‘shoyoqlarda boshqa sutemizuvchilarda bor T-hujayra turi yo‘q bo‘lishi mumkin."),
    ]),
    col(hd('02', "Taxmin ≠ *kashfiyot*"),
        bigstats([("270", "katalogdagi jami taxmin"),
                  ("4", "tajribada dastlabki tasdiq olgan"),
                  ("18", "hozir tekshirilmoqda"),
                  ("248", "tekshiruvi hali boshlanmagan")]),
        pb("Katalogdan o‘zimiz sanadik (18-dekabr holati). 4 ta tajribani Anthropic *o‘zi* o‘tkazgan — mustaqil tasdiq hali yo‘q.",
           ' style="font-size:31px;color:#B9B4AB"'), gap=34),
    col(hd('03', "Grant *kimga*?"),
        bullets(["Har loyihaga *$120 000* pul + *$100 000* Claude krediti",
                 "Universitet yoki notijorat tashkilot olimlari",
                 "Claude *Team* yoki *Enterprise* orqali kirish kerak",
                 "Ko‘rib chiqish yanvarning *birinchi haftasidan*, qat’iy muddat yo‘q"]),
        warn("Muhim shart", "Natijani 6 oy ichida ochiq e’lon qilish kerak — taxmin tasdiqlanmagan bo‘lsa ham."), gap=38),
    tips("Bizga *saboq*", [
        ("Ko‘p variant", "Claude’dan bitta “zo‘r g‘oya” emas, 30 ta nomzod so‘rang."),
        ("Alohida tekshiruvchi", "Yangi suhbatda boshqa Claude g‘oyalarni rad etishga harakat qilsin."),
        ("Saralash — odamda", "Oxirgi tanlov va haqiqiy sinov sizda qoladi."),
    ]),
    prompt_slide("✓", "G‘oya *saralagichi*",
                 "Mana 30 ta g‘oyam: [ro‘yxat]. Sen qattiq tanqidchisan: har birini rad etishga harakat qil. Omon qolgan 5 tasi uchun dalil, eng zaif joyi va 1 haftada 100 dollargacha tekshirish yo‘lini yoz.",
                 "Anthropic usulining kichik nusxasi: ko‘p nomzod → tekshiruv → sinov."),
    cta("AI taxmin qiladi — *olim* tekshiradi", "Kashfiyotga hali uzoq, lekin savollar ro‘yxati endi hammaga ochiq.",
        ["Biolog do‘stingizga yuboring — grant ham bor", "Izohda yozing: AI bilan qaysi sohada kashfiyot kutyapsiz?"]),
]))

# 20-dek 20:00 — FOYDALI: yangi yil savdosi
POSTS.append(("99_yangi-yil-savdosi", "FOYDALI", [
    cover("FOYDALI", "Yangi yilgacha *11 kun*: savdo uchun 6 prompt",
          "Taklif, kontent-reja, eski mijozlar, stories va yanvar rejasi — hammasini Claude bilan bitta kechada tayyorlang.",
          chat_visual([("me", "Bayram aksiyasiga kech qoldimmi?"),
                        ("ai", "11 kun bor — bugun taklifdan boshlaymiz ✓")])),
    prompt_slide("1", "Bayram *taklifi*",
                 "Biznesim: [nima sotaman, narx, foyda foizi]. Yangi yil uchun 3 ta taklif tuz: sovg‘a to‘plami, bonus va muddatli chegirma. Har birida foydam qancha qolishini hisobla va eng xavfsizini tavsiya qil.",
                 "Avval hisob, keyin e’lon: katta chegirma zarar keltirishi mumkin."),
    prompt_slide("2", "11 kunlik *reja*",
                 "Taklifim: [taklif]. 21–31-dekabr uchun kunlik reja tuz: har kuni 1 post mavzusi va 3 ta stories. Ketma-ketlik: qizitish, taklif, mijoz fikrlari, oxirgi imkoniyat. 31‑dekabr — faqat tabrik.",
                 "Kanal, Instagram va Reels uchun alohida ustun so‘rang."),
    prompt_slide("3", "Eski *mijozlar*",
                 "Oldin xarid qilgan mijozga 3 ta qisqa xabar yoz: 1) minnatdorchilik va tabrik, 2) faqat doimiy mijozlar uchun taklif, 3) yumshoq eslatma. Har biri 300 belgigacha, samimiy, bosimsiz.",
                 "Faqat sizga yozgan yoki rozilik bergan mijozlarga yuboring — spam emas."),
    prompt_slide("4", "Sovg‘a *qo‘llanmasi*",
                 "Mahsulotlarim: [ro‘yxat, narxlar]. “Kimga nima sovg‘a qilish” karuseli uchun 7 slayd matni yoz: onaga, otaga, do‘stga, hamkasbga, bolaga. Har slaydda 1 mahsulot, 1 sabab va narx.",
                 "Odamlar saqlaydigan va do‘stiga yuboradigan format."),
    prompt_slide("5", "Savol va *e’tirozlar*",
                 "Bayram oldi mijozlar beradigan 10 ta savolni yoz (yetkazish, qaytarish, qadoq, to‘lov) va har biriga 2 gapli javob tayyorla. Bilmagan ma’lumoting o‘rniga [to‘ldiring] deb yoz.",
                 "Javoblarni Telegram’da tez javob qilib saqlang."),
    prompt_slide("6", "Yanvar *ko‘prigi*",
                 "Dekabrda xarid qilganlar uchun yanvar rejasini tuz: rahmat xabari, fikr so‘rash, foydalanish maslahati va ikkinchi xarid uchun sabab. 4 hafta, haftasiga 1 xabar.",
                 "Bayramdan keyin savdo tushadi — tayyor reja uni yumshatadi."),
    cta("Halol aksiya — *uzoq* savdo", "Soxta “eski narx” va “oxirgi 2 ta qoldi” ishonchni yo‘qotadi. Haqiqiy muddat va haqiqiy chegirma yozing.",
        ["Bugun: 1 va 2-prompt. Ertaga: birinchi post", "Izohda yozing: nima sotasiz? Taklif g‘oyasini birga o‘ylaymiz"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build13"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
