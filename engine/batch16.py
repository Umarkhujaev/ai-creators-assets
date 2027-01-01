"""16-partiya: raqobatchilar tahlili (25-dek – 1-yan) asosida 4 post, 5–6-yanvar 12:00/18:00."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *
from batch14 import col, hd, pb

POSTS = []
NOTE = ' style="font-size:31px;color:#9C978F"'

# 5-yan 12:00 — BOT: Mini App kod yozmasdan (+ .txt prompt fayl)
POSTS.append(("109_mini-app-dokon", "BOT", [
    cover("BOT", "Kod yozmasdan *Telegram Mini App*: do‘koningiz katalogi bir kechada",
          "Mijoz ilova o‘rnatmaydi: botingizdagi tugmani bosadi va katalog Telegram ichida ochiladi. Claude yasaydi, siz joylaysiz."),
    col(hd('01', "Mini App *nima*?"),
        pb("Telegram ichida ochiladigan mobil veb-sahifa. Alohida Android yoki iOS ilova emas, shuning uchun do‘konlarga chiqarish shart emas."),
        bullets(["Katalog va narxlar", "Buyurtma yoki yozilish formasi",
                 "«Buyurtma berish» — menejer chatini tayyor matn bilan ochadi"]), gap=38),
    tips("", [
        ("Claude’ga prompt bering", "To‘liq prompt keyingi xabarda .txt faylda. Qavslarni o‘z biznesingizga moslab to‘ldiring."),
        ("Chatning o‘zida ko‘ring", "Claude bitta index.html yasaydi. Natijani o‘sha yerda ko‘rib, «tugmani kattaroq qil» deb tuzatasiz."),
    ]),
    tips("", [
        ("Bepul joylang", "Netlify Drop yoki GitHub Pages: faylni yuklaysiz — https manzil tayyor."),
        ("Botga ulang", "@BotFather → /newbot → /mybots → Bot Settings → Menu Button → manzilni kiriting."),
    ], start=3),
    prompt_slide("1", "Promptning *qisqa* varianti",
                 "Kod bilmaydigan tadbirkor uchun Telegram Mini App yasab ber: bitta index.html, tashqi kutubxonasiz. Biznes: [do‘kon]. Bo‘limlar: katalog, savatcha, buyurtma formasi. Buyurtma tugmasi t.me/[username] chatini tayyor matn bilan ochsin.",
                 "To‘liq prompt — Telegram mavzu ranglari va tekshiruv ro‘yxati bilan — keyingi .txt faylda."),
    col(hd('!', "Joylashdan *oldin*"),
        warn("O‘zingiz tekshiring", "Narx, telefon va manzilni o‘zingiz yozing. Onlayn to‘lov qabul qilish uchun alohida to‘lov provayderi va ruxsat kerak."),
        bullets(["Mijoz ma’lumotini HTML faylda saqlamang", "Avval 3 ta tanishingizga sinatib ko‘ring"]), gap=38),
    cta("Bugun kechqurun *sinab ko‘ring*", "Prompt keyingi xabarda. Natijani izohda ko‘rsating — eng yaxshisini kanalda namuna qilamiz.",
        ["Saqlab qo‘ying", "Do‘koni bor do‘stingizga yuboring"]),
]))

# 5-yan 18:00 — TIZIM: AI ovoz firibgarligi
POSTS.append(("110_ovoz-firibgarlik", "TIZIM", [
    cover("TIZIM", "«Rahbar ovozi» bilan pul so‘rashsa: *AI ovoz firibgarligidan* himoya",
          "AI bir necha soniyalik yozuvdan ovozni nusxalay oladi. Kompaniya pulini 4 ta oddiy qoida bilan himoya qiling."),
    col(hd('?', "Qanday *ishlaydi*?"),
        pb("Firibgar rahbar yoki hamkor ovozida buxgalterga qo‘ng‘iroq qiladi yoki ovozli xabar yuboradi: «Tezda o‘tkazib yubor»."),
        bullets(["Shoshiltiradi: «hozir, 10 daqiqada»", "Hech kimga aytmaslikni so‘raydi",
                 "Yangi karta yoki hisob raqamini beradi"]), gap=38),
    tips("", [
        ("Qayta qo‘ng‘iroq qoidasi", "Pul so‘ralsa, go‘shakni qo‘yib, telefoningizda saqlangan eski raqamga o‘zingiz qo‘ng‘iroq qiling."),
        ("Maxfiy so‘z", "Faqat rahbar va moliya xodimi biladigan so‘z. Ovozli xabarda pul so‘ralsa — shu so‘zni so‘rang."),
    ]),
    tips("", [
        ("Ikki tasdiq", "Belgilangan summadan katta to‘lov faqat ikki kishining tasdig‘i bilan o‘tadi."),
        ("Rekvizit — faqat yozma", "Yangi hisob raqami ovozli xabar yoki chat orqali qabul qilinmaydi. Avval hamkor bilan alohida tekshiriladi."),
    ], start=3),
    prompt_slide("1", "To‘lov *SOP*’ini Claude yozsin",
                 "Kompaniyamiz uchun to‘lov xavfsizligi SOP’ini yoz: kim to‘lov so‘ray oladi, qaysi summadan ikki tasdiq kerak, rekvizit o‘zgarsa qanday tekshiriladi, ovozli va chat so‘rovlari qoidasi, shubha bo‘lsa kimga xabar beriladi. 1 sahifa, oddiy tilda."),
    cta("Bugun jamoa bilan *kelishib oling*", "Maxfiy so‘z va ikki tasdiq qoidasi 10 daqiqa oladi. Oilangiz bilan ham shunday so‘z tanlang.",
        ["Buxgalteringizga yuboring", "Saqlab qo‘ying"]),
]))

# 6-yan 12:00 — MONTAJ: AI-seriya reklama
POSTS.append(("111_ai-seriya-reklama", "MONTAJ", [
    cover("MONTAJ", "Reklama emas, *seriya*: mahsulotingiz haqida 3 qismli AI-hikoya",
          "Odamlar reklamani o‘tkazib yuboradi, hikoyani esa oxirigacha ko‘radi. Ssenariy va kadrlarni Claude bilan tayyorlaymiz."),
    col(hd('01', "Nega seriya *ishlaydi*?"),
        bullets(["Har qism savol bilan tugaydi — keyingisini kutishadi",
                 "Mahsulot qahramonning muammosini hal qiladi, o‘zini maqtamaydi",
                 "3 ta video — 3 marta sizni eslashadi"]), gap=40),
    tips("3 qism *tuzilmasi*", [
        ("1-qism: muammo", "Qahramon qiyin ahvolda. Oxirida savol: «Endi u nima qiladi?»"),
        ("2-qism: burilish", "Yechim topiladi — bu sizning mahsulotingiz yoki xizmatingiz."),
        ("3-qism: natija", "Hayot o‘zgardi. Oxirida aniq chaqiruv: qayerga yozish, qancha turadi."),
    ]),
    col(hd('02', "Montaj *qoidalari*"),
        bullets(["0–2 soniyada harakat boshlansin",
                 "Har kadr 2–3 soniya, 30 soniyada 10–12 kadr",
                 "Qahramon hamma kadrda bir xil: tashqi ko‘rinishini har promptda takrorlang",
                 "Subtitr so‘zma-so‘z, oxirgi kadrda «davomi ertaga»"]), gap=38),
    prompt_slide("1", "Seriya *ssenariysi*",
                 "Mahsulotim: [mahsulot], mijozim: [kim]. 3 qismli, har biri 30 soniyalik mini-seriya yoz: qahramon, har qismda 10 kadr (vaqt, kadrda nima, matn). Har qism savol bilan tugasin. So‘ng har kadr uchun video generatoriga inglizcha prompt yoz, qahramon ko‘rinishini har promptda bir xil takrorla."),
    col(hd('!', "Halol *bo‘ling*"),
        warn("Begona yuz va ovoz — yo‘q", "Taniqli odamlarning yuzi, ovozi va boshqalarning brendini ishlatmang."),
        bullets(["Izohda video AI bilan yasalganini yozing", "Narx va va’dalar haqiqiy bo‘lsin"]), gap=38),
    cta("Birinchi qismni *bu hafta* chiqaring", "Izohda mahsulotingizni yozing — qaysi qahramon mos kelishini maslahat beramiz.",
        ["Saqlab qo‘ying", "SMM qiladigan hamkasbingizga yuboring"]),
]))

# 6-yan 18:00 — FOYDALI: AI sizni maqtayaptimi
POSTS.append(("112_halol-baho-prompt", "FOYDALI", [
    cover("FOYDALI", "AI sizni *maqtayaptimi*? Biznes g‘oyangizga halol baho olish uchun 5 prompt",
          "AI ko‘pincha gapingizga qo‘shilib ketadi. Savolni boshqacha bersangiz, javob ham halolroq bo‘ladi."),
    tips("", [
        ("Investor rad etdi", "«Investor bu g‘oyani rad etdi. Sababini 5 banddan yoz, har biriga qanday isbot kerakligini qo‘sh: [g‘oya]»"),
        ("Mijoz nigohi", "«Sen [mijoz turi]san. Nega bu mahsulotni sotib olmaysan? 5 sabab, o‘z so‘zlaring bilan.»"),
    ]),
    tips("", [
        ("Raqamlarni so‘roq qil", "«Rejamdagi har bir raqam faktmi yoki taxminmi? Taxminlarni 7 kunda qanday tekshiraman?»"),
        ("Ball qo‘ydiring", "«G‘oyani 5 mezon bo‘yicha 10 ballik shkalada bahola. 7 dan yuqori qo‘ysang, nega 10 emasligini yoz.»"),
    ], start=3),
    prompt_slide("5", "Doimiy *qoida*",
                 "Bundan keyin men bilan rozi bo‘lishdan oldin kamida bitta jiddiy e’tiroz ayt. Maqtovni qisqartir, zaif joyni birinchi yoz. Bilmasang — bilmayman de.",
                 "Buni Project ko‘rsatmasiga yoki sozlamalardagi shaxsiy ko‘rsatmalarga qo‘ying — har suhbatda ishlaydi."),
    col(hd('✓', "Natijadan *foydalaning*"),
        bullets(["Eng kuchli 2 ta e’tirozni yozib oling",
                 "Har biriga 7 kunlik kichik sinov o‘ylang",
                 "Sinov natijasini yana AI’ga emas, haqiqiy mijozga ko‘rsating"]), gap=40),
    cta("G‘oyangizni *bugun* sinang", "Qaysi prompt eng ko‘p narsa ochib berdi? Izohda yozing.",
        ["Saqlab qo‘ying", "Startap qilayotgan do‘stingizga yuboring"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build16"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
