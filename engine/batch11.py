"""11-partiya: 18-dek 08:00, 12:00, 16:00, 20:00."""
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


def chips(items):
    cells = "".join(
        f'<div style="padding:22px 24px;border-radius:22px;background:{"var(--a)" if i == 0 else "#15151D"};border:1px solid #2C2C38">'
        f'<div style="font-size:24px;font-weight:700;color:{"#3A2A20" if i == 0 else "#9C978F"}">{esc(d)}</div>'
        f'<div style="font-size:31px;font-weight:800;color:{"#0C0C10" if i == 0 else "#F4EFE6"};margin-top:6px;line-height:1.2">{esc(t)}</div></div>'
        for i, (d, t) in enumerate(items))
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{cells}</div>'


def bigstats(items):
    cells = "".join(
        f'<div style="padding:30px 30px;border-radius:24px;background:#15151D;border:1px solid #2C2C38">'
        f'<div style="font-family:\'Inter Display\';font-size:76px;font-weight:800;letter-spacing:-.03em;color:var(--a);line-height:1">{esc(n)}</div>'
        f'<div style="font-size:29px;font-weight:600;color:#C9C3B9;margin-top:14px;line-height:1.3">{esc(t)}</div></div>'
        for n, t in items)
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{cells}</div>'


def vtable(rows):
    head = ('<div style="display:grid;grid-template-columns:1.2fr 1fr;padding:0 26px 10px;font-size:25px;font-weight:700;color:#9C978F">'
            '<span>Sizdagi versiya</span><span>Kamida shu</span></div>')
    body = "".join(
        f'<div style="display:grid;grid-template-columns:1.2fr 1fr;padding:18px 26px;border-radius:18px;background:#15151D;border:1px solid #2C2C38;font-size:31px;font-weight:700">'
        f'<span style="color:#E9E1CF">{esc(a)}</span><span style="color:var(--a)">{esc(b)}</span></div>'
        for a, b in rows)
    return f'<div style="display:flex;flex-direction:column;gap:10px">{head}{body}</div>'


# 18-dek 08:00 — YANGILIK: Claude Code'da ovozli suhbat
POSTS.append(("88_claude-code-ovoz", "YANGILIK", [
    cover("YANGILIK", "Claude Code endi *ovozda* gaplashadi",
          "15-dekabr: “Talk to Claude” — vazifani og‘zaki ayting, Claude ovozda javob beradi va ishni sessiyaga uzatadi.",
          chat_visual([("me", "🎙 Login sahifasidagi xatoni topib tuzat"),
                        ("ai", "🔊 Tushundim. Avval formani tekshiraman, keyin rejani aytaman")])),
    step("01", "Qanday *boshlash* kerak",
         "Claude Code sessiyasida prompt oynasidagi to‘lqin belgili *Talk to Claude* tugmasini bosing va gapiring.",
         path("Claude Code", "Talk to Claude", "Gapiring", "End call")
         + bullets(["Claude ovozda javob beradi va so‘rovni *sessiyaga* yuboradi",
                    "Tugatish — *End call*",
                    "Tugma hamma hisobda birdaniga chiqmasligi mumkin"])),
    tips("Kimga va *qayerda*", [
        ("Tariflar", "*Pro, Max, Ultra, Team* — ochiq beta."),
        ("Qayerda ishlaydi", "Claude desktop ilovasi (*Code* bo‘limi) va brauzerda *claude.ai/code*. Lokal va bulutli sessiyalar."),
        ("Hozircha yo‘q", "Terminaldagi CLI, VS Code kengaytmasi va mobil ilovalar."),
    ]),
    col(hd('02', "Ruxsatlar — *ekranda*"),
        pb("Ovozli “ha” ruxsat o‘rnini bosmaydi: ruxsat so‘rovlari, reja tasdig‘i va tanlovli savollarga ekranda javob berasiz."),
        exs("*/voice* — diktovka: nutqni matnga aylantiradi, javob bermaydi",
            "*Talk to Claude* — jonli suhbat: Claude ovozda javob beradi"),
        warn("Til", "Qaysi tillar qo‘llab-quvvatlanishi e’lon qilinmagan. O‘zbekchada qiynalsa — qisqa inglizcha buyruq bilan sinang."), gap=34),
    tips("Ovozda ishlashning *4 qoidasi*", [
        ("Maqsad → cheklov → nima sinaldi", "“Formani tuzat, dizaynga tegma, keshni tozalab ko‘rdim” — shu tartibda."),
        ("Avval og‘zaki xulosa", "O‘zgartirishdan oldin “rejangni ayt” deng."),
        ("Plan yoki Manual rejim", "Birinchi sinovlarda Claude o‘zi kod yozib yubormasin."),
        ("Diff — asosiy manba", "Eshitganingizga emas, ekrandagi o‘zgarishlarga ishoning."),
    ]),
    tips("15-dekabrda *yana*", [
        ("SSH sessiyalar — GA", "Desktop’dagi Code bo‘limida Claude Code’ni o‘z serveringizda ishlating. Pro’dan Enterprise’gacha."),
        ("MCP events — beta", "Build tugashi kabi hodisalarga javob beradi: *CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1*, v2.1.345+."),
        ("Salesforce — GA", "Team va Enterprise: mijozlar, pipeline va yozuvlar bilan Claude ichida ishlash."),
    ]),
    cta("Qo‘l band — *ish* to‘xtamaydi", "Ovoz g‘oyani tez aytishga yordam beradi, tekshiruv esa baribir ekranda.",
        ["Saqlab qo‘ying", "Izohda yozing: ovozda kod yozdirib ko‘rasizmi?"]),
]))

# 18-dek 12:00 — FOYDALI: Vite zaifligi va Claude Code tokenlari
POSTS.append(("89_vite-xavfsizlik", "FOYDALI", [
    stat_cover("FOYDALI", "9.1", "Vite xatosi Claude Code *loginlarini* o‘g‘irlamoqda",
               "CVE-2026-140097: tarmoqqa ochiq Vite dev-serverlarga 12-dekabrdan hujum. 5 daqiqada tekshiring."),
    step("01", "Nima *bo‘ldi*?",
         "Hujumchilar *--host* yoki *server.host* bilan tarmoqqa ochilgan Vite dev-serverlariga yashirin */_sw_rpc* orqa eshik joylamoqda.",
         bullets(["Xavf darajasi — *kritik*, CVSS 9.1",
                  "CISA uni faol foydalanilayotgan zaifliklar ro‘yxatiga qo‘shdi",
                  "Faqat *localhost*da ishlayotgan server bu hujumga ochiq emas"])),
    col(hd('02', "Nimani *o‘g‘irlaydi*?"),
        code("~/.claude/.credentials.json\n~/.claude.json\n~/.codex/auth.json\n.env  ~/.aws  ~/.kube/config", 30),
        bullets(["macOS’da Keychain’dagi *Claude Code-credentials*",
                 "Gemini CLI, Antigravity va boshqa AI vositalar tokenlari",
                 "O‘z *SSH kalitini* qo‘shib, sizning kalitingizni oladi"]), gap=34),
    col(hd('03', "Versiyani *tekshiring*"),
        code("npx vite --version", 34),
        vtable([("4.0 – 6.4.5", "6.4.6"), ("7.0 – 7.3.7", "7.3.8"), ("8.1.x", "8.1.7"),
                ("8.2.x", "8.2.5"), ("8.3.x", "8.3.7"), ("vite-plus ≤ 1.5.0", "1.5.1")]), gap=30),
    col(hd('04', "Serverni *yoping*"),
        pb("Telefon yoki boshqa kompyuterdan kirish shart bo‘lmasa, *--host* ni skriptlardan olib tashlang:"),
        code("// vite.config.js\nserver: { host: 'localhost' }", 32),
        warn("Unutmang", "Docker, masofaviy dev va CI buyruqlarini ham tekshiring. Yangilagach dev-serverni qayta ishga tushiring."), gap=32),
    tips("Shubha bo‘lsa — *darhol*", [
        ("Serverni to‘xtating", "Ochiq turgan dev-serverni o‘chiring va loglarda */_sw_rpc* so‘rovlarini qidiring."),
        ("SSH kalitlar", "*~/.ssh/authorized_keys* dan begona kalitni o‘chiring, o‘z kalitlaringizni yangilang."),
        ("AI sessiyalar", "Claude Code’da */logout* → */login*; Console’dagi API kalitlarni bekor qilib, yangisini yarating."),
        ("Sirlarni almashtiring", "*.env* va konfiguratsiyadagi barcha kalit va parollarni yangilang."),
    ]),
    prompt_slide("✓", "Claude bilan *tekshiring*",
                 "package.json, lock fayl va vite.config ni ko‘rib chiq: vite versiyasi CVE-2026-140097 uchun tuzatilganmi, --host yoki server.host tarmoqqa ochiqmi? O‘zgartirishlarni taklif qil, o‘zing o‘rnatma.",
                 "Natijani o‘zingiz tasdiqlang: yangilashdan oldin git commit qiling."),
    cta("Vibe-kod — *xavfsiz* bo‘lsin", "Dev-server — ishlab chiqish uchun, internet uchun emas.",
        ["Saqlab qo‘ying va dasturchi do‘stingizga yuboring", "Izohda yozing: Vite ishlatasizmi?"]),
]))

# 18-dek 16:00 — YANGILIK: Anthropic hisobotlari (agentlar + Economic Index)
POSTS.append(("90_43k-agent", "YANGILIK", [
    stat_cover("YANGILIK", "43 000", "agent — *5 300* xodimga",
               "15-dekabr: Anthropic ichida agentlar qanday ishlaydi va AI iqtisodga nima bermoqda — 2 hisobot tahlili."),
    col(hd('01', "“Scaling agents” — *raqamlar*"),
        bigstats([("43 000", "bir vaqtda ishlagan agent (oktyabr), avgustda ~30 000"),
                  ("90%+", "asosiy kodga qo‘shilgan o‘zgarishlarni agentlar yozgan"),
                  ("~8", "har bir xodimga to‘g‘ri keladigan agent"),
                  ("4% → ~70%", "bir haftadan uzoq davom etadigan ishlar ulushi")]),
        '<p class="body" style="font-size:28px;color:#9C978F">Raqamlar Anthropic’ning o‘z ichki ma’lumoti, mustaqil tekshirilmagan.</p>', gap=30),
    tips("Hisobotdan *3 saboq*", [
        ("Model sifati — jamoa hajmi kabi muhim", "Bir xil 4 agentli jamoa kuchliroq model bilan ancha tezroq natija bergan."),
        ("Nazorat — eng tor joy", "Bir haftalik agent ishini o‘qib chiqish uchun muhandisga 10 haftadan ko‘proq kerak bo‘lgan (may)."),
        ("Ko‘p agent — ko‘p ehtiyotkorlik", "Katta jamoalarda agentlar haddan tashqari ehtiyotkor bo‘lib qolishi mumkin."),
    ]),
    col(hd('02', "Economic Index: *“Undercurrents”*"),
        bullets(["AI’ga eng ko‘p tayanadigan sohalarda (dasturiy ta’minot, banklar, ma’lumotlar) unumdorlik o‘sishi boshqalardan *6 punkt* tezlashgan",
                 "Mualliflar: bu farqning hammasi AI’dan emas — *qisman*",
                 "Ishsizlik va maoshdagi farq *o‘zgarmagan* (ilk ish izlovchilar hisobga olinmagan)"]), gap=36),
    col(hd('03', "Xodimlar *nima deydi*?"),
        bigstats([("73% → 84%", "“AI unumdorligimni juda oshiradi” (aprel → oktyabr)"),
                  ("49% vs 78%", "maoshi oshishini kutadi: xodimlar va biznes egalari")]),
        pb("Unumdorlik o‘sayotganini ko‘pchilik his qilmoqda, ammo foyda kimga tushishi haqida fikrlar keskin farq qiladi."), gap=36),
    tips("Sizga *nima* beradi?", [
        ("Kuchli modelga sarmoya", "Ko‘p arzon agentdan ko‘ra bitta yaxshi model ko‘pincha foydaliroq."),
        ("Tekshiruvni rejalashtiring", "AI qancha ko‘p yozsa, natijani ko‘rib chiqishga shuncha vaqt ajrating."),
        ("O‘z qiymatingizni oshiring", "AI bilan ishlashni bilgan mutaxassis — maosh muzokarasida kuchliroq."),
    ]),
    cta("AI — *jamoa a’zosi*, rahbar siz", "Hisobotlar: anthropic.com/institute va Anthropic Economic Index.",
        ["Saqlab qo‘ying", "Izohda yozing: sizda nechta “AI yordamchi” ishlaydi?"]),
]))

# 18-dek 20:00 — STARTAP: narx belgilash promptlari
POSTS.append(("91_narx-belgilash", "STARTAP", [
    cover("STARTAP", "Xizmatingizga *narx* qo‘yish: 5 prompt",
          "Xarajat, raqobatchilar, qiymat, paketlar va narxni oshirish — Claude bilan bir kechada narx siyosati.",
          chat_visual([("me", "Dizayn xizmatimga qancha so‘rasam bo‘ladi?"),
                        ("ai", "Avval xarajatingizni hisoblaymiz, keyin 3 paket tuzamiz ✓")])),
    prompt_slide("1", "Minimal narx — *xarajatdan*",
                 "Men [xizmat] bilan shug‘ullanaman. Oylik xarajatlarim: [ro‘yxat]. Oyiga [N] soat ishlayman. Soliq va 20% zaxira bilan minimal soatlik va loyiha narxini hisobla, hisobni jadvalda ko‘rsat.",
                 "Bu — pastki chegara. Undan arzon ishlash zarar."),
    prompt_slide("2", "Raqobatchilar *xaritasi*",
                 "Mana 5 ta raqobatchining narxi va xizmati: [ro‘yxat]. Jadval tuz: narx, nima kiradi, kimga mo‘ljallangan. Bozordagi bo‘sh joyni va men qayerda turishim kerakligini ko‘rsat.",
                 "Narxlarni o‘zingiz yig‘ing — Claude bozordagi aniq narxni bilmaydi."),
    prompt_slide("3", "Qiymatga *asoslangan* narx",
                 "Mijozim xizmatim natijasida [natija]ga erishadi. Bu unga qancha pul yoki vaqt tejaydi? Shunga tayanib narx diapazonini taklif qil va mijozga tushuntiradigan 3 ta gap yoz.",
                 "Soat uchun emas, natija uchun haq oling."),
    prompt_slide("4", "*3 ta* paket",
                 "Xizmatim uchun 3 paket tuz: Start, Standart, Premium. Har birida nima borligi, muddat va narx bo‘lsin. Ko‘pchilik o‘rtadagisini tanlashi uchun farqlarni aniq ko‘rsat.",
                 "Premium paket o‘rtadagini “arzon” ko‘rsatadi."),
    prompt_slide("5", "Narxni *oshirish* xati",
                 "Doimiy mijozlarimga yangi narx haqida qisqa, hurmatli xat yoz: nega oshyapti, qachondan, ular uchun qanday imtiyoz bor (masalan, 1 oy eski narx). Uzr so‘rama.",
                 "1 oy oldin ogohlantiring — ishonch saqlanadi."),
    tips("3 ta *keng tarqalgan* xato", [
        ("“Arzon — ko‘p mijoz”", "Arzon narx ko‘pincha eng qiyin mijozlarni olib keladi."),
        ("Narxni bir marta qo‘yish", "Har 6 oyda qayta ko‘rib chiqing — tajriba va xarajat o‘zgaradi."),
        ("Hammaga bir xil narx", "Paketlar har xil byudjetli mijozga yo‘l ochadi."),
    ]),
    cta("Narx — *strategiya*, taxmin emas", "Claude hisoblaydi va tahlil qiladi, yakuniy qaror — sizniki.",
        ["Saqlab qo‘ying", "Izohda yozing: narx qo‘yishda eng qiyini nima?"]),
]))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/build11"
    print(json.dumps(render(POSTS, out), ensure_ascii=False, indent=1))
