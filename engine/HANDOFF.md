# AI CREATORS SMM — holat (13-dekabr 2026, ~11:15 Toshkent)

## Vazifa
"AI CREATORS | SEGMENT" (https://t.me/aicreators_page) kanaliga Claude/Anthropic yangiliklari va foydali qo'llanmalar bo'yicha karusel postlar (rasm + caption). Kuniga 4 marta: 08:00, 12:00, 16:00, 20:00 (Asia/Tashkent). 23:00–07:00 post yo'q. Hammasi jim: ekran, sichqoncha, Telegram Desktop'ga tegmaslik, foydalanuvchiga bildirishnoma yubormaslik. Rejali vazifa har 6 soatda ishga tushadi (trigger_id: trig_01UwduMcFPzEu6i7wLLDha2Q).

## Qayerda nima
- Repo: `Umarkhujaev/ai-creators-assets` (main)
  - `engine/WORKFLOW.md` — to'liq yo'riqnoma (asosiy hujjat)
  - `engine/kit.py` — dizayn + `render()` + `contact_sheet()` (1080×1350 PNG)
  - `engine/example_posts.py`, `batch4.py`, `batch5.py` — namunalar
  - `engine/captions4.py`, `captions5.py` — caption namunalari
  - `engine/wk_helpers.js` — Telegram Web helperlari (__prep, __paste, __cap, __setTime, __confirm, __back)
  - `engine/state.json` — last_scheduled_slot, topics_done, history
  - `posts/<slug>/NN.png` — rasmlar (jsDelivr orqali Telegram Web yuklaydi)
- Kompyuterdagi `C:\Users\Owner\Downloads\AI_CREATORS_engine\` — rejali vazifaga ulanmagan, shuning uchun state faqat GitHub'da.

## Hozirgi holat
- `last_scheduled_slot`: **2026-12-15T12:00+05:00**
- Rejalashtirilgan (Scheduled ro'yxatida tekshirilgan):
  - 11-dek 12:00 — 22_xato-promptlar (5 rasm, hozir chiqdi), 16:00 — 31_claude-explore, 20:00 — 32_kontent-reja-30kun
  - 12-dek 08:00 — 33_design-14-dekabr, 12:00 — 34_youtube-paket, 16:00 — 41_claude-duet (9), 20:00 — 42_excel-promptlar (9)
  - 13-dek 08:00 — 43_mitti-sayyora (8), 12:00 — 44_landing-sinov (9), 16:00 — 51_xavf-hisoboti (8), 20:00 — 52_dispatch-yopildi (8)
  - 14-dek 08:00 — 53_til-organish (10), 12:00 — 54_tijoriy-taklif (9), 16:00 — 61_amodei-yil-odami (8), 20:00 — 62_qaror-qabul-qilish (9)
  - 15-dek 08:00 — 63_rezyume-cv (10), 12:00 — 64_reels-subtitr (9)
- Keyingi bo'sh slot: **15-dek 16:00**. Keyingi slug raqami: **71_...** (namuna: batch7.py, captions7.py)
- Scheduled ro'yxati dangasa: kunlar guruhi ko'rinmasa, `scrollTop=0` → 4 s → `scrollTop=scrollHeight` → 4 s, kerak bo'lsa yana qayta yuklang (13-dek: 2-urinishda ko'rindi).
- Ogohlantirish: oxirgi albom serverga sekin yetib borishi mumkin. Qayta yuklab ko'rinmasa — darhol qayta rejalashtirmang, 2–3 daqiqa kutib yana tekshiring (12-dek dublikat bo'lgan, o'chirildi).

## Usul (ishlaydi)
1. WebSearch: claude.com/changelog, releasebot.io/updates/anthropic/claude, anthropic.com/news — faktlarni tekshirish.
2. `batchN.py` → render → `maybe_overflow` bo'sh → contact sheet'ni ko'rish → captions ≤1000 belgi.
3. `posts/<slug>/` ga push.
4. Claude ichki brauzeri (mcp__remote-devices__Claude_Browser__*): `https://web.telegram.org/k/?r=<yangi>#@aicreators_page` → wk_helpers.js o'rnatish → `__back()`, `__prep(slug,N)` + `__waitFor` → `__paste()` → `__cap(caption)` + `__setTime('December 2026', kun, 'HH','00')` → `__confirm('SEND ON DEC <kun> AT HH:00')`. Oxirida qayta yuklab `.btn-scheduled` orqali tekshirish. Telegram Web login holatda.
5. state.json yangilash va push.

## Mavzu g'oyalari (hali qilinmagan)
- 60 Minutes intervyusining to'liq mazmuni (efirdan keyin yangi iqtiboslar bo'lsa), Claude Code 2.1.345–346 (resumable workflows, Entra ID), Async tools
- Claude Tag Slack'da (8-dek, Team/Enterprise), QuickBooks plagini (faqat AQSh), Async tools (dasturchilar uchun)
- Qo'llanmalar: matn tahriri promptlari, Telegram bot + to'lov (Reels subtitr va CV qilindi)
- Claude Code dekabr: /plugin install <git>, skill'larni fonda ishga tushirish, bulutli rejali vazifalar (cron)
- Artifact taklifini boshqa email bilan qabul qilish (10-dek); Status sahifasi yangilandi (11-dek)
- 14-dekabr design eslatmasi 52 caption'ida berildi
- 17-dekabr: Claude Duet vebinari (11:00 PT)
