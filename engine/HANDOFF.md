# AI CREATORS SMM — holat (17-dekabr 2026, ~22:30 Toshkent)

## Vazifa
"AI CREATORS | SEGMENT" (https://t.me/aicreators_page) kanaliga Claude/Anthropic yangiliklari va foydali qo'llanmalar bo'yicha karusel postlar (rasm + caption). Kuniga 4 marta: 08:00, 12:00, 16:00, 20:00 (Asia/Tashkent). 23:00–07:00 post yo'q. Hammasi jim: ekran, sichqoncha, Telegram Desktop'ga tegmaslik, foydalanuvchiga bildirishnoma yubormaslik. Rejali vazifa har 6 soatda ishga tushadi (trigger_id: trig_01UwduMcFPzEu6i7wLLDha2Q).

## Qayerda nima
- Repo: `Umarkhujaev/ai-creators-assets` (main)
  - `engine/WORKFLOW.md` — to'liq yo'riqnoma (**5.0.A — yangi API usuli, birinchi shuni ishlating**)
  - `engine/kit.py` — dizayn + `render()` + `contact_sheet()` (1080×1350 PNG)
  - `engine/batch12.py`, `captions12.py/.json` — oxirgi namunalar (+ `groups()`, `two_cols()`) (`hd()`, `pb()` — raw HTML'da `*urg'u*` ishlashi uchun)
  - `engine/wk_helpers.js` — Telegram Web helperlari (+ yangi: `__upPhoto, __upPar, __sendAlbum, __api, __rid, __ents`)
  - `engine/state.json` — last_scheduled_slot, pending_schedule, topics_done, history
  - `posts/<slug>/NN.png` — rasmlar

## Hozirgi holat
- `last_scheduled_slot`: **2026-12-19T20:00+05:00** (server API bilan tekshirilgan)
- 17-dek kechki run joyladi: 19-dek 08:00 — 92_claude-bilan-kirish (8), 12:00 — 93_youtube-ab-sarlavha (8), 16:00 — 94_claude-izni-yashirdi (8), 20:00 — 95_yil-yakuni-reja (8).
- Rejalashtirilgan jami: **71/100** (free 29). 18-dek 06:00 — foydalanuvchining 64_reels-subtitr posti — TEGMANG.
- Keyingi bo'sh slotlar: **20-dek 08:00, 12:00, 16:00, 20:00**. Keyingi slug: **96_...**
- Qurilma interneti juda sekin bo'lishi mumkin: avval `__prefetch(slugs, 8)` (wk_helpers.js oxirida), `__PF.done` ni kuting, keyin `__upPar`.

## Usul
1. WebSearch: releasebot.io/updates/anthropic (+ /claude, /claude-code), aiweekly.co/ai-news-today/anthropic-news, ikkinchi manba bilan tekshiring. support.claude.com va claude.com/changelog WebFetch'da ko'pincha ruxsat so'raydi — WebSearch natijasidagi havolalardan foydalaning.
2. `batchN.py` → render → `maybe_overflow` bo'sh → kattaroq contact sheet (har post alohida, 4 ustun, 540×675) → captions ≤1000 belgi. Karusellar 6–8 slayd.
3. `posts/<slug>/` ga push.
4. Telegram Web: WORKFLOW 5.0 boot (robots.txt → document.write + rAF polyfill) → **5.0.A API usuli** (`__upPar` hammasini parallel, keyin `__sendAlbum(media, caption, unix_ts)`). UI usuli (5.0 6-qadam) zaxira.
5. Tekshirish — `messages.getScheduledHistory` (rasm soni, grouped_id, caption).
6. state.json, HANDOFF yangilash va push.

## Mavzu g'oyalari (hali qilinmagan)
- Claude profillari va @username (15-dek, Max/Ultra beta, claude.ai/u/<nom>, 100 tagacha artefakt) — support.claude.com/en/articles/18519800
- Claude for Word redlining (16-dek, tracked changes, Pro+) va MCP tunnels GA (Enterprise)
- /buddy Claude Code'ga qaytdi (15-dek, 3-yanvargacha)
- Shtatlar Anthropic va boshqalarga qarshi da'vo (16-dek, Nyu-Meksiko boshchiligida) — ehtiyotkor, neytral
- Anthropic 'HHH robots' va 'pretraining misalignment' tadqiqotlari (dek, alignment.anthropic.com)
- Claude Partner Network: Samsung SDS, LG CNS, SK AX rezellerlar (15-dek) — tekshirib yozing
- Artefaktni desktop ilova sifatida o'rnatish ("Install as app", beta) — tekshirib yozing
- Claude Desktop v19.28495.1: Design va Slides GA (admin sozlamalari), MCP fayl yuklash — tekshirib yozing
- Claude Code 2.1.347 chuqurroq: /desktop, MCP tasks, CLAUDE_CONFIG_DIR (dasturchilar uchun)
- Claude akkauntlarini qayta sotish (FT, 16-dek) — xavfsizlik/qoidalar burchagi bilan
- Vidjetlar uchun 8 ta tayyor g'oya/prompt (davomi)
- Qo'llanmalar: Notion/Gmail konnektor workflow, mijozlar bilan ishlash CRM, Telegram kanal uchun kontent-reja, YouTube Shorts sarlavha A/B, podkast montaj
