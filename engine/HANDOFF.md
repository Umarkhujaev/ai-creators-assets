# AI CREATORS SMM — holat (15-dekabr 2026, ~09:50 Toshkent)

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
- `last_scheduled_slot`: **2026-12-16T12:00+05:00**
- Bu partiya (8, `batch8.py`, `captions8.py`), Scheduled ro'yxatida qayta yuklab tekshirilgan:
  - 15-dek 16:00 — 71_claude-vidjetlar (8), 20:00 — 72_claude-science-16dek (7)
  - 16-dek 08:00 — 73_matn-tahriri (10), 12:00 — 74_stars-tolov-bot (9)
- DIQQAT: Scheduled ro'yxatida foydalanuvchi/boshqa sessiya qo'ygan postlar ham bor (biz to'plami + ko'chirilgan eski postlar):
  - 15-dek 12:00 Jarayon xaritasi (6), 18:00 Tijoriy taklif (9)
  - 16-dek 06:00 SOP (5) ⚠️ tungi oraliqqa yaqin (07:00 dan oldin), 12:01 PDF, 18:00 62_qaror-qabul-qilish (9)
  - 17-dek 12:01 PDF, 18:00 63_rezyume-cv (10); 18-dek 06:00 64_reels-subtitr (9) ⚠️
  - Ularga TEGMANG (foydalanuvchi qarori). Keyingi partiya bilan vaqt to'qnashmasin: 16-dek 18:00 band.
- Keyingi bo'sh slotlar: **16-dek 16:00, 20:00; 17-dek 08:00, 12:00**. Keyingi slug raqami: **81_...** (namuna: batch8.py, captions8.py)
- Scheduled ro'yxati virtual/dangasa: to'liq ro'yxat uchun scrollTop=0 → 4 s, so'ng 500 px qadam bilan pastga aylantirib, har qadamda bubble'larni yig'ing (Map) — bir martada hammasi DOM'da bo'lmaydi.
- Ogohlantirish: oxirgi albom serverga sekin yetib borishi mumkin. Qayta yuklab ko'rinmasa — darhol qayta rejalashtirmang, 2–3 daqiqa kutib yana tekshiring.

## Usul (ishlaydi)
1. WebSearch: claude.com/changelog, releasebot.io/updates/anthropic/claude, anthropic.com/news — faktlarni tekshirish.
2. `batchN.py` → render → `maybe_overflow` bo'sh → contact sheet'ni ko'rish → captions ≤1000 belgi.
3. `posts/<slug>/` ga push.
4. Claude ichki brauzeri (mcp__remote-devices__Claude_Browser__*): `https://web.telegram.org/k/?r=<yangi>#@aicreators_page` → wk_helpers.js o'rnatish → `__back()`, `__prep(slug,N)` + `__waitFor` → `__paste()` → `__cap(caption)` + `__setTime('December 2026', kun, 'HH','00')` → `__confirm('SEND ON DEC <kun> AT HH:00')`. Oxirida qayta yuklab `.btn-scheduled` orqali tekshirish. Telegram Web login holatda.
5. state.json yangilash va push.

## Mavzu g'oyalari (hali qilinmagan)
- 17-dekabr: Claude Duet vebinari (11:00 PT) — eslatma 16-dek kechgacha
- Claude Code 2.1.345–346 (resumable workflows `p` in /workflows, /changelog, Entra ID/Workforce Identity login), VS Code build xatosini terminalni nusxalamasdan so'rash (13-dek)
- Vidjetlar uchun 8 ta tayyor g'oya/prompt (davomi), Anthropic Russell/Nasdaq-100 ga kirishi (21-dek, ehtiyotkor — moliyaviy maslahat emas)
- Claude Tag Slack'da (8-dek, Team/Enterprise), QuickBooks plagini (faqat AQSh)
- Qo'llanmalar: email marketing, YouTube tavsif SEO, Claude bilan o'qish/konspekt, Notion/Gmail konnektor workflow
- Status sahifasi yangilandi (11-dek), Compliance API loyiha o'chirish
