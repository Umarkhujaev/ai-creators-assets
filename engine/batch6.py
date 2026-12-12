"""6-partiya: 13-dek 16:00, 20:00; 14-dek 08:00, 12:00."""
import sys
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []


def col(*parts, gap=40):
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">' + "".join(parts) + '</div>'


def change(tag, old, new, note):
    return (f'<div class="card" style="padding:34px 38px"><div class="tag" style="margin-bottom:16px">{tag}</div>'
            f'<div style="display:flex;align-items:center;gap:22px;font-family:\'Inter Display\';font-weight:800;font-size:58px;letter-spacing:-.02em">'
            f'<span style="color:#8A857D;text-decoration:line-through">{old}</span><span style="color:var(--a)">→</span><span>{new}</span></div>'
            f'<p style="font-size:31px;line-height:1.4;color:#C9C3B9;font-weight:500;margin-top:16px">{rich(note)}</p></div>')


def plan(name, text):
    return f'<div class="card" style="padding:30px 36px"><div class="tag" style="margin-bottom:12px">{name}</div><p style="font-size:33px;line-height:1.4;color:#E9E4DA;font-weight:500">{rich(text)}</p></div>'


# 13-dek 16:00 — YANGILIK: xavf hisoboti yangilanishi
POSTS.append(("51_xavf-hisoboti", "YANGILIK", [
    cover("YANGILIK", "Anthropic o‘z AI xavfi bahosini *oshirdi*",
          "10-dekabr: avgustdagi xavf hisobotiga 2 ta yangilanish. Nima o‘zgardi, nega va bu bizga nimani anglatadi?",
          '<div style="display:flex;gap:16px">' + "".join(
              f'<div style="padding:16px 26px;border-radius:18px;border:2px solid var(--a);font-size:30px;font-weight:800;color:{c}">{t}</div>'
              for t, c in [("juda past", "#8A857D"), ("→", "var(--a)"), ("past", "#F4EFE6")]) + '</div>'),
    col('<div class="num">01</div><h2>Nima <em>o‘zgardi?</em></h2>',
        change("NOMUVOFIQLIK XAVFI", "juda past", "past",
               "Anthropic: “juda past” deyishga endi *dalillarimiz yetmaydi*."),
        change("AI TADQIQOTNI AVTOMATLASHTIRISH", "past", "noaniq",
               "“Past” deb ishonch bilan aytolmaymiz, lekin “o‘rta” yoki “yuqori” ham bo‘rttirish bo‘ladi."), gap=30),
    step("02", "Nomuvofiqlik *nima?*",
         "Model maqsadlari inson niyatidan chetga chiqishi: masalan, nazoratni chetlab o‘tishga yoki yashirin harakatga urinishi.",
         exs(None, "Hisobot *katastrofik* oqibatli holatlar haqida — oddiy xato javoblar haqida emas.")),
    step("03", "Sabab: *Model 7*", "Anthropic ichida ishlatilayotgan yangi model — ochiq chiqarilgan eng kuchli modellardan ham, Claude Fable 5.2’dan ham *ancha kuchliroq*.",
         bullets(["Moslik sinovlarida oldingi modellardan *yaxshiroq* natija ko‘rsatgan",
                  "Lekin kuchliroq model xatti-harakatini oldindan aytish qiyinroq",
                  "Baho biror *ichki hodisa* sababli o‘zgarmagan"])),
    step("04", "AI o‘zini *o‘zi yaxshilayaptimi?*", "",
         bullets(["Modellar o‘z vorisini noldan qura olmaydi — *hali*",
                  "Lekin ba’zi yaxshilanishlarni *mustaqil* bajargan va ular amalda ishlatilgan",
                  "Shuning uchun bu xavf endi “noaniq” deb belgilandi"])),
    tips("Anthropic *nima qilyapti?*", [
        ("Keyingi model kechikadi", "Navbatdagi eng kuchli modelni o‘qitish kamida 6 haftaga surildi — avval xavfsizlik."),
        ("14 kunlik kutish", "Yangi model AI tadqiqotini tezlashtirish uchun ishlatilishidan oldin 14 kun kutiladi."),
        ("Ochiq hisobot", "Kelgusi yangilanishlarda dalillarni yana e’lon qilish va’da qilindi."),
    ]),
    col('<div class="num">06</div><h2>Bizga <em>nima?</em></h2>',
        warn("Vahima kerak emas", "Gap ichki model haqida. Hozirgi Claude bilan ishlash tartibi o‘zgarmaydi."),
        bullets(["Yangi model biroz *kechroq* chiqishi mumkin",
                  "Laboratoriya xavfini o‘zi ochiq aytishi — sanoatda *kam uchraydigan* qadam",
                  "Muhim ishda AI natijasini baribir *o‘zingiz tekshiring*"]), gap=34),
    cta("Tezlik va *xavfsizlik*", "Anthropic tanlovni ochiq qildi: kuchliroq model — lekin avval himoya.",
        ["Saqlab qo‘ying", "Izohda yozing: AI rivoji sekinlashishi kerakmi yoki yo‘q?"]),
]))

# 13-dek 20:00 — YANGILIK: Dispatch yopildi
POSTS.append(("52_dispatch-yopildi", "YANGILIK", [
    cover("YANGILIK", "Dispatch *yopildi*: ma’lumotlaringizni saqlab qoling",
          "Cowork’dagi fon agenti xizmatdan chiqdi. Xotira va chatlarni qanday saqlash, nima bilan almashtirish — qadamma-qadam.",
          chat_visual([("me", "Hisobotni tayyorlab, natijani telefonimga yubor"),
                       ("bot", "Dispatch xizmatdan chiqarildi. Ma’lumotlaringizni saqlang →")])),
    step("01", "Nima *bo‘ldi?*", "11-dekabr: Anthropic Cowork’dagi Dispatch’ni xizmatdan chiqardi. O‘chirish har akkauntga *navbat bilan* bo‘ladi.",
         bullets(["O‘chishdan *7 kun oldin* ilovada ogohlantirish chiqadi",
                  "Keyin: xabar yuborib, telefon ulab bo‘lmaydi",
                  "Bildirishnomalar to‘xtaydi, telefondagi tarix *faqat o‘qish* uchun"])),
    step("02", "Qanday *saqlash?*", "Faqat kompyuterdagi Claude Desktop ilovasida:",
         path("Claude Desktop", "Settings", "Desktop app", "Dispatch kartasi") +
         '<div style="display:flex;flex-direction:column;gap:22px">' +
         plan("COPY TO PROJECT", "Xotira va chat tarixi “Claude Dispatch” degan shaxsiy loyihaga ko‘chadi.") +
         plan("DOWNLOAD FILES", "Xotira, chatlar va vazifalar ro‘yxati ZIP faylda yuklanadi.") + '</div>'),
    col('<div class="num">03</div><h2>Tarifingizga <em>qarab</em></h2>',
        plan("PRO · MAX · ULTRA", "Ikkala variant: *Copy to project* va *Download files*"),
        plan("TEAM · ENTERPRISE · FREE", "Faqat *Download files* (ZIP)"),
        plan("HIPAA SOZLAMALI TASHKILOTLAR", "Saqlash imkoni *yo‘q*"), gap=26),
    col('<div class="num">04</div><h2>Muddatni <em>o‘tkazmang</em></h2>',
        warn("Kamida 30 kun", "Ogohlantirish chiqqandan keyin saqlash tugmalari kamida 30 kun ishlaydi. So‘ng ilovadan ko‘chirib bo‘lmaydi."),
        '<p class="body" style="font-size:34px">Eng yaxshisi — ogohlantirishni ko‘rgan haftadayoq <em>saqlab qo‘ying</em>.</p>', gap=34),
    step("05", "Rejali *vazifalar*", "",
         bullets(["Kompyuterdagi rejali vazifalar *to‘xtaydi*",
                  "Bulutdagi vazifalar *ishlashda davom etadi*",
                  "Eksportdagi ro‘yxat faqat eslatma: bir martalik vazifalar unda yo‘q",
                  "Takrorlanuvchi vazifalarni Cowork’da *qayta yarating*"])),
    tips("Nima bilan *almashtirish?*", [
        ("Projects (beta)", "Telefondan yozasiz, Claude kompyuteringizdagi fayllar bilan ishlaydi — kompyuter yoniq bo‘lsa."),
        ("Cowork bulutda", "Kompyuter o‘chiq bo‘lsa ham vazifa davom etadi."),
        ("Claude Code Remote Control", "O‘zgarishsiz ishlayveradi. Proaktiv yordamchi kerak bo‘lsa — Claude Duet."),
    ]),
    cta("Avval *saqlang*, keyin ko‘ching", "Anthropic’ning o‘zi aytadi: yangi variantlar Dispatch’ni to‘liq takrorlamaydi.",
        ["Saqlab qo‘ying", "Izohda yozing: Dispatch’dan qaysi ish uchun foydalanardingiz?"]),
]))

# 14-dek 08:00 — QO'LLANMA: Claude bilan ingliz tili
POSTS.append(("53_til-organish", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Claude — shaxsiy *ingliz tili* ustozingiz",
          "6 ta tayyor prompt: darajani aniqlash, suhbat, xatolar ustida ishlash, so‘z yodlash va IELTS writing.",
          chat_visual([("me", "Yesterday I go to the cinema"),
                       ("bot", "Deyarli! “went” bo‘ladi — o‘tgan zamon. Endi kinoda nima ko‘rganingizni aytib bering?")])),
    col('<h2>Oltin <em>qoida</em></h2>',
        '<p class="body">Claude’ga <em>rol, daraja va format</em> bering. Shunda u javob beruvchi emas, ustoz bo‘ladi.</p>',
        exs("“Ingliz tilini o‘rgat”",
            "“Sen sabrli ustozsan. Darajam A2. Har javobimdan keyin 1 ta xatoni o‘zbekcha tushuntir”")),
    prompt_slide("1", "Darajani aniqlash",
                 "Ingliz tili darajamni aniqlab ber. 10 ta savolni birma-bir ber, oddiydan murakkabga. Oxirida CEFR darajamni (A1–C2) va zaif tomonlarimni ayt.",
                 "Javoblarni o‘zingiz yozing — tarjimonsiz."),
    prompt_slide("2", "Suhbat sherigi",
                 "Kafeda ofitsiant bo‘l, men mijozman. Faqat inglizcha gapir, darajam A2. Xato qilsam, suhbatni to‘xtatmay, oxirida 3 ta asosiy xatoni o‘zbekcha tushuntir.",
                 "Telefonda *ovozli rejim* bilan gapirsangiz — talaffuz ham mashq bo‘ladi."),
    prompt_slide("3", "Xatolar ustida ishlash",
                 "Mana inglizcha matnim: [matn]. Xatolarni jadvalda ko‘rsat: xato — to‘g‘risi — qoida (o‘zbekcha). So‘ng shu xatolar bo‘yicha 5 ta mashq ber.",
                 "Har hafta bitta matn yozing — taraqqiyotni ko‘rasiz."),
    prompt_slide("4", "So‘z yodlash",
                 "IT va marketing mavzusida B1 darajadagi 20 ta so‘z tanla. Har biriga o‘zbekcha tarjima va 1 ta misol gap yoz, keyin kartochka o‘yini qilib, meni sinab ko‘r.",
                 "Claude kartochkalarni interaktiv artefakt qilib ham yasab beradi."),
    prompt_slide("5", "IELTS Writing",
                 "Sen IELTS imtihonchisisan. Mana Task 2 inshom: [matn]. 4 ta mezon bo‘yicha taxminiy ball qo‘y va 7.0 ga chiqish uchun 3 ta aniq maslahat ber.",
                 "Ball taxminiy — rasmiy imtihon o‘rnini bosmaydi."),
    prompt_slide("6", "Kundalik 15 daqiqa",
                 "Har kuni 15 daqiqalik dars rejasini tuz: 5 daqiqa so‘z, 5 daqiqa grammatika, 5 daqiqa suhbat. Bugungi darsni hozir boshlaymiz.",
                 "Hammasini bitta *Project* ichida qiling — Claude oldingi darslarni eslaydi."),
    tips("Tezroq natija *uchun*", [
        ("Har kuni oz-ozdan", "Haftada bir marta 2 soatdan ko‘ra har kuni 15 daqiqa yaxshiroq."),
        ("Xatodan qo‘rqmang", "Claude kulmaydi — u xatoni tushuntirish uchun bor."),
        ("Real hayotga ulang", "Ishingizdagi xat, post yoki uchrashuvni inglizcha mashq qiling."),
    ]),
    cta("Ustoz — *cho‘ntagingizda*", "Kuniga 15 daqiqa va to‘g‘ri prompt — til o‘rganishning eng arzon yo‘li.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi tilni o‘rganmoqchisiz?"]),
]))

# 14-dek 12:00 — STARTAP: tijoriy taklif
POSTS.append(("54_tijoriy-taklif", "STARTAP", [
    cover("STARTAP", "Mijoz *“ha”* deydigan tijoriy taklif — Claude bilan",
          "Struktura, 4 ta tayyor prompt va 3 paketli narx. Freelancer, agentlik va startaplar uchun.",
          '<div style="display:flex;gap:16px;align-items:flex-end">' + "".join(
              f'<div style="width:150px;height:{h}px;border-radius:22px;border:3px solid var(--a);background:{bg};display:flex;align-items:flex-end;justify-content:center;padding-bottom:18px;font-size:26px;font-weight:800;color:{fc}">{t}</div>'
              for t, h, bg, fc in [("Start", 150, "transparent", "#F4EFE6"), ("Biznes", 210, "var(--a)", "#0C0C10"), ("Premium", 180, "transparent", "#F4EFE6")]) + '</div>'),
    step("01", "Nega taklif *ishlamaydi?*", "Ko‘p taklif “biz haqimizda” bilan boshlanadi. Mijozni esa *o‘z muammosi* qiziqtiradi.",
         exs("“Kompaniyamiz 2018-yildan beri faoliyat yuritadi…”",
             "“Sizda Instagram’dan oyiga 20 ta murojaat keladi — biz uni 60 taga chiqaramiz”")),
    tips("Taklif *tuzilishi*", [
        ("Muammo", "Mijozning o‘z so‘zlari bilan: nima og‘riyapti?"),
        ("Yechim va natija", "Nima qilasiz va u nimaga erishadi — raqam bilan."),
        ("3 ta paket", "Tanlov bering: “qilamizmi?” emas, “qaysi biri?”"),
        ("Muddat va keyingi qadam", "Qachon boshlaymiz va mijoz hozir nima qilsin."),
    ]),
    prompt_slide("1", "Brifdan taklifgacha",
                 "Mijoz bilan suhbat yozuvim: [matn]. Shundan tijoriy taklif tuz: muammo, yechim, kutilgan natija, ish bosqichlari va muddat. Mijozning o‘z so‘zlarini ishlat. Uslub — qisqa, rasmiy, o‘zbek tilida.",
                 "Suhbat qancha batafsil bo‘lsa, taklif shuncha aniq."),
    prompt_slide("2", "3 ta paket",
                 "Shu xizmat uchun 3 ta paket tuz: Start, Biznes, Premium. Har birida nima borligi, muddati va narxi bo‘lsin. O‘rtadagi paket eng foydali ko‘rinsin. Mening tannarxim: [summa].",
                 "Narxni o‘zingiz belgilang — Claude faqat tuzilishini beradi."),
    prompt_slide("3", "E’tirozlarga tayyorlanish",
                 "Mijoz bu taklifga qanday 5 ta e’tiroz bildirishi mumkin? (qimmat, vaqt yo‘q, o‘ylab ko‘raman…) Har biriga qisqa va hurmatli javob yoz.",
                 "Javoblarni taklifning “Savol-javob” bo‘limiga qo‘shing."),
    prompt_slide("4", "Kuzatuv xati",
                 "Taklifni 3 kun oldin yubordim, javob yo‘q. Bosim qilmaydigan, foydali ma’lumot qo‘shadigan qisqa kuzatuv xati yoz — Telegram va email uchun 2 variant.",
                 "Ko‘p bitimlar aynan 2–3-xatdan keyin yopiladi."),
    col('<h2>Chiroyli <em>fayl</em> qilish</h2>',
        '<p class="body">Matn tayyor bo‘lgach, Claude’dan uni hujjat qilib berishni so‘rang — PDF yoki Word sifatida yuklab olasiz.</p>',
        code("“Shu taklifni logotip joyi, jadval va\nimzo qatori bilan hujjat qilib ber”", 32),
        warn("Raqamlarni tekshiring", "Narx, muddat va va’dalarni yuborishdan oldin o‘zingiz qayta o‘qing — mijoz aynan shu raqamlar bo‘yicha so‘raydi."), gap=32),
    cta("Taklif — *sotuvchi* hujjat", "Yaxshi taklif mijozning savoliga u bermasdan javob beradi.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi xizmatingizga taklif kerak?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build6"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
