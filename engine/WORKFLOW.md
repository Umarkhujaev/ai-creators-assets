# AI CREATORS — kunlik avtomatik kontent jarayoni

Kanal: **AI CREATORS | SEGMENT** — https://t.me/aicreators_page (Telegram Desktop'da "Kanallar" papkasida).
Til: o'zbekcha (lotin). Auditoriya: AI bilan ishlaydigan kreatorlar, SMMchilar, startapchilar, o'quvchilar.
Jadval: har 4 soatda bitta post — **08:00, 12:00, 16:00, 20:00** (Asia/Tashkent). **23:00 dan 07:00 gacha hech qachon post qo'ymang** (foydalanuvchi talabi). Kuniga 4 ta post; har ishga tushishda keyingi 4 ta slot.

Bu papkadagi fayllar:
- `kit.py` — dizayn tizimi + `render(posts, outdir)` + `contact_sheet(outdir, png)`. 1080×1350 PNG.
- `example_posts.py` — 7 ta tayyor karusel namunasi (sifat etaloni). Yangi postlarni shu uslubda yozing.
- `state.json` — oxirgi rejalashtirilgan vaqt va avval chiqqan mavzular. **Har ishdan keyin yangilang.**
- `batches/` — har partiyaning `batch.py`, `captions.json`, rasmlari (`batches/<YYYY-MM-DD>/<slug>/NN.png`).

## 1. Qaysi vaqtlarni to'ldirish (kanal sarlavhasi: "AI CREATORS | SEGMENT")

1. `state.json` dan `last_scheduled_slot` ni o'qing.
2. Keyingi 4 ta slot: `last_scheduled_slot` dan keyingi 08/12/16/20 lar. Agar u o'tmishda bo'lsa (yoki 1 soatdan kam qolgan bo'lsa), hozirgi vaqtdan kamida 1 soat keyingi birinchi slotdan boshlang.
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

1. `preview_start` yoki `navigate`: `https://web.telegram.org/k/?r=<tasodifiy>#@aicreators_page` (har safar yangi `r` — hash bilan to'liq qayta yuklash kanalni ishonchli ochadi). Agar sahifa QR-kod/login ko'rsatsa — TO'XTANG, postlarni tayyor holda qoldiring va hisobotda "Telegram Web'ga qayta kirish kerak" deb yozing.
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
