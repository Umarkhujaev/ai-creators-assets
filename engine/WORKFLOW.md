# AI CREATORS — kunlik avtomatik kontent jarayoni

> 27-dek: kanal qayta nomlandi → **BIZNES TIZIMCHILARI | RAQAMLI G'OYALAR**, https://t.me/biznes_tizimchilar (eski @aicreators_page ishlamaydi). Peer: `appPeersManager.getInputPeerById(-4450294652)`.

> **2027-01-01 — YANGI QOIDALAR (foydalanuvchi tasdiqlagan, eskilaridan ustun):**
> - Kanal: **BIZNES TIZIMCHILARI | RAQAMLI G'OYALAR** — https://t.me/biznes_tizimchilar (peer `getInputPeerById(-4450294652)`).
> - Jadval: kuniga **2 ta** karusel — **12:00 va 18:00** (Toshkent). 23:00–06:00 post yo'q. Navbatda doim kamida keyingi 2 kun bo'lsin.
> - Mavzular (aralashtirib): foydali qo'llanmalar; Claude skillari va yangi imkoniyatlari; montaj (Reels, ovoz, subtitr); biznesni tizimlashtirish (SOP, jarayon, KPI, avtomatlashtirish); startaplar; Claude yangiliklari (faqat tekshirilgan, manbali).
> - Format: Instagram'dagidek suriladigan karusel (albom, 5–8 rasm, 1080×1350, `kit.py`; brend "BIZNES TIZIMCHILARI", oxirgi slayd pastida Instagram/Telegram manzillari). Izoh rasmlar ostida.
> - **Har izoh oxirida** `__sendAlbum2` avtomatik qo'shadi: "📸 Instagram  ·  ✈️ Telegram" — Instagram → https://www.instagram.com/biznes_tizimchi/ , Telegram → https://t.me/biznes_tizimchilar (messageEntityTextUrl). Izoh matnining o'zi ≤850 belgi.
> - **RASM MAJBURIY (1-yanvar, foydalanuvchi: "faqat yozuv qilma, mavzuga mos, odamni ushlab qoladigan rasm bo'lsin"):** muqova har doim `vis.vcover(cat, sarlavha, qisqa sub, art)` — tepada katta mavzuli illyustratsiya (telefon ekrani, ilova oynasi, emoji-orb, kartalar, chiplar; `engine/vis.py` dagi art_* namunalari). Har postda yana kamida 1–2 ta `vis.vslide(art, sarlavha, matn)` rasmli slayd bo'lsin. Sarlavha qisqa (≤6 so'z), rasm mavzuni bir qarashda tushuntirsin. Brend logotiplari va real odam suratlari chizilmaydi.
> - **SURILADIGAN POST (1-yanvar 20:00, foydalanuvchi: "bunaqa emas, suriladigan qilib joyla", namuna https://t.me/kunuzofficial/177155):** albom (sendMultiMedia) ISHLATILMAYDI — u to'r/kollaj bo'lib chiqadi. O'rniga Telegram **rich message**: `messages.sendMessage({message:'', rich_message: inputRichMessage{blocks:[pageBlockSlideshow(rasmlar), pageBlockParagraph(izoh)], photos}, schedule_date})`. Tayyor helper: `await __sendRich(slug, rasmlar_soni, izoh, unix_ts)` (wk_helpers.js; izoh oxiriga Instagram/Telegram havolalarini o'zi qo'shadi). Internet sekin bo'lishi mumkin (1 rasm ~17 s): fon promise bilan ishga tushir, holatni `window.__R` dan so'ra.
> - **Navbatdagi eski albomlarni almashtirish:** getScheduledHistory'da `grouped_id` li (albom) post bo'lsa va o'sha vaqtda rich_message yo'q bo'lsa — izoh boshidan slugni top (engine/captions15.json, captions16.json), `__sendRich` bilan o'sha vaqtga yubor, getScheduledHistory bilan rich post (slayd-shouda n ta rasm) paydo bo'lganini tekshir, shundan keyingina albom xabarlarini `messages.deleteScheduledMessages({peer, id:[...albom id'lari]})` bilan o'chir. Bir vaqtda ikkita post qolmasin.
> - **2027-01-02: rich post faqat Premium akkauntga ruxsat** (`appConfig.rich_message_posting = "premium"`, aks holda `RICH_MESSAGE_UNSUPPORTED`). Kirilgan "AI SEGMENT | ADMIN" da Premium yo'q → foydalanuvchi: "albomlar qolsin". Har run boshida `pFlags.premium` ni tekshiring; yo'q bo'lsa albomlarni o'chirmang va yangi postlarni `__sendAlbum2` bilan joylang (state.json → rich_posts_blocked).
> - **So'rovnoma natijasi (2-yanvar):** state.json → `pending_poll_results` bo'lsa, undagi `action` ni bajar (6-yan ertalab: 4-yan so'rovnoma foizlarini 6-yan 15:00 dagi post izohiga qo'shish).
> - **10 kunlik reja (2-yanvar):** `engine/plan_10kun.json` — har run avval shu rejani bajar: `ready` postlarni (rasmlar posts/<slug>/, izohlar engine/captions19.json) navbatda joy bo'lsa o'z vaqtiga qo'y va statusini `scheduled` qil; `todo` larni tayyorla. `hot_slot_rule` bo'yicha yangilik va ommabop raqobatchi postlarini 15:00 ga qo'sh. Reja tugashiga 3 kun qolganda keyingi 10 kunlik rejani xuddi shu formatda tuz.
> - Namuna: `engine/batch15.py`, `engine/captions15.py` (7 post, 1–4-yanvar). Keyingi slug raqami: 109.

Kanal: **BIZNES TIZIMCHILARI | RAQAMLI G'OYALAR** — https://t.me/biznes_tizimchilar (Telegram Desktop'da "Kanallar" papkasida).
Til: o'zbekcha (lotin). Auditoriya: AI bilan ishlaydigan kreatorlar, SMMchilar, startapchilar, o'quvchilar.
Jadval (18-dek 2026 dan, foydalanuvchi talabi): har 6 soatda — **06:00, 12:00, 18:00** (Asia/Tashkent), kuniga **3 ta** post. **23:00 dan 06:00 gacha hech qachon post qo'ymang.** Har ishga tushishda keyingi 3 ta slot.

Kontent yo'nalishi: AI SEGMENT'ning asosiy ishi — **biznesni tizimlashtirish va avtomatlashtirish**. Har kungi 3 postdan kamida 1 tasi shu mavzuda (SOP, jarayon xaritasi, KPI, Telegram bot + Claude avtomatlashtirish, hisobotlar, biznes promptlari — `engine/biz/` uslubida, CTA: @segment_admin konsultatsiya). Qolganlari: eng dolzarb Claude yangiligi (tahlil bilan) va amaliy qo'llanma. Haftada 1 marta bepul PDF qo'llanma (lid-magnit) — avval karusel, 1 daqiqadan keyin PDF hujjat (jozibali izoh bilan).

Bu papkadagi fayllar:
- `kit.py` — dizayn tizimi + `render(posts, outdir)` + `contact_sheet(outdir, png)`. 1080×1350 PNG.
- `example_posts.py` — 7 ta tayyor karusel namunasi (sifat etaloni). Yangi postlarni shu uslubda yozing.
- `state.json` — oxirgi rejalashtirilgan vaqt va avval chiqqan mavzular. **Har ishdan keyin yangilang.**
- `batches/` — har partiyaning `batch.py`, `captions.json`, rasmlari (`batches/<YYYY-MM-DD>/<slug>/NN.png`).

## 1. Qaysi vaqtlarni to'ldirish (kanal sarlavhasi: "BIZNES TIZIMCHILARI | RAQAMLI G'OYALAR")

1. `state.json` dan `last_scheduled_slot` ni o'qing.
2. Keyingi 3 ta slot: `last_scheduled_slot` dan keyingi 06/12/18 lar. Agar u o'tmishda bo'lsa (yoki 1 soatdan kam qolgan bo'lsa), hozirgi vaqtdan kamida 1 soat keyingi birinchi slotdan boshlang.
3. Agar `last_scheduled_slot` hozirdan **30 soatdan ko'proq** oldinda bo'lsa — yangi partiya yaratmang (yangiliklar eskirmasin). Faqat qisqa hisobot bering.

## 2. Tadqiqot va tahlil (eng muhim qism)

- WebSearch bilan oxirgi 1–3 kunlik Claude/Anthropic yangiliklarini qidiring (bir nechta so'rov: "Anthropic Claude news", "Claude new feature", "Claude Code update", releasebot.io/updates/anthropic, support.claude.com release notes, anthropic.com/news). Rasmiy manbalarni afzal ko'ring.
- Har bir faktni (sana, narx, tarif, qadamlar, menyu yo'li) kamida bitta ishonchli manbada tekshiring. Tekshirib bo'lmagan narsani yozmang.
- `topics_done` dagi mavzularni takrorlamang (yangi burchak bo'lsa — mumkin).
- 4 ta postning aralashmasi: **1–2 ta yangilik** (eng muhim/foydali yangilanishlar, kreatorga nima beradi — tahlil bilan), **2–3 ta foydali** (qo'llanma, workflow, prompt to'plami, integratsiya, montaj, bot, biznes/startap, xatolar va ularni tuzatish, taqqoslash). 
- Har post: aniq va'da beruvchi sarlavha, amaliy qadamlar, tayyor prompt yoki buyruq, "nega muhim" tahlili.

## 3. Karusel yaratish

- Ishchi papkaga `kit.py`, `example_posts.py` ni ko'chiring; `batch.py` yozing: `from kit import *`, `POSTS=[(slug, KATEGORIYA, [slaydlar...]), ...]`.
- Kategoriyalar: `YANGILIK, QO‘LLANMA, MONTAJ, QIZIQARLI, FOYDALI, INTEGRATSIYA, STARTAP, BOT` (aynan shu yozuv, `QO‘LLANMA` da ‘ belgisi).
- Bloklar: `cover, stat_cover, step, tips, bullets, exs, code(s, size), path(...), warn, prompt_slide, cta, card/stat HTML, chat_visual`. Matnda `*so'z*` = rangli urg'u.
- Har karusel **6–10 slayd** (Telegram albom limiti 10): muqova → mazmun slaydlari → yakuniy CTA ("Saqlab qo'ying", savol).
- O'zbekcha tutuq belgisini rasmlarda `‘` (o‘, g‘) va `’` (Claude’ning) bilan yozing.
- `render()` qaytargan `maybe_overflow` bo'sh bo'lishi shart. So'ng `contact_sheet()` yasab, Read bilan **ko'zdan kechiring**: matn sig'ishi, uzun buyruqlar so'z o'rtasida bo'linmasligi (kerak bo'lsa `code(s, 23)`), bo'sh slaydlar, imlo.
- Caption (izoh): ≤ 1000 belgi (Telegram limiti 1024), apostrof `'` bilan, emoji bilan tuzilgan, oxirida savol/CTA va 3–4 heshteg (heshtegda apostrof ishlatmang: `#Qollanma`).

## 4. Rasmlarni GitHub'ga yuklash (ochiq hosting)

- `add_repo(owner="Umarkhujaev", repo="ai-creators-assets", access="push")` → klon qiling (`git clone --depth 1 https://github.com/Umarkhujaev/ai-creators-assets`).
- Rasmlarni `posts/<slug>/NN.png` ga ko'chiring, commit (oxirida Co-Authored-By qatori), `git -c push.negotiate=true push`.
- Telegram sahifasi rasmlarni shu manzildan oladi: `https://cdn.jsdelivr.net/gh/Umarkhujaev/ai-creators-assets@main/posts/<slug>/NN.png` (zaxira: raw.githubusercontent.com). Slug nomlari har doim yangi bo'lsin (jsDelivr keshi sababli eski nomni qayta ishlatmang).
- Zaxira nusxa: `device_commit_files` bilan `~/Downloads/AI_CREATORS_engine/batches/<sana>/` ga ham yozish mumkin (majburiy emas).

## 5. Telegram Web'da JIM rejalashtirish (foydalanuvchi ekraniga TEGMANG)

Foydalanuvchi talabi: ekraniga, sichqoncha/klaviaturasiga va Telegram Desktop ilovasiga tegmaslik, bildirishnoma yubormaslik. Shuning uchun **computer use ishlatilmaydi** — faqat Claude ilovasining ichki brauzeri (`mcp__remote-devices__Claude_Browser__*`, yashirin panel). Telegram Web u yerda allaqachon foydalanuvchi akkauntida ochiq (web.telegram.org/k).

### 5.0 MUHIM (15-dek 2026 dan): yashirin panelda Telegram Web chizilmaydi — boot usuli

Yashirin panelda `requestAnimationFrame`, IntersectionObserver va ResizeObserver ishlamaydi, shuning uchun oddiy yuklashda sahifa bo'sh qoladi (body.innerText = ""). Ishlaydigan usul:
1. `navigate` → `https://web.telegram.org/robots.txt` (toza kontekst).
2. `javascript_tool`:
```js
const html = await (await fetch('/k/?r=<yangi>', {cache:'no-store'})).text();
const poly = `<script>(function(){let id=0;const m=new Map();window.requestAnimationFrame=function(cb){const i=++id;m.set(i,setTimeout(()=>{m.delete(i);cb(performance.now())},16));return i};window.cancelAnimationFrame=function(i){clearTimeout(m.get(i));m.delete(i)};})();</script>`;
let mod = html.replace(/<script>\s*\/\/ \* the browsers everything works in[\s\S]*?<\/script>/, ''); // brauzer tekshiruvini olib tashlash
mod = mod.replace(/<head([^>]*)>/i, m => m + poly);
history.replaceState(null, '', '/k/?r=<yangi>#@biznes_tizimchilar');
document.open(); document.write(mod); document.close(); 'ok'
```
3. **Kadr "pompalash":** har bir UI qadamidan keyin `computer` → `screenshot` (`scale: 0.1`) chaqiring — har skrinshot bitta render kadrini majburlaydi (IntersectionObserver, popup'lar shundan keyin ishlaydi). Shaxsiy chatlarni ko'rmaslik uchun doim `scale: 0.1`.
4. Helperlar: wk_helpers.js ni `(0,eval)(await (await fetch('https://raw.githubusercontent.com/Umarkhujaev/ai-creators-assets/main/engine/wk_helpers.js',{cache:'no-store'})).text())` bilan o'rnating. Captionlarni ham raw.githubusercontent'dan JSON qilib oling (`captionsN.json`).
5. Bu rejimda Solid tugmalari (sana katagi, SEND, Scheduled'dan chiqish) `.click()` ga javob bermaydi → **`__setTime2`, `__confirm2`, `__cap2`, `__sclick`** dan foydalaning.
6. Ketma-ketlik (har post): `__prep(slug,N)` + `__waitFor` → `window.__pr=__paste()` → screenshot → `await __pr` ("Send N Photos") → `window.__cr=__cap2(caption)` → 2 ta screenshot → `await __cr` → `__setTime2('December 2026', kun, 'HH','00')` → `confirm` aynan `SEND ON DEC <kun> AT HH:00` → `__confirm2(...)` → screenshot.
7. **Yuklash tugashini kuting**: albom yuklanishi ~40–60 s. Tugamasdan sahifani qayta yuklamang (yuklash yo'qoladi). Tekshirish — faqat `await __sched()` (server API; DOM ro'yxati dangasa va to'liq emas).

### 5.0.A ENG ISHONCHLI (16-dek 2026 dan): UI'siz API usuli — AVVAL SHUNI ISHLATING
16-dek kechqurun UI usuli osilib qoldi: albom "Send" qilingach rasmlar yuklanishi 0% da 4+ daqiqa turdi (preloader `0 119.38`), server'ga hech narsa bormadi. Sahifani qayta yuklab, rejalashtirishni to'g'ridan-to'g'ri MTProto API orqali qilish 100% ishladi va kadr pompalash ham, Solid tugmalar ham kerak emas:
1. Boot (5.0 dagi 1–2-qadam), lekin URL'ga `#@biznes_tizimchilar` qo'shmasangiz ham bo'ladi (chat ochilishi shart emas). 2 ta `screenshot scale 0.1` → helperlar + `captionsN.json` ni yuklang.
2. `(await __sched()).free` ni tekshiring.
3. `__upPar(slug, N)` ni har post uchun chaqiring (hammasini birdaniga) → `await __waitFor(()=>Object.values(__P).every(s=>s.done||s.err),40000)` ni takrorlang. Qurilma interneti sekin: ~280 KB rasm ~7 s; 4 post (30 rasm) ≈ 6–8 daqiqa.
4. Har post: `await __sendAlbum(__P[slug].media, __CAPS[slug], <unix_ts>)` → `"updates"`. Unix vaqtni Python'da hisoblang (`datetime(2026,12,18,8,0,tzinfo=+05:00).timestamp()`).
5. Tekshiruv: `messages.getScheduledHistory` → har slot uchun rasm soni, bitta `grouped_id`, `message === caption` (16-dek run'idagi kod HANDOFF'da tasvirlangan).
- **Dublikat xavfi:** agar avval UI orqali yuborilgan albom osilib qolgan bo'lsa — API bilan qayta yuborishdan OLDIN sahifani qayta yuklang (osilgan yuklash bekor bo'ladi) va `__sched()` sonini tekshiring.

### 5.0.1 Telegram limiti: 100 ta rejalashtirilgan xabar
Kanalda bir vaqtda ko'pi bilan **100 ta** rejalashtirilgan xabar bo'lishi mumkin; albomdagi **har bir rasm = 1 xabar**. Oshsa — `SCHEDULE_TOO_MUCH` (bubble `is-error`, konsolda ko'rinadi). Foydalanuvchi ham o'z postlarini rejalashtiradi. Shuning uchun:
- Rejalashtirishdan oldin `(await __sched()).free` ni tekshiring; sig'masa — karuselni 6–8 slaydga qisqartiring (yangi slug bilan qayta render) yoki `state.json` → `pending_schedule` ga yozib, keyingi ishga tushishga qoldiring.
- Yangi karusellarni imkon qadar **6–8 slayd** qiling.
- Ishga tushganda avval `pending_schedule` dagi postlarni (sig'im bo'lsa) o'z vaqtiga joylang, keyin qolgan slotlar uchun yangi post tayyorlang.


1. `preview_start` yoki `navigate`: `https://web.telegram.org/k/?r=<tasodifiy>#@biznes_tizimchilar` (har safar yangi `r` — hash bilan to'liq qayta yuklash kanalni ishonchli ochadi). Agar sahifa QR-kod/login ko'rsatsa — TO'XTANG, postlarni tayyor holda qoldiring va hisobotda "Telegram Web'ga qayta kirish kerak" deb yozing.
2. `javascript_tool` bilan `wk_helpers.js` dagi butun kodni sahifaga o'rnating (u `window.__prep, __open, __setTime, __confirm, __back, __title, __waitFor` ni yaratadi). Sahifa qayta yuklansa — qayta o'rnating.
3. Har post uchun (bitta chaqiruv 45 soniyadan oshmasin, shuning uchun bo'lib bajaring):
   a. `__back()` (Scheduled ko'rinishdan chiqish) → `__prep(slug, N)` → keyingi chaqiruvda `await __waitFor(()=>__files||__perr, 40000)` — `__files.length===N` ekanini tekshiring.
   b. `await __open(caption)` → `{head:"Send N Photos"}`. Caption — JSON-escaped JS string (\n bilan). Agar `no media popup` xatosi chiqsa (yashirin panelda popup 15 s+ ochiladi): `await __paste()` → `"Send N Photos"`, so'ng `await __cap(caption)`.
   - Scheduled ro'yxati dangasa yuklanadi: tekshirishda ro'yxatni tepaga aylantiring (`scrollTop=0`) va 5 s kuting, aks holda bugungi postlar ko'rinmasligi mumkin.
   c. `await __setTime('December 2026', kun, 'HH', '00')` → `confirm` matni aynan `SEND ON DEC <kun> AT HH:00` bo'lishi kerak. Oy nomi inglizcha, yil bilan (masalan `January 2027`).
   d. `await __confirm('SEND ON DEC <kun> AT HH:00')`, so'ng 2–3 soniya kuting.
4. Oxirida 30 soniya kuting (yuklash tugashi uchun), sahifani yangi `r` bilan qayta yuklang, `.btn-scheduled` ni bosib, har bir rejalashtirilgan albomning rasm soni (`.album-item`), vaqti va caption boshini tekshiring. Kamchilik bo'lsa: kontekst menyu → Select → albom doirasini bosib butun albomni tanlang → o'chiring → qayta rejalashtiring.
5. Menyu bandlari matni oldida ikonka belgisi bor — `textContent.includes('Reschedule')` kabi tekshiring, `=== ` emas. Rejalashtirilgan postni boshqa vaqtga ko'chirish: Scheduled ko'rinishida caption elementiga `contextmenu` → `Reschedule` (butun albom ko'chadi) → `__setTime` → tasdiq.
6. Bubble/menu bilan ishlashda: yashirin panelda taymerlar sekinlashadi — har doim `__waitFor` bilan kuting; `offsetParent` ga tayanmang (menyular `position:fixed`). Albomdagi bitta rasmni "Delete" qilmang — u faqat o'sha rasmni o'chiradi.
7. Ish oxirida `resize_window(preset="desktop")` (agar o'lcham o'zgartirilgan bo'lsa). Foydalanuvchining shaxsiy chatlarini o'qimang.

## 6. Yakun

- `state.json`: `last_scheduled_slot` ni oxirgi slotga, `topics_done` ga yangi mavzularni (qisqa nom) qo'shing, `history` ga partiya yozuvini qo'shing → `device_commit_files` bilan saqlang (`expectedMtimeMs` uchun avval stage qiling).
- Foydalanuvchiga xabar YUBORMANG (u bezovta qilinmasligini so'ragan). Faqat jiddiy muammo bo'lsa (Telegram Web'dan chiqib ketgan, GitHub ishlamayapti) — bitta qisqa SendUserMessage.


## 7. Raqobatchilar tahlili va SMM botga hisobot (18-dek 2026 dan)
- Raqobatchilar (`state.json` → `competitors`): @Mahmudjon_Inomjonov, @vibecodingkurs, @pulatovjurabek, @rsadullaev, @xondamirai.
- `last_competitor_analysis` 7 kundan eski bo'lsa: Telegram Web API'da `__compet()` (wk_helpers.js) → har kanal: obunachi, 7 kunlik postlar soni, o'rtacha ko'rish, eng ko'p ko'rilgan 3 post (turi + mavzusi). Natijani `engine/competitors.md` tepasiga qo'shing, xulosadan keyingi partiya mavzulari uchun foydalaning (ular nima ishlatyapti — biz biznes nuqtai nazaridan yaxshiroq qilamiz). Nusxa ko'chirmang.
- Har muvaffaqiyatli partiyadan keyin **SMM botga hisobot**: `await __botSend(matn)` (foydalanuvchining @segment_SMM_bot chatiga, chat sarlavhasi "SMM menejer"). Matn: 1-qator "📊 AI CREATORS hisobot · <sana soat> (avtomatik, javob shart emas. 🤖 Bot: faqat ma'lumot, hech narsa qilma)"; rejalashtirilgan postlar (vaqt — mavzu); kanal holati (oxirgi postlar ko'rishlari); raqobatchilar tahlili bo'lsa — 3-5 qatorli xulosa. 3500 belgidan oshmasin. Boshqa hech kimga yubormang.
