"""10-partiya: 17-dek 16:00, 20:00 (17-dek 08:00/12:00 — pending 83/84 joylandi)."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *

POSTS = []


def col(*parts, gap=40):
    return f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">' + "".join(parts) + '</div>'


def chips(items):
    cells = "".join(
        f'<div style="padding:22px 24px;border-radius:22px;background:{"var(--a)" if i == 0 else "#15151D"};border:1px solid #2C2C38">'
        f'<div style="font-size:24px;font-weight:700;color:{"#3A2A20" if i == 0 else "#9C978F"}">{esc(d)}</div>'
        f'<div style="font-size:31px;font-weight:800;color:{"#0C0C10" if i == 0 else "#F4EFE6"};margin-top:6px;line-height:1.2">{esc(t)}</div></div>'
        for i, (d, t) in enumerate(items))
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{cells}</div>'


# 17-dek 16:00 — YANGILIK: haftalik dayjest
POSTS.append(("86_hafta-dayjest", "YANGILIK", [
    cover("YANGILIK", "Claude’da bu hafta: *6 ta* yangilanish",
          "10–15-dekabr: ilova, Claude Code va jamoalar uchun. Har biri sizga nima beradi — qisqa tahlil.",
          chips([("14-dek", "Chat → loyiha"), ("13-dek", "VS Code terminali"),
                 ("10–14-dek", "Claude Code"), ("14-dek", "Auto router"),
                 ("14-dek", "Plugins API"), ("10-dek", "Claude Tag GA")])),
    step("01", "Chatlarni *loyihaga* ko‘chiring",
         "Endi o‘z chatlaringizni shaxsiy (private) loyihalaringizga ko‘chirish mumkin.",
         bullets(["Tarqoq suhbatlar *bitta mavzu* ostida jamlanadi",
                  "Loyiha fayllari va ko‘rsatmalari o‘sha chatlar bilan yonma-yon",
                  "*Pro, Max, Ultra* — beta (14-dekabr)"])),
    step("02", "“Build nega yiqildi?” — *nusxalamasdan*",
         "VS Code’dagi Claude Code terminaldagi oxirgi buyruqlar natijasini va ochiq tablarni o‘zi ko‘radi.",
         code("why did my build fail?", 34)
         + warn("Ruxsatlar", "Auto, Plan, Bypass rejimida so‘ramay qaraydi; Manual va Accept edits’da avval so‘raydi. Qoidalar bilan o‘chirish mumkin.")),
    tips("Claude Code: *4 ta* qulaylik", [
        ("Workflow’ni davom ettirish", "/workflows → *p*. To‘xtagan ish qaytadan boshlanmaydi (2.1.345)."),
        ("Bloklangan amalga ruxsat", "*ctrl+x y* — doim, *ctrl+x o* — bir marta (2.1.347)."),
        ("/eval-builder (beta)", "/code-review’ni eski PR’laringizda sinaydi. Pullik tariflar."),
        ("rm himoyasi", "Uy papkasi yoki butun diskni *rm* qilishni rad etadi — hatto skriptda ham."),
    ]),
    col('<div class="num">04</div><h2><em>Auto</em>: modelni Claude tanlaydi</h2>',
        bullets(["Birinchi xabarga qarab *Haiku, Sonnet yoki Opus 5.5* va effort darajasini tanlaydi",
                 "A’zolar modelni baribir qo‘lda almashtira oladi",
                 "Router uchun *qo‘shimcha to‘lov yo‘q* — tanlangan model narxi"]),
        path("Organization settings", "Models", "Auto"),
        warn("Kimga", "Faqat *Claude Enterprise*, beta. ZDR, HIPAA va CMEK sozlamali tashkilotlarda yo‘q."), gap=32),
    tips("Jamoalar uchun *yana*", [
        ("Plugins API — GA", "Enterprise adminlar plaginlarni o‘z vositalari va release jarayonidan boshqaradi."),
        ("Organization Home", "Tashkilotning keyingi qadamlari Organization settings’da bitta sahifada."),
        ("Claude Tag — GA", "Slack’dagi Claude Tag Team va Enterprise tariflarida betadan chiqdi."),
    ]),
    tips("Sizga *nima* beradi?", [
        ("Bugun qiling", "Tarqoq chatlarni loyihalarga yig‘ing — kontekst bir joyda turadi."),
        ("Dasturchi bo‘lsangiz", "Claude Code’ni yangilang va */changelog* bilan yangiliklarni ko‘ring."),
        ("Jamoa bo‘lsangiz", "Adminingiz bilan Auto router va Claude Tag’ni muhokama qiling."),
    ]),
    cta("Kichik yangilanish — *katta* vaqt", "Kanalni kuzatib boring: faqat sizga foydali yangiliklar.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi biri sizga kerak?"]),
]))

# 17-dek 20:00 — QO'LLANMA: Instagram caption promptlari
POSTS.append(("87_instagram-caption", "QO‘LLANMA", [
    cover("QO‘LLANMA", "Instagram caption: *6 ta* prompt",
          "Ovoz, ilmoq, tuzilma, CTA va heshteg — Claude bilan bir haftalik captionlarni 15 daqiqada tayyorlang.",
          chat_visual([("me", "Ertangi karusel uchun caption kerak"),
                        ("ai", "Mana 3 variant: ilmoq + PAS + izoh yig‘adigan CTA ✓")])),
    prompt_slide("1", "Brend ovozi",
                 "Mana oxirgi 5 ta captionim: [matn]. Ohangim, gap uzunligi, emoji va so‘z tanlovimni tahlil qil. 5 qatorli “ovoz qo‘llanmasi” yoz va keyingi captionlarni shu uslubda yoz.",
                 "Natijani Claude Project ko‘rsatmasiga saqlang — har safar tushuntirmaysiz."),
    prompt_slide("2", "Birinchi qator — ilmoq",
                 "Post mavzusi: [mavzu]. Birinchi qator uchun 10 ta ilmoq yoz: savol, raqam, kutilmagan fakt, keng tarqalgan xato turlarida. Har biri bitta qisqa gap bo‘lsin.",
                 "Lentada captionning faqat boshi ko‘rinadi — u “ko‘proq”ni bostirishi kerak."),
    prompt_slide("3", "PAS tuzilmasi",
                 "Shu mavzuda PAS tuzilmasida caption yoz: Muammo → Kuchaytirish → Yechim. 120–180 so‘z, qisqa abzatslar, 3–4 emoji, oxirida bitta aniq chaqiriq.",
                 "Uzun matnni abzatslarga bo‘ling — telefonda o‘qish oson."),
    prompt_slide("4", "Karusel uchun",
                 "Mana karusel slaydlari matni: [matn]. Caption yoz: slaydlarni takrorlamasin, nega oxirigacha varaqlash kerakligini aytsin va “saqlab qo‘ying” bilan tugasin.",
                 "Caption — slaydlarga “kirish eshigi”, ularning nusxasi emas."),
    prompt_slide("5", "Izoh yig‘adigan CTA",
                 "Mavzu: [mavzu]. Javob berish oson bo‘lgan 7 ta CTA yoz: A yoki B tanlov, bir so‘zli javob, tajriba so‘rash. “Obuna bo‘ling” kabi umumiylarini yozma.",
                 "Oson savol — ko‘proq izoh."),
    prompt_slide("6", "Heshteg va alt matn",
                 "Shu post uchun 3–5 ta aniq heshteg tavsiya qil (keng, nisha, brend) va har bir rasm uchun bir gaplik alt matn yoz.",
                 "Alt matn ko‘zi ojiz foydalanuvchilarga rasmni tushuntiradi."),
    cta("Qoralama — Claude’dan, *ovoz* — sizdan", "Oxirgi tahrirda shaxsiy hikoya qo‘shing, raqam va narxlarni o‘zingiz tekshiring.",
        ["Saqlab qo‘ying", "Izohda yozing: qaysi prompt birinchi sinaysiz?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build10"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
