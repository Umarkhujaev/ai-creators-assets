"""7-partiya: 14-dek 16:00, 20:00; 15-dek 08:00, 12:00."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []


def col(*parts, gap=40):
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">' + "".join(parts) + '</div>'


def quote(text, who):
    return (f'<div class="card" style="padding:32px 40px;position:relative">'
            f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:96px;line-height:.55;color:var(--a);margin-bottom:6px">“</div>'
            f'<p style="font-size:37px;line-height:1.36;color:#F4EFE6;font-weight:600">{rich(text)}</p>'
            f'<div style="margin-top:20px;font-size:28px;color:#9C978F;font-weight:600">— {esc(who)}</div></div>')


def chips(items):
    return '<div style="display:flex;gap:16px;flex-wrap:wrap">' + "".join(
        f'<div style="padding:16px 26px;border-radius:18px;border:2px solid var(--a);font-size:30px;font-weight:800;color:{"#0C0C10" if hl else "#F4EFE6"};background:{"var(--a)" if hl else "transparent"}">{esc(t)}</div>'
        for t, hl in items) + '</div>'


# 14-dek 16:00 — YANGILIK: Amodei TIME yil odami + 60 Minutes
POSTS.append(("61_amodei-yil-odami", "YANGILIK", [
    cover("YANGILIK", "Dario Amodei — TIME’ning *2026-yil odami*",
          "Anthropic rahbari jurnalning eng mashhur unvonini oldi, so‘ng 60 Minutes’da katta intervyu berdi. Asosiylari va tahlil.",
          chips([("TIME · 10-DEK", True), ("60 MINUTES · 13-DEK", False)])),
    step("01", "Nima *bo‘ldi?*", "10-dekabr: TIME jurnali Anthropic bosh direktori Dario Amodei’ni *2026-yil odami* deb e’lon qildi.",
         bullets(["TIME bosh muharriri uni “bu shiddatli davrning *muallifi*” deb atadi",
                  "Sabab: AI’ni yaratib, bir paytda poygada o‘zini *“hakam”* qilib qo‘ygan rahbar",
                  "Bu Anthropic 19-noyabrda Nasdaq birjasiga chiqqanidan keyin bo‘ldi"])),
    step("02", "Amodei *kim?*", "",
         bullets(["43 yosh, San-Fransiskoda tug‘ilgan",
                  "Princeton: biofizika va hisoblash neyrologiyasi bo‘yicha *PhD*",
                  "Avval OpenAI’da tadqiqot bo‘yicha *vitse-prezident*",
                  "Anthropic hammuassisi — Claude ortidagi asosiy shaxs"])),
    step("03", "60 Minutes: *nima haqida?*", "13-dekabr, CBS. Muxbir — Ross Douthat. Suhbat Anthropic’ning San-Fransiskodagi ofisida yozilgan.",
         bullets(["AI juda xavfli bo‘lishidan oldin *kim to‘xtatadi?*",
                  "Jamiyat AI’ga qancha *kuch* berishi kerak?",
                  "Razvedka va mudofaa bilan hamkorlik, AI poygasi"])),
    col('<div class="num">04</div><h2>Claude haqida <em>eng qiziq gap</em></h2>',
        quote("Kompaniya qarorlari bo‘yicha Claude’dan maslahat so‘rayman. U deyarli har doim *afzallik va kamchiliklar ro‘yxatini* beradi.",
              "Dario Amodei, CBS parchasi"),
        '<p class="body" style="font-size:33px">Ya’ni Claude qaror <em>bermaydi</em> — qarorni aniqroq ko‘rishga yordam beradi.</p>', gap=32),
    col('<div class="num">05</div><h2>Xavotir va <em>va’da</em></h2>',
        quote("Odamlarning *tanlov erkinligini* olib qo‘yadigan, nima qilishni buyuradigan model o‘qitmoqchi emasmiz.", "Dario Amodei"),
        quote("Keyingi avlod modelni *xavfsiz* qura olishimizga ishonmasak — uni qurmasligimiz kerak.", "Dario Amodei"), gap=28),
    col('<div class="num">06</div><h2>Bizga <em>nima?</em></h2>',
        bullets(["AI endi faqat texnologiya emas — *siyosat va jamiyat* mavzusi",
                 "Claude falsafasi: oxirgi qaror *sizda*, AI variantlarni ochadi",
                 "Anthropic xavfni ochiq gapiryapti — 10-dekabrdagi xavf hisoboti ham shuning davomi"]),
        warn("Bugun 20:00 da", "Claude bilan to‘g‘ri qaror qabul qilish: Amodei usulidagi 5 ta tayyor prompt."), gap=36),
    cta("AI davrining *yuzi*", "Claude’ni yaratgan odam endi dunyoning eng muhim shaxslari qatorida.",
        ["Saqlab qo‘ying", "Izohda yozing: AI rivojini kim nazorat qilishi kerak?"]),
]))

# 14-dek 20:00 — FOYDALI: Claude bilan qaror qabul qilish
POSTS.append(("62_qaror-qabul-qilish", "FOYDALI", [
    cover("FOYDALI", "Claude bilan *to‘g‘ri qaror* qabul qilish: 5 prompt",
          "Dario Amodei ham shunday qiladi: Claude’dan javob emas, *variantlar tahlilini* so‘raydi. Ish, biznes va hayotiy tanlovlar uchun.",
          chat_visual([("me", "Ishdan ketib, o‘z biznesimni ochsammi?"),
                       ("bot", "Qaror sizniki. Keling, avval 5 ta savol bilan vaziyatni aniqlaymiz…")])),
    col('<h2>Oltin <em>qoida</em></h2>',
        '<p class="body">Claude’dan <em>“nima qilay?”</em> deb emas, <em>“qanday o‘ylay?”</em> deb so‘rang. Kontekst qancha ko‘p bo‘lsa, tahlil shuncha aniq.</p>',
        exs("“Ishdan ketaymi?”",
            "“Ishda qolish va biznes ochishni 5 mezon bo‘yicha solishtir. Vaziyatim: …”")),
    prompt_slide("1", "Avval savol bersin",
                 "Men qaror qabul qilyapman: [qaror]. Vaziyatim: [pul, vaqt, oila, tajriba]. Maslahat berishdan oldin menga 5 ta aniqlashtiruvchi savol ber.",
                 "Shu bitta jumla javob sifatini keskin oshiradi."),
    prompt_slide("2", "Vaznli jadval",
                 "Variantlar: A — [..], B — [..]. Men uchun muhim mezonlarni taklif qil, har biriga 1–5 vazn qo‘yishimni so‘ra, so‘ng jadvalda umumiy ballni hisobla.",
                 "Vaznni *o‘zingiz* qo‘ying — Claude faqat hisoblaydi."),
    prompt_slide("3", "Pre-mortem",
                 "Tasavvur qil: 1 yildan keyin bu qaror muvaffaqiyatsiz bo‘ldi. Eng ehtimolli 5 sababni yoz va har biriga hozirdan qilsa bo‘ladigan himoya chorasini ber.",
                 "Xavfni oldindan ko‘rish — eng arzon sug‘urta."),
    prompt_slide("4", "Raqib advokat",
                 "Men A variantga moyilman. Sen B variant tarafdori bo‘l va uni eng kuchli dalillar bilan himoya qil. Menga yoqishiga qarama.",
                 "Faqat tasdiq izlasangiz, tahlil foydasiz bo‘ladi."),
    prompt_slide("5", "10 · 10 · 10",
                 "Bu qarorning oqibatini 3 muddatda tahlil qil: 10 daqiqadan, 10 oydan va 10 yildan keyin nima o‘zgaradi va men qanday his qilaman?",
                 "Qisqa muddatli qo‘rquvni uzoq muddatli foydadan ajratadi."),
    tips("Ehtiyot *bo‘ling*", [
        ("Xolislik so‘rang", "“Meni maqtama, kamchiliklarni ochiq ayt” deb qo‘shing — AI ham ba’zan yoqimli javobga moyil."),
        ("Raqamlarni tekshiring", "Narx, foiz, daromad — Claude taxmin qilishi mumkin, manbani o‘zingiz ko‘ring."),
        ("Mutaxassis o‘rnini bosmaydi", "Sog‘liq, huquq va katta pul qarorlarida — albatta mutaxassis bilan."),
    ]),
    cta("Qaror — *sizniki*", "Amodei aytganidek: “Oxir-oqibat tanlov — sizning tanlovingiz.” Claude esa uni aniqroq ko‘rishga yordam beradi.",
        ["Saqlab qo‘ying", "Izohda yozing: hozir qanday qaror oldida turibsiz?"]),
]))


def cv_mock():
    bar = lambda w, c="#2E2E3A", h=16: f'<div style="height:{h}px;width:{w}%;border-radius:8px;background:{c}"></div>'
    return ('<div style="align-self:flex-start;width:480px;padding:28px;border-radius:28px;background:#15151C;border:1px solid #2E2E3A;display:flex;flex-direction:column;gap:16px">'
            '<div style="display:flex;gap:20px;align-items:center"><div style="width:84px;height:84px;border-radius:50%;background:var(--a)"></div>'
            '<div style="flex:1;display:flex;flex-direction:column;gap:12px">' + bar(80, "#F4EFE6", 20) + bar(55) + '</div></div>'
            + bar(100) + '<div style="display:flex;gap:10px">' + "".join(
                f'<span style="padding:8px 16px;border-radius:12px;background:rgba(183,156,255,.15);color:var(--a);font-size:22px;font-weight:800">{t}</span>'
                for t in ["+300%", "SMM", "Reels"]) + '</div>' + bar(70) + '</div>')


# 15-dek 08:00 — QO'LLANMA: rezyume
POSTS.append(("63_rezyume-cv", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Ishga oladigan *rezyume* — Claude bilan bir kechada",
          "Vakansiya tahlili, yutuqni raqam bilan yozish, moslashtirish, cover letter va sinov intervyu — 5 ta tayyor prompt.",
          cv_mock()),
    step("01", "Nega rezyume *javobsiz* qoladi?", "",
         bullets(["Hamma vakansiyaga *bir xil* CV yuboriladi",
                  "Vazifalar yoziladi — *natijalar* emas",
                  "Vakansiyadagi kalit so‘zlar yo‘q — saralash dasturi (ATS) o‘tkazib yubormaydi",
                  "3–4 sahifa: HR o‘qishga ulgurmaydi"])),
    prompt_slide("1", "Vakansiyani o‘qish",
                 "Mana vakansiya matni: [matn]. Undan ajrat: 1) asosiy 5 talab, 2) kalit so‘z va ko‘nikmalar, 3) yashirin talablar — qanday odam izlashyapti. Jadval qil.",
                 "Rezyumeni shu jadvalga qarab yozasiz."),
    col('<div class="num">02</div><h2>Yutuqni <em>raqam bilan</em> yozing</h2>',
        '<div class="card" style="padding:30px 36px"><div class="tag" style="margin-bottom:12px">FORMULA</div><p style="font-size:36px;line-height:1.4;color:#F4EFE6;font-weight:600"><em>Natija</em> + <em>raqam</em> + <em>qanday qildim</em></p></div>',
        exs("“Ijtimoiy tarmoqlarni yuritdim”",
            "“6 oyda Instagram obunachilarini 2 000 dan 9 000 ga oshirdim — haftasiga 4 ta Reels va kontent-reja orqali”"), gap=34),
    prompt_slide("2", "Tajribani qayta yozish",
                 "Mana ish tajribam oddiy so‘zlar bilan: [matn]. Har bandni “natija + raqam + qanday qildim” formulasida qayta yoz. Raqam yetishmasa — o‘ylab topma, menga savol ber.",
                 "“O‘ylab topma” — eng muhim qism."),
    prompt_slide("3", "Vakansiyaga moslash",
                 "Rezyumem: [matn]. Vakansiya: [matn]. Rezyumeni shu vakansiyaga moslashtir: kalit so‘zlarni tabiiy qo‘sh, keraksizini olib tashla, 1 sahifaga sig‘dir. O‘zgarishlarni alohida ro‘yxatda ko‘rsat."),
    prompt_slide("4", "Qo‘shimcha xat",
                 "Shu vakansiya uchun 150 so‘zli cover letter yoz: nega aynan shu kompaniya, mening 2 ta eng mos yutug‘im va aniq taklif. Shablon iboralarsiz.",
                 "Kompaniya sayti yoki postidan 1 ta faktni qo‘shing — xat “jonli” bo‘ladi."),
    prompt_slide("5", "Sinov intervyu",
                 "Sen shu kompaniyaning HR menejerisan. Menga 8 ta intervyu savolini birma-bir ber. Har javobimdan keyin 10 balllik baho va 1 ta yaxshilash maslahatini ayt.",
                 "Telefonda *ovozli rejimda* mashq qiling — haqiqiy intervyuga o‘xshaydi."),
    col('<h2>Chiroyli <em>fayl</em> qilish</h2>',
        '<p class="body">Matn tayyor bo‘lgach, Claude’dan uni hujjat qilib berishni so‘rang — Word yoki PDF sifatida yuklab olasiz.</p>',
        code("“Rezyumeni 1 sahifali, toza dizaynli\nhujjat qilib ber: Word va PDF”", 32),
        warn("Halollik va xavfsizlik", "O‘ylab topilgan yutuq yozmang — intervyuda albatta so‘rashadi. Pasport raqami kabi ortiqcha shaxsiy ma’lumotni CV’ga ham, chatga ham kiritmang."), gap=30),
    cta("Bitta CV emas — *har vakansiyaga* bitta", "Moslashtirilgan rezyume 10 daqiqa oladi, lekin javob ehtimolini keskin oshiradi.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi lavozimga ariza topshiryapsiz?"]),
]))


def phone_sub():
    return ('<div style="align-self:flex-start;width:300px;height:360px;border-radius:40px;border:3px solid #2E2E3A;background:linear-gradient(160deg,#1C1C25,#0E0E14);position:relative;overflow:hidden">'
            '<div style="position:absolute;left:0;right:0;bottom:110px;text-align:center;font-family:\'Inter Display\';font-weight:900;font-size:36px;line-height:1.15;color:#fff;text-shadow:0 0 6px #000,0 3px 0 #000">BU USUL<br><span style="color:var(--a)">ISHLAYDI</span></div>'
            '<div style="position:absolute;left:24px;right:24px;bottom:26px;height:60px;border-radius:16px;border:2px dashed #3A3A48;display:flex;align-items:center;justify-content:center;font-size:20px;color:#6E6A63;font-weight:700">izoh va tugmalar zonasi</div></div>')


# 15-dek 12:00 — MONTAJ: Reels subtitr
POSTS.append(("64_reels-subtitr", "MONTAJ", [
    cover("MONTAJ", "Reels’ga *chiroyli subtitr*: Claude + FFmpeg",
          "Transkript → tuzatish → SRT → videoga yopishtirish. Bepul vositalar bilan, o‘zbek tilida.",
          phone_sub()),
    tips("Butun *zanjir*", [
        ("Transkript", "Whisper (bepul) yoki ElevenLabs Speech-to-Text — ovozni vaqtli matnga."),
        ("Tuzatish", "Claude imlo, atama va o‘/g‘ harflarini to‘g‘rilaydi."),
        ("Reels formati", "Claude matnni qisqa, o‘qilishi oson bloklarga bo‘ladi."),
        ("Yopishtirish", "FFmpeg bitta buyruq bilan subtitrni videoga “kuydiradi”."),
    ]),
    col('<div class="num">01</div><h2>Transkript <em>olish</em></h2>',
        '<p class="body" style="font-size:34px">Whisper — kompyuterda ishlaydigan bepul dastur. Python va FFmpeg o‘rnatilgan bo‘lishi kerak.</p>',
        code("# o‘rnatish\npip install -U openai-whisper\n# o‘zbekcha SRT yaratish\nwhisper video.mp4 --language uz --output_format srt", 27),
        warn("Aniqlik 100% emas", "O‘zbek tilida xatolar bo‘ladi — shuning uchun keyingi qadam Claude bilan tuzatish."), gap=30),
    prompt_slide("1", "Matnni tuzatish",
                 "Mana SRT fayl: [matn]. Faqat imlo va atamalarni tuzat (o‘zbek lotin, o‘ va g‘ to‘g‘ri). Vaqt belgilariga tegma. Brendlar: Claude, Reels. O‘zgartirgan joylarni ro‘yxat qil.",
                 "ElevenLabs matnini bersangiz ham, Claude undan SRT yasab beradi."),
    prompt_slide("2", "Reels uchun bo‘lish",
                 "Shu SRT’ni Reels uchun qayta bo‘l: har blok 1–2 qator, qatorda 32 belgidan oshmasin, blok 0,8–2 soniya. Ma’noni buzma. Natijani .srt fayl qilib ber.",
                 "Qisqa bloklar = ko‘z tez o‘qiydi, video dinamik ko‘rinadi."),
    tips("Uslub *qoidalari*", [
        ("Qalin shrift + kontur", "Oq matn, qora chegara — har qanday fonda o‘qiladi."),
        ("Pastki zonadan yuqoriroq", "Eng pastda izoh va tugmalar — subtitrni biroz tepaga qo‘ying."),
        ("Bitta kalit so‘z rangda", "Har gapda 1 ta urg‘u — ko‘pi chalg‘itadi."),
    ]),
    col('<div class="num">02</div><h2>Videoga <em>yopishtirish</em></h2>',
        '<p class="body" style="font-size:33px">Buyruqni <em>bitta qatorda</em> yozing. Shrift kompyuterda o‘rnatilgan bo‘lsin.</p>',
        code("ffmpeg -i video.mp4 -vf \"subtitles=sub.srt:\nforce_style='FontName=Montserrat,\nFontSize=12,Bold=1,Outline=3,\nAlignment=2,MarginV=70'\"\n-c:a copy reels.mp4", 28),
        '<p class="body" style="font-size:30px;color:#9C978F">MarginV — pastdan masofa, FontSize — o‘lcham. Kichik o‘zgartirib, sinab ko‘ring.</p>', gap=30),
    prompt_slide("3", "Buyruqni Claude yozsin",
                 "Menda Windows, video 1080×1920. sub.srt ni oq, qalin Montserrat shriftida, qora kontur bilan, pastdan taxminan 25% balandlikda yopishtiradigan FFmpeg buyrug‘ini yoz va har qismini tushuntir.",
                 "Xato chiqsa — xato matnini Claude’ga tashlang, u tuzatadi."),
    cta("Subtitr — *bepul* qamrov", "Ovozsiz ko‘rayotganlar ham videoni tushunadi va oxirigacha ko‘radi.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi dasturda montaj qilasiz?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build7"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
