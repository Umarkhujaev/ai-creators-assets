"""4-partiya: 11-dek 16:00, 20:00; 12-dek 08:00, 12:00."""
import sys
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []

# 11-dek 16:00 — YANGILIK: Claude Explore
POSTS.append(("31_claude-explore", "YANGILIK", [
    cover("YANGILIK", "Claude *Explore*: tayyor ilovalar galereyasi",
          "9-dekabrda Anthropic artefaktlar uchun yangi sahifa ochdi. Nima bu va kreatorga nima beradi?",
          '<div style="display:grid;grid-template-columns:repeat(3,84px);gap:12px">' + "".join(
              f'<div style="height:84px;border-radius:24px;border:3px solid var(--a);background:rgba(255,122,69,{o})"></div>' for o in [.5, .12, .25, .12, .35, .12]) + '</div>'),
    step("01", "Explore *nima?*", "Claude ichidagi yangi sahifa. Unda odamlar ulashgan artefaktlarni — mini-ilova, tracker, interaktiv sahifalarni — topasiz va *o‘z versiyangizni* yasaysiz.",
         bullets(["Holati: *beta*", "Qayerda: Claude veb va desktop ilovasi"])),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px"><div class="num">02</div><h2>Ikki xil <em>Explore</em></h2>'
    '<div class="card"><div class="tag" style="margin-bottom:14px">KOMPANIYA SAHIFASI</div><h3>Team va Enterprise uchun</h3>'
    '<p>Faqat hamkasblaringiz allaqachon ocha oladigan ishlar ko‘rinadi. Team’da odatda yoqilgan, Enterprise’da egasi yoqadi.</p></div>'
    '<div class="card"><div class="tag" style="margin-bottom:14px">OMMAVIY SAHIFA</div><h3>Hamma uchun</h3>'
    '<p>Anthropic tanlagan ishlar: xodimlar va taklif qilingan kreatorlar artefaktlari. Ko‘rish uchun kirish shart emas.</p></div></div>',
    step("03", "Qanday *ulashiladi?*", "Har bir artefakt alohida, faqat siz xohlasangiz ko‘rinadi. E’lon qilayotganda bitta belgini qo‘yasiz:",
         path("Artefakt", "E’lon qilish", "Show on Explore") +
         '<p class="body" style="font-size:34px">Adminlar mashhur ishlarni sahifa tepasiga chiqara oladi.</p>'),
    step("04", "O‘z versiyangizni *yasang*", "Tayyor artefaktni olib, o‘zingizga moslaysiz. Masalan:",
         exs(None, "Hamkasbning vazifa-trackerini o‘z jamoangizga moslash") +
         exs(None, "Tayyor kalkulyator yoki so‘rovnomani o‘z brendingizga o‘tkazish")),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px"><div class="num">05</div><h2>Ehtiyot <em>bo‘ling</em></h2>'
    + warn("Akkaunt ulashdan oldin tekshiring", "Anthropic ommaviy sahifadagi artefaktlar nima qilishini to‘liq tekshirmaganini aytgan. Ilova qaysi ma’lumotga kirish so‘rayotganini ko‘ring.")
    + '<p class="body" style="font-size:34px">Ommaviy sahifa hozircha Yevropa Ittifoqi va Buyuk Britaniyada ishlamaydi.</p></div>',
    step("06", "Kreatorga *nima beradi?*", "",
         bullets(["*Tezroq boshlash* — noldan emas, tayyor shablondan", "*G‘oya manbai* — boshqalar Claude bilan nima yasayotganini ko‘rasiz",
                  "*Takroriy ish kamayadi* — jamoada bitta vosita hammaga xizmat qiladi", "*Ko‘rinish* — sifatli artefakt ko‘p odamga yetib boradi"])),
    cta("Artefaktlar endi *ulashiladigan* ilovalar", "Bitta prompt bilan yasagan vositangiz butun jamoaga ishlay oladi.",
        ["Saqlab qo‘ying", "Izohda yozing: qanday mini-ilova yasagan bo‘lardingiz?"]),
]))

# 11-dek 20:00 — FOYDALI: 30 kunlik kontent-reja
POSTS.append(("32_kontent-reja-30kun", "FOYDALI", [
    cover("FOYDALI", "Claude bilan *30 kunlik* kontent-reja — 1 soatda",
          "5 ta ketma-ket prompt: brend pasportidan tayyor jadvalgacha.",
          '<div style="display:grid;grid-template-columns:repeat(7,64px);gap:10px">' + "".join(
              f'<div style="height:64px;border-radius:14px;background:{"var(--a)" if i in (2, 5, 9, 12, 16, 19) else "#1C1C25"};border:1px solid #2C2C38"></div>' for i in range(21)) + '</div>'),
    prompt_slide("1", "Brend pasporti",
                 "Men [soha]da ishlayman. Auditoriyam: [kim, yoshi, muammosi]. Menga savollar berib, brend pasportini tuz: kimga, nima va qanday ohangda gapiramiz.",
                 "Claude avval savol bersin — javoblaringiz rejaning asosi bo‘ladi."),
    prompt_slide("2", "Kontent ustunlari",
                 "Shu pasport asosida 4 ta doimiy rubrika taklif qil: foydali, ishonch, sotuv, yengil. Har biriga 5 tadan mavzu g‘oyasi yoz.",
                 "Rubrikalar kanalni tartibli va oldindan aytib bo‘ladigan qiladi."),
    prompt_slide("3", "30 kunlik jadval",
                 "30 kunlik reja tuz, jadval ko‘rinishida. Ustunlar: sana, rubrika, format (karusel/Reels/matn), sarlavha, birinchi gap (ilmoq). Bir xil rubrika ketma-ket 2 kundan ko‘p kelmasin.",
                 "Jadvalni Claude Sheets’da ochsangiz, keyin o‘zingiz tahrirlaysiz."),
    prompt_slide("4", "Har post uchun brif",
                 "Jadvaldagi [sana] posti uchun brif yoz: asosiy fikr, 3 ta dalil yoki qadam, vizual g‘oya, oxirgi chaqiriq. Keyin to‘liq matnni yoz.",
                 "Hammasini bir xabarda emas — kunma-kun so‘rang."),
    prompt_slide("5", "Haftalik tahlil",
                 "Mana shu haftadagi postlar va ko‘rishlar soni: [ro‘yxat]. Qaysi rubrika yaxshi ishladi? Keyingi hafta rejasini shunga moslab o‘zgartir.",
                 "Reja tirik hujjat: har hafta raqamlarga qarab yangilanadi."),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px"><h2>Eng ko‘p uchraydigan <em>xato</em></h2>'
    + exs("30 kunlik postni bitta promptda yozdirish — matnlar bir xil va sayoz chiqadi",
          "Avval reja, keyin har kun uchun alohida brif va matn") +
    warn("Faktlarni tekshiring", "Narx, sana, raqamlar bo‘lgan postlarni e’londan oldin albatta o‘zingiz tekshiring.") + '</div>',
    cta("Reja bor — *stress* yo‘q", "Har kuni “bugun nima joylayman?” degan savol yo‘qoladi.",
        ["Saqlab qo‘ying", "Izohda sohangizni yozing — rubrika g‘oyasini beramiz"]),
]))

# 12-dek 08:00 — YANGILIK/QO'LLANMA: Claude Design ko'chishi
POSTS.append(("33_design-14-dekabr", "YANGILIK", [
    stat_cover("YANGILIK", "14", "dekabrda eski *Claude Design* sayti yopiladi",
               "Loyihalaringizni yo‘qotmaslik uchun 2 kunda nima qilish kerak — qisqa qo‘llanma."),
    step("01", "Nima *o‘zgardi?*", "1-dekabrdan Claude Design alohida sayt emas — u endi *Claude ichida*, artefakt turi sifatida. Bu barcha tariflarga tegishli.",
         path("claude.ai/design", "Claude ichida") ),
    step("02", "Nima *yopiladi?*", "Alohida manzil — *claude.ai/design* — 2026-yil 14-dekabrda yopiladi. Kerakli loyihalarni undan oldin ko‘chiring yoki yuklab oling."),
    step("03", "Ko‘chirish: *Move to Claude*", "Loyiha egasi loyihani ochib, “Move to Claude” tugmasini bosadi.",
         warn("Qaytarib bo‘lmaydi", "Ko‘chirgandan keyin asl nusxa faqat o‘qish uchun qoladi. Tugma to‘lovli tariflarga bosqichma-bosqich chiqyapti — sizda hali bo‘lmasligi mumkin.")),
    step("04", "Zaxira: *ZIP* yuklab olish", "Ko‘chirib bo‘lmaydigan loyihani egasi ZIP arxiv qilib yuklab oladi — ichida loyiha fayllari bo‘ladi.",
         exs(None, "Tugma ko‘rinmasa ham, 14-dekabrgacha ZIP’ni albatta saqlang")),
    step("05", "Nima *ko‘chmaydi?*", "Chatlar va izohlar — ko‘chirishda ham, yuklab olishda ham saqlanmaydi.",
         bullets(["Yaxshi ishlagan promptlaringizni nusxalab oling", "Muhim izoh va qarorlarni alohida yozib qo‘ying"])),
    prompt_slide("★", "Endi Claude ichida sinab ko‘ring",
                 "Kafe uchun Instagram post dizaynini yarat: 1080×1350, iliq ranglar, katta sarlavha “Yangi qish menyusi”, pastda manzil va narx uchun joy. 3 xil variant ko‘rsat.",
                 "Design endi chat yonida — dizayn, matn va taqdimot bir joyda."),
    cta("Bugun *2 daqiqa* ajrating", "Eski loyihalaringizni tekshiring: ko‘chiring yoki ZIP qilib saqlang.",
        ["Saqlab qo‘ying", "Design’dan foydalanadigan do‘stingizga yuboring"]),
]))

# 12-dek 12:00 — MONTAJ: YouTube paketi
POSTS.append(("34_youtube-paket", "MONTAJ", [
    cover("MONTAJ", "Bitta videodan to‘liq *YouTube paketi*",
          "Sarlavha, tavsif, taymkodlar va Shorts lahzalari — Claude bilan 10 daqiqada.",
          '<div style="width:220px;height:150px;border-radius:30px;background:var(--a);display:flex;align-items:center;justify-content:center"><div style="width:0;height:0;border-top:34px solid transparent;border-bottom:34px solid transparent;border-left:56px solid #0C0C10;margin-left:12px"></div></div>'),
    step("01", "Transkriptni *oling*", "Hammasi videoning matnidan boshlanadi. Montaj dasturidagi avtomatik subtitrni *SRT* qilib eksport qiling yoki ElevenLabs Speech-to-Text’dan foydalaning.",
         exs(None, "SRT’da vaqt belgilari bor — taymkodlar shu yerdan olinadi")),
    prompt_slide("2", "Sarlavha: 10 variant",
                 "Shu transkript asosida 10 ta YouTube sarlavhasi yoz. Har biri 60 belgidan qisqa, asosiy kalit so‘z boshida, qiziqish uyg‘otsin, lekin aldamasin.",
                 "Eng yaxshi 2 tasini tanlab, muqova matni bilan birga sinang."),
    prompt_slide("3", "Tavsif",
                 "Video tavsifini yoz: birinchi 2 qatorda asosiy foyda va kalit so‘z, keyin 3–4 gapli qisqacha mazmun, oxirida havolalar uchun joy va 3 ta heshteg.",
                 "Qidiruvda va video ostida aynan birinchi qatorlar ko‘rinadi."),
    step("04", "Taymkodlar — *boblar*", "Claude’dan SRT asosida mavzular bo‘yicha taymkod so‘rang. YouTube ularni boblarga aylantirishi uchun:",
         bullets(["Birinchisi albatta *00:00*", "Kamida *3 ta* taymkod", "Har bob kamida *10 soniya*"]) + code("00:00 Kirish\n01:45 Birinchi qadam\n04:30 Natija", 30)),
    prompt_slide("5", "Shorts lahzalari",
                 "Transkriptdan Shorts uchun eng kuchli 3 ta lahzani top: boshlanish va tugash vaqti (SRT bo‘yicha), 3 soniyalik ilmoq matni, ekrandagi sarlavha.",
                 "Har biri 60 soniyadan qisqa bo‘lsin."),
    '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px"><h2>Ishonchli natija <em>uchun</em></h2>'
    + warn("Vaqtlarni tekshiring", "Taymkodlarni videoni ochib, 2–3 tasini qo‘lda solishtiring. Claude vaqtni noto‘g‘ri yaxlitlashi mumkin.")
    + exs("“Videom haqida tavsif yoz” — transkriptsiz", "Transkript + auditoriya + kalit so‘z bilan so‘rash") + '</div>',
    cta("Bitta video — *4 xil* kontent", "Sarlavha, tavsif, boblar va Shorts — hammasi bitta transkriptdan.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi bosqich ko‘p vaqt oladi?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build4"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
    print(contact_sheet(out, out + "/../sheet4.png"))
