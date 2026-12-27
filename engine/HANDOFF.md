> **18-dek 23:55 yangilanish:** 100 -> 22-dek 18:00, 101 -> 23-dek 06:00 ko'chirildi; 102 -> 23-dek 12:00, 103 -> 23-dek 18:00 (pending, limit bo'shashi bilan). Vazifa matni 06/12/18 ga yangilangan (foydalanuvchi tasdiqladi). Hamma narsa 06/12/18 ritmida.

# AI CREATORS SMM — holat (18-dekabr 2026, ~23:25 Toshkent)

## Vazifa
"BIZNES TIZIMCHILARI | RAQAMLI G'OYALAR" (https://t.me/biznes_tizimchilar) kanaliga Claude/Anthropic yangiliklari va foydali qo'llanmalar bo'yicha karusel postlar (rasm + caption). Kuniga 3 marta: 06:00, 12:00, 18:00 (Asia/Tashkent; 18-dekdan, WORKFLOW'ga qarang). 23:00–06:00 post yo'q. Hammasi jim: ekran, sichqoncha, Telegram Desktop'ga tegmaslik, foydalanuvchiga bildirishnoma yubormaslik. Rejali vazifa har 6 soatda ishga tushadi (trigger_id: trig_01UwduMcFPzEu6i7wLLDha2Q).

## Qayerda nima
- Repo: `Umarkhujaev/ai-creators-assets` (main)
  - `engine/WORKFLOW.md` — to'liq yo'riqnoma (**5.0.A — yangi API usuli, birinchi shuni ishlating**)
  - `engine/kit.py` — dizayn + `render()` + `contact_sheet()` (1080×1350 PNG)
  - `engine/batch14.py`, `captions14.py/.json` — oxirgi namunalar (+ `table()`, `keys()`, `groups()`, `two_cols()`) (`hd()`, `pb()` — raw HTML'da `*urg'u*` ishlashi uchun)
  - `engine/wk_helpers.js` — Telegram Web helperlari (+ yangi: `__upPhoto, __upPar, __sendAlbum, __api, __rid, __ents`)
  - `engine/state.json` — last_scheduled_slot, pending_schedule, topics_done, history
  - `posts/<slug>/NN.png` — rasmlar

## Hozirgi holat
- `last_scheduled_slot`: **2026-12-22T20:00+05:00** (server API bilan tekshirilgan)
- 22-dek 16:00 — 100_claude-office (8), 20:00 — 101_biznes-avtopilot (10). Jami **97/100**.
- **AVVAL `pending_schedule`:** 102_claude-username → 23-dek 08:00; 103_kichik-biznes-plagini → 23-dek 12:00 (rasmlar `posts/`, izohlar `captions14.json`, limit sababli kutmoqda). Keyin odatiy ritm: **23-dek 18:00, 24-dek 06:00, 12:00, ...** Keyingi slug: **104_...**
- 18-dek 23:05 da foydalanuvchining boshqa chati jadvalni 06/12/18 ga o'tkazdi (WORKFLOW). 100–103 uchun 22-dek 16:00, 20:00 va 23-dek 08:00, 12:00 ni foydalanuvchi alohida tanladi — bu faqat shu partiya uchun istisno. Trigger prompti hali 08/12/16/20 deydi: foydalanuvchidan so'raldi. Yuborishdan oldin har doim `__sched()` bilan slot bo'shligini tekshiring.
- Foydalanuvchi (18-dek): qo'llanmalar kuchli bo'lsin, Claude bilan biznesni avtomatlashtirish/yengillashtirish mavzusi va izohi bo'lsin.
- Ko'rib chiqish boti (18-dek partiyasi uchun so'ralgan): @segment_SMM_bot.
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
- /buddy Claude Code'ga qaytdi (15-dek, 3-yanvargacha)
- Shtatlar Anthropic va boshqalarga qarshi da'vo (16-dek, Nyu-Meksiko boshchiligida) — ehtiyotkor, neytral
- Anthropic 'HHH robots' va 'pretraining misalignment' tadqiqotlari (dek, alignment.anthropic.com)
- Claude Partner Network: Samsung SDS, LG CNS, SK AX rezellerlar (15-dek) — tekshirib yozing
- Artefaktni desktop ilova sifatida o'rnatish ("Install as app", beta) — tekshirib yozing
- Claude Desktop v19.28495.1: Design va Slides GA (admin sozlamalari), MCP fayl yuklash — tekshirib yozing
- Claude Code 2.1.347 chuqurroq: /desktop, MCP tasks, CLAUDE_CONFIG_DIR (dasturchilar uchun)
- Claude akkauntlarini qayta sotish (FT, 16-dek) — xavfsizlik/qoidalar burchagi bilan
- Vidjetlar uchun 8 ta tayyor g'oya/prompt (davomi)
- Voice mode'da gaplashib turib vazifa berish (17-dek, Pro/Max/Ultra/Team)
- Claude desktop v19.39161.1 (17-dek): uzilgan vazifalar davom etadi — tekshirib yozing
- Qo'llanmalar: Notion/Gmail konnektor workflow, mijozlar bilan ishlash CRM, Telegram kanal uchun kontent-reja
