# AI CREATORS SMM — holat (16-dekabr 2026, ~22:00 Toshkent)

## Vazifa
"AI CREATORS | SEGMENT" (https://t.me/aicreators_page) kanaliga Claude/Anthropic yangiliklari va foydali qo'llanmalar bo'yicha karusel postlar (rasm + caption). Kuniga 4 marta: 08:00, 12:00, 16:00, 20:00 (Asia/Tashkent). 23:00–07:00 post yo'q. Hammasi jim: ekran, sichqoncha, Telegram Desktop'ga tegmaslik, foydalanuvchiga bildirishnoma yubormaslik. Rejali vazifa har 6 soatda ishga tushadi (trigger_id: trig_01UwduMcFPzEu6i7wLLDha2Q).

## Qayerda nima
- Repo: `Umarkhujaev/ai-creators-assets` (main)
  - `engine/WORKFLOW.md` — to'liq yo'riqnoma (**5.0.A — yangi API usuli, birinchi shuni ishlating**)
  - `engine/kit.py` — dizayn + `render()` + `contact_sheet()` (1080×1350 PNG)
  - `engine/batch11.py`, `captions11.py/.json` — oxirgi namunalar (`hd()`, `pb()` — raw HTML'da `*urg'u*` ishlashi uchun)
  - `engine/wk_helpers.js` — Telegram Web helperlari (+ yangi: `__upPhoto, __upPar, __sendAlbum, __api, __rid, __ents`)
  - `engine/state.json` — last_scheduled_slot, pending_schedule, topics_done, history
  - `posts/<slug>/NN.png` — rasmlar

## Hozirgi holat
- `last_scheduled_slot`: **2026-12-18T20:00+05:00** (server API bilan tekshirilgan)
- 16-dek kechki run joyladi: 18-dek 08:00 — 88_claude-code-ovoz (7), 12:00 — 89_vite-xavfsizlik (8), 16:00 — 90_43k-agent (7), 20:00 — 91_narx-belgilash (8).
- Rejalashtirilgan jami: **85/100** (free 15). 17-dek postlari chiqqach (~45 ta) sig'im bo'shaydi. 18-dek 06:00 — foydalanuvchining 64_reels-subtitr posti, 17-dek 12:01 PDF, 18:00 rezyume — TEGMANG.
- Keyingi bo'sh slotlar: **19-dek 08:00, 12:00, 16:00, 20:00**. Keyingi slug: **92_...**

## Usul
1. WebSearch: releasebot.io/updates/anthropic (+ /claude, /claude-code), aiweekly.co/ai-news-today/anthropic-news, ikkinchi manba bilan tekshiring. support.claude.com va claude.com/changelog WebFetch'da ko'pincha ruxsat so'raydi — WebSearch natijasidagi havolalardan foydalaning.
2. `batchN.py` → render → `maybe_overflow` bo'sh → kattaroq contact sheet (har post alohida, 4 ustun, 540×675) → captions ≤1000 belgi. Karusellar 6–8 slayd.
3. `posts/<slug>/` ga push.
4. Telegram Web: WORKFLOW 5.0 boot (robots.txt → document.write + rAF polyfill) → **5.0.A API usuli** (`__upPar` hammasini parallel, keyin `__sendAlbum(media, caption, unix_ts)`). UI usuli (5.0 6-qadam) zaxira.
5. Tekshirish — `messages.getScheduledHistory` (rasm soni, grouped_id, caption).
6. state.json, HANDOFF yangilash va push.

## Mavzu g'oyalari (hali qilinmagan)
- Claude Partner Network: Samsung SDS, LG CNS, SK AX rezellerlar (15-dek) — tekshirib yozing
- Artefaktni desktop ilova sifatida o'rnatish ("Install as app", beta) — tekshirib yozing
- Claude Desktop v19.28495.1: Design va Slides GA (admin sozlamalari), MCP fayl yuklash — tekshirib yozing
- Claude Code 2.1.347 chuqurroq: /desktop, MCP tasks, CLAUDE_CONFIG_DIR (dasturchilar uchun)
- Claude akkauntlarini qayta sotish (FT, 16-dek) — xavfsizlik/qoidalar burchagi bilan
- Vidjetlar uchun 8 ta tayyor g'oya/prompt (davomi)
- Qo'llanmalar: Notion/Gmail konnektor workflow, mijozlar bilan ishlash CRM, Telegram kanal uchun kontent-reja, YouTube Shorts sarlavha A/B, podkast montaj
