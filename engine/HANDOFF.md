# AI CREATORS SMM — holat (18-dekabr 2026, ~17:30 Toshkent)

## Vazifa
"AI CREATORS | SEGMENT" (https://t.me/aicreators_page) kanaliga Claude/Anthropic yangiliklari va foydali qo'llanmalar bo'yicha karusel postlar (rasm + caption). Kuniga 4 marta: 08:00, 12:00, 16:00, 20:00 (Asia/Tashkent). 23:00–07:00 post yo'q. Hammasi jim: ekran, sichqoncha, Telegram Desktop'ga tegmaslik, foydalanuvchiga bildirishnoma yubormaslik. Rejali vazifa har 6 soatda ishga tushadi (trigger_id: trig_01UwduMcFPzEu6i7wLLDha2Q).

## Qayerda nima
- Repo: `Umarkhujaev/ai-creators-assets` (main)
  - `engine/WORKFLOW.md` — to'liq yo'riqnoma (**5.0.A — yangi API usuli, birinchi shuni ishlating**)
  - `engine/kit.py` — dizayn + `render()` + `contact_sheet()` (1080×1350 PNG)
  - `engine/batch13.py`, `captions13.py/.json` — oxirgi namunalar (+ `keys()`, `groups()`, `two_cols()`) (`hd()`, `pb()` — raw HTML'da `*urg'u*` ishlashi uchun)
  - `engine/wk_helpers.js` — Telegram Web helperlari (+ yangi: `__upPhoto, __upPar, __sendAlbum, __api, __rid, __ents`)
  - `engine/state.json` — last_scheduled_slot, pending_schedule, topics_done, history
  - `posts/<slug>/NN.png` — rasmlar

## Hozirgi holat
- `last_scheduled_slot`: **2026-12-20T20:00+05:00** (server API bilan tekshirilgan)
- 18-dek run joyladi: 20-dek 08:00 — 96_quick-write-ovoz (8), 12:00 — 97_podkast-montaj (8), 16:00 — 98_claude-conjectures (8), 20:00 — 99_yangi-yil-savdosi (8).
- Rejalashtirilgan jami: **72/100** (free 28).
- Keyingi bo'sh slotlar: **21-dek 08:00, 12:00, 16:00, 20:00**. Keyingi slug: **100_...**
- WebFetch: faqat WebSearch natijasida chiqqan havolalarni oching — boshqa URL foydalanuvchiga ruxsat so'rovi yuboradi (uni bezovta qiladi).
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
- Claude PowerPoint slaydlarni parallel quradi va Outlook GA (16-dek) — Microsoft 365 to'plami
- Voice mode'da gaplashib turib vazifa berish (17-dek, Pro/Max/Ultra/Team)
- Claude desktop v19.39161.1 (17-dek): uzilgan vazifalar davom etadi — tekshirib yozing
- Qo'llanmalar: Notion/Gmail konnektor workflow, mijozlar bilan ishlash CRM, Telegram kanal uchun kontent-reja
