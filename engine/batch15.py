"""15-partiya: 1-yanvar 20:00 dan 4-yanvar 18:00 gacha (7 post). Kanal: @biznes_tizimchilar."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *
from batch14 import col, hd, pb, two_cols, table

POSTS = []
NOTE = ' style="font-size:31px;color:#9C978F"'

# 1-yan 20:00 — YANGILIK: dekabr yakuni
POSTS.append(("102_dekabr-yakuni", "YANGILIK", [
    cover("YANGILIK", "Claude’da dekabr: *6 ta muhim* o‘zgarish",
          "Bayramda o‘tkazib yuborgan bo‘lsangiz, hammasi shu karuselda: yangi modellar, bepul jadvallar va maxfiylik bo‘yicha ogohlantirish."),
    tips("Yangi *modellar* (21-dek)", [
        ("Opus 5.6 va Sonnet 5.6", "Opus 5.6 manbalarni chuqurroq o‘qiydi va ishini ko‘proq tekshiradi. API narxi o‘zgarmadi."),
        ("Bepul tarifga Sonnet 5.6", "Free akkauntlarda standart model endi Sonnet 5.6."),
        ("Claude 3D Builds", "Buyumni so‘z bilan tasvirlaysiz — Claude 3D model yasaydi va 3D printer uchun eksport qiladi."),
    ]),
    tips("Ish *vositalari*", [
        ("Loyihalar bir-biriga yozadi (22-dek)", "Beta: Pro, Max, Ultra. Birinchi marta ruxsat so‘raladi: «Allow once» yoki «Always allow»."),
        ("Claude Sheets va Whiteboards (17-dek)", "Jadval va doska hamma tariflarda, bepulida ham."),
        ("Claude Code’ga ovoz (15-dek)", "Topshiriqni yozmasdan, gapirib berasiz."),
    ]),
    col(hd('!', "Maxfiylik: *ilovani yangilang*"),
        warn("15–27-dekabr", "Claude Desktop’da firibgarlikka qarshi test qurilma ma’lumotlarini yig‘gan. Shaxsiy akkauntlarning 10% dan kamiga tushgan. Anthropic kechirim so‘radi va ma’lumotni o‘chiryapti."),
        bullets(["Claude Desktop’ni *20.3155.2* yoki undan yangi versiyaga yangilang",
                 "Team, Enterprise va API’da bu test bo‘lmagan",
                 "Batafsil 5 daqiqalik tekshiruv — 4-yanvardagi postda"]), gap=36),
    cta("Qaysi biri sizga *eng foydali*?", "Izohda yozing — eng ko‘p so‘ralgani bo‘yicha alohida qo‘llanma qilamiz.",
        ["Saqlab qo‘ying", "Claude ishlatadigan hamkasbingizga yuboring"]),
]))

# 2-yan 12:00 — QO'LLANMA: o'z skillingiz
SKILL = """---
name: tijorat-taklifi
description: Tijorat taklifi yozishda ishlat.
---
# Tijorat taklifi
1. Avval so'ra: mijoz, xizmat, byudjet, muddat.
2. Tuzilma: muammo, yechim, 3 paket, keyingi qadam.
3. Narxni faqat narxlar.md faylidan ol.
4. Ohang: do'stona, qisqa, o'zbek lotin."""

POSTS.append(("103_skill-yaratish", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Claude’ga *o‘z ishingizni* o‘rgating: skill yaratish",
          "Har chatda qayta tushuntirish shart emas. Bir marta yozasiz — Claude kerak bo‘lganda o‘zi eslaydi."),
    col(hd('01', "Skill *nima*?"),
        pb("Skill — ko‘rsatmalar papkasi. Ichida *SKILL.md* fayli bor: qachon ishlatish va qanday bajarish. Vazifa mos kelganda Claude uni o‘zi yuklaydi."),
        bullets(["Bir xil ishni har safar bir xil sifatda qiladi",
                 "Narxlar, shablon, namunalarni papkaga qo‘shasiz",
                 "Claude ilovalari, Claude Code va API’da bir xil ishlaydi"]), gap=38),
    col(hd('02', "SKILL.md *namunasi*"), code(SKILL, 27),
        pb("Tepadagi *description* — eng muhim qator: Claude skillni shunga qarab tanlaydi.", NOTE), gap=30),
    col(hd('03', "Qadoqlang va *yuklang*"),
        path("tijorat-taklifi/", "SKILL.md", ".zip"),
        bullets(["Papka nomi *name* maydoni bilan bir xil bo‘lsin",
                 "ZIP ichida eng tepada papkaning o‘zi tursin",
                 "Yuklash: *Customize → Skills → Add*",
                 "Avval Settings → Capabilities’da *fayl yaratish va kod bajarish* yoqilgan bo‘lsin"]), gap=36),
    prompt_slide("1", "Skillni *Claude yozsin*",
                 "Men har hafta [vazifa]ni bajaraman. Shu ish uchun skill yarat: SKILL.md (name, description, qadamlar, bitta misol) va kerakli fayllar. Avval savollaringni ber, keyin ZIP tayyorla.",
                 "Mac’dagi Cowork’da ishni ekranga yozib ko‘rsatib, skill yaratish ham mumkin (Pro, Max, Team)."),
    col(hd('04', "Sinab *ko‘ring*"),
        bullets(["Skillni yoqing va oddiy so‘rov yozing: «Baraka mebel do‘koniga SMM taklifi yoz»",
                 "Natija yoqmasa — SKILL.md’ni tuzating, qayta yuklang",
                 "Skillar Free, Pro, Max, Ultra, Team va Enterprise’da bor"]),
        warn("Begona skillarga ehtiyot bo‘ling", "Skill kod ishga tushirishi mumkin. Faqat ishonchli manbadan oling yoki o‘zingiz yozing."), gap=38),
    cta("Birinchi skill: *eng ko‘p takrorlanadigan ish*", "Taklif, hisobot yoki post — qaysi biridan boshlaysiz?",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi ish uchun skill kerak?"]),
]))

# 2-yan 18:00 — MONTAJ: 7 qoida
POSTS.append(("104_reels-7-qoida", "MONTAJ", [
    cover("MONTAJ", "Reels’ni oxirigacha ko‘rdiradigan *7 ta montaj qoidasi*",
          "Tomoshabin birinchi soniyalarda qoladimi-yo‘qmi, shunga qarab qaror qiladi. Mana montajdagi asosiy qoidalar."),
    tips("", [
        ("Ilmoq 0–3 soniyada", "Birinchi kadrda savol yoki natija. Salom va logotip keyin."),
        ("Har 1–2,5 soniyada yangilik", "Zoom 1.0 dan 1.2 gacha, kadr almashishi, matn yoki grafika — ko‘z dam olmasin."),
    ]),
    tips("", [
        ("So‘zma-so‘z subtitr", "Ovoz bilan sinxron, 1–3 so‘zdan, kalit so‘z boshqa rangda. Ko‘pchilik videoni ovozsiz ko‘radi."),
        ("Pauza va takrorni kesing", "Nafas, «ee», qaytarilgan gaplar ketadi. Ovozning o‘zini o‘zgartirmang."),
    ], start=3),
    tips("", [
        ("Ovoz effektlari", "O‘tishdan 0,1 s oldin whoosh, matn chiqqanda pop yoki click, katta raqamda impact."),
        ("Musiqa nutqdan past", "Gap paytida musiqa 18–22 dB past, pauzada ko‘tariladi. Katta sarlavhadan oldin 0,3 s jimlik — ta’sirli chiqadi."),
    ], start=5),
    col(hd('07', "Ovoz balandligi *bir xil*"),
        pb("Instagram va Telegram uchun yakuniy ovoz −14 LUFS, cho‘qqi −1 dB dan oshmasin. Bitta buyruq bilan:"),
        code("# ovozni -14 LUFS ga keltirish\nffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 \\\n  -c:v copy out.mp4", 28), gap=36),
    prompt_slide("1", "Claude bilan *montaj rejasi*",
                 "Mana videoning matni, vaqt belgilari bilan. Reels uchun montaj rejasini jadval qil: 0–3 s ilmoq, qaysi joylar kesiladi, har 2 soniyadagi vizual o‘zgarish, subtitrda rangli so‘zlar, ovoz effektlari, oxirgi chaqiruv."),
    cta("Keyingi videoda *sinab ko‘ring*", "7 ta qoidadan kamida 3 tasini qo‘llang va ko‘rishlarni solishtiring.",
        ["Saqlab qo‘ying", "Montaj qiladigan do‘stingizga yuboring"]),
]))

# 3-yan 12:00 — TIZIM: yanvar — tizim oyi
POSTS.append(("105_yanvar-tizim-oyi", "TIZIM", [
    cover("TIZIM", "Yanvar — *tizim oyi*: 4 haftada biznesni tartibga soling",
          "Yil boshida bir marta tartib o‘rnatsangiz, qolgan 11 oy biznes sizsiz ham yuradi."),
    tips("4 haftalik *reja*", [
        ("1-hafta: jarayon xaritasi", "Mijoz yozganidan pul tushguncha: lid, sotuv, yetkazish, to‘lov. Har qadamga bitta mas’ul."),
        ("2-hafta: 3 ta SOP", "Eng ko‘p takrorlanadigan 3 ishni yozma yo‘riqnomaga aylantiring."),
    ]),
    tips("", [
        ("3-hafta: 5 ta raqam", "Kunlik savdo, lidlar, konversiya, o‘rtacha chek, qarzdorlik — bitta jadvalda."),
        ("4-hafta: 1 ta avtomatlashtirish", "Kunlik hisobot yoki lidga tez javob. Bittasidan boshlang."),
    ], start=3),
    prompt_slide("1", "Jarayon *xaritasi*",
                 "Biznesim: [soha]. Mijoz birinchi yozganidan pul tushguncha bo‘lgan jarayonni jadval qil: qadam, mas’ul, vosita, vaqt, qayerda mijoz yo‘qotamiz. Keyin eng zaif 3 joyni ayt."),
    prompt_slide("2", "Og‘zaki gapdan *SOP*",
                 "Men [ish]ni og‘zaki tushuntiraman. Uni 1 sahifalik SOP qil: maqsad, qachon boshlanadi, raqamlangan qadamlar, tekshiruv ro‘yxati, ko‘p uchraydigan xatolar. Yangi xodim birinchi kuni o‘qib bajara olsin."),
    prompt_slide("3", "Haftalik *5 raqam*",
                 "Mana bir oylik savdo jadvali. 5 ta asosiy ko‘rsatkichni hisobla, o‘tgan oy bilan solishtir va haftalik hisobot shablonini tuz. Raqamlarni faqat jadvaldan ol.",
                 "Natijadagi bitta raqamni o‘zingiz bilgan hisob bilan tekshiring."),
    cta("Bitta haftadan *boshlang*", "Hammasini birdan qilish shart emas. 1-haftaning jarayon xaritasi bugun 30 daqiqa oladi.",
        ["Saqlab qo‘ying va jamoangizga yuboring", "Tizimni birga qurish: *@segment_mijozlar*"]),
]))

# 3-yan 18:00 — STARTAP: 6 g'oya
POSTS.append(("106_startap-goyalar-2027", "STARTAP", [
    cover("STARTAP", "2027 uchun *6 ta AI-startap* g‘oyasi",
          "Katta investitsiyasiz boshlasa bo‘ladigan, O‘zbekiston bozori uchun g‘oyalar. Oxirida 7 kunlik sinov rejasi."),
    tips("", [
        ("Klinika uchun Telegram-administrator", "Navbatga yozadi, eslatadi, tez-tez beriladigan savollarga javob beradi. Mijozlar: stomatologiya, go‘zallik salonlari."),
        ("Vakansiya va tender kuzatuvchisi", "Kanallardan mos e’lonlarni topib, har kuni qisqa ro‘yxat yuboradi."),
    ]),
    tips("", [
        ("Kichik do‘konlar uchun SMM", "Oylik kontent-reja, post matni, rasm g‘oyalari. Bitta odam AI bilan 10–15 mijozga xizmat qila oladi."),
        ("Shartnoma tekshiruvchi", "Kichik biznes shartnomasidagi xavfli bandlarni belgilab beradi. Yakuniy qaror — yuristda."),
    ], start=3),
    tips("", [
        ("Repetitor-bot", "Maktab fanlari yoki ingliz tili: tushuntirish, test, uy vazifasini tekshirish."),
        ("Biznes hisobot agenti", "Excel yoki 1C eksportidan har dushanba 1 sahifalik hisobot tayyorlaydi."),
    ], start=5),
    col(hd('7', "G‘oyani *7 kunda* sinang"),
        bullets(["1–2-kun: 10 ta potensial mijoz bilan gaplashing — muammo rostdan bormi?",
                 "3-kun: bir sahifali landing yoki Telegram kanal",
                 "4–5-kun: Claude bilan oddiy prototip — bot yoki jadval",
                 "6–7-kun: 3 ta mijozdan oldindan to‘lov yoki aniq «ha» so‘rang"]), gap=38),
    prompt_slide("1", "G‘oyani *tekshirish* prompti",
                 "Startap g‘oyam: [g‘oya]. O‘zbekiston bozori uchun tekshir: kim to‘laydi, qancha to‘lashi mumkin (taxmin ekanini belgila), raqobatchilar, eng katta xavf, 7 kunlik sinov rejasi va mijozlarga beradigan 5 ta savol."),
    cta("Qaysi g‘oya *sizniki*?", "Izohda raqamini yozing — eng ko‘p tanlangani bo‘yicha batafsil qo‘llanma chiqaramiz.",
        ["Saqlab qo‘ying", "Startap qilmoqchi bo‘lgan do‘stingizga yuboring"]),
]))

# 4-yan 12:00 — FOYDALI: maxfiylik tekshiruvi
POSTS.append(("107_claude-maxfiylik", "FOYDALI", [
    cover("FOYDALI", "Claude va maxfiylik: *5 daqiqalik* tekshiruv",
          "Dekabr oxirida Anthropic ikkita maxfiylik xatosini tan oldi. Nima bo‘lganini va o‘zingizni qanday himoya qilishni qisqa tushuntiramiz."),
    col(hd('?', "Nima *bo‘ldi*?"),
        bullets(["15–27-dekabr: Claude Desktop’da firibgarlikka qarshi test qurilma ma’lumotlarini yig‘gan. Shaxsiy akkauntlarning 10% dan kamiga tushgan",
                 "Ikkinchi holat: chat sarlavhalari va sahifa manzillari firibgarlikka qarshi *Sift* xizmatiga ketgan. To‘liq suhbatlar ketmagan",
                 "Anthropic kechirim so‘radi, kodni olib tashladi va yig‘ilgan ma’lumotni o‘chiryapti",
                 "Team, Enterprise va API’da Desktop testi bo‘lmagan"]), gap=36),
    tips("", [
        ("Ilovani yangilang", "Claude Desktop 20.3155.2 yoki undan yangi. Linux’da apt orqali o‘rnatgan bo‘lsangiz: sudo apt update && sudo apt upgrade."),
        ("Model o‘qitishni tekshiring", "Settings → Privacy: suhbatlaringiz Claude’ni yaxshilashga ishlatilishini o‘zingiz tanlang."),
    ]),
    tips("", [
        ("Maxfiy savollar — inkognito chatda", "Bunday chat tarixda saqlanmaydi. Parol, karta raqami va pasport ma’lumotlarini umuman yozmang."),
        ("Chat sarlavhasiga qarang", "Sarlavha ko‘pincha so‘rovingizdan olinadi. Mijoz ismi yoki telefon raqami sarlavhaga tushmasin."),
    ], start=3),
    col(hd('05', "Ulanishlarni *qisqartiring*"),
        pb("Ulanishlar (Connectors) ro‘yxatini oching va ishlatmayotgan Gmail, Drive kabi ulanishlarni o‘chiring. Claude qancha kam narsaga ulangan bo‘lsa, xavf shuncha kam."),
        warn("Biznes uchun", "Mijozlar ma’lumoti bilan ishlasangiz, Team yoki Enterprise tarifi va jamoa uchun ichki qoida kerak."), gap=38),
    cta("5 daqiqa — va *xotirjam* ishlaysiz", "Bugun 1-qadamni bajaring: ilova versiyasini tekshiring.",
        ["Saqlab qo‘ying", "Claude ishlatadigan jamoangizga yuboring"]),
]))

# 4-yan 18:00 — QO'LLANMA: loyihalar bir-biriga yozadi
POSTS.append(("108_loyihalar-xabar", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Claude loyihalari endi *bir-biriga yozadi*",
          "22-dekabrdan beta: Pro, Max va Ultra. Har bo‘lim o‘z loyihasida ishlaydi, loyihalar esa o‘zaro ma’lumot almashadi."),
    col(hd('01', "Bu nima *beradi*?"),
        bullets(["Har loyiha — alohida «xodim»: o‘z ko‘rsatmasi va fayllari bilan",
                 "Bir loyiha boshqasidan ma’lumot so‘raydi yoki unga topshiriq beradi",
                 "Birinchi marta ruxsat so‘raladi: *Allow once* yoki *Always allow*",
                 "Loyiha sozlamalarida xabar almashishni o‘chirish mumkin"]), gap=38),
    tips("Biznesda *3 ssenariy*", [
        ("Sotuv → Moliya", "Sotuv loyihasi yopilgan bitimni yozadi, moliya loyihasi hisob-faktura qoralamasini tayyorlaydi."),
        ("SMM → Mijozlar xizmati", "Yangi aksiya chiqsa, mijozlar xizmati loyihasi tayyor javoblarini yangilaydi."),
        ("Rahbar loyihasi", "Har dushanba barcha loyihalardan holatni so‘rab, bitta hisobot yig‘adi."),
    ]),
    prompt_slide("1", "Rahbar loyihasidan *so‘rov*",
                 "Sotuv, SMM va Moliya loyihalaridan shu haftaning holatini so‘ra: nima bajarildi, nima kechikdi, mendan nima kerak. Javoblarni bitta jadvalga yig‘ va 3 ta ustuvor ishni ayt."),
    col(hd('02', "Ehtiyot *choralari*"),
        warn("Ruxsatni o‘ylab bering", "«Always allow»ni faqat o‘zingiz yaratgan va ishonadigan loyihalarga bering. Maxfiy fayllar turgan loyihada xabar almashishni o‘chirib qo‘ying."),
        bullets(["Bu beta: ishlash tartibi o‘zgarishi mumkin",
                 "Har loyihaga tayyor ko‘rsatma — kanaldagi «6 ta AI xodim» PDF’ida"]), gap=38),
    cta("Loyihalarni *xodimdek* quring", "Avval 2 ta loyiha oching — sotuv va moliya — va bitta ssenariyni sinang.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi bo‘limingizga AI xodim kerak?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build15"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
