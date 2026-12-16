# AI CREATORS SMM — holat (16-dekabr 2026, ~09:45 Toshkent)

## Vazifa
"AI CREATORS | SEGMENT" (https://t.me/aicreators_page) kanaliga Claude/Anthropic yangiliklari va foydali qo'llanmalar bo'yicha karusel postlar (rasm + caption). Kuniga 4 marta: 08:00, 12:00, 16:00, 20:00 (Asia/Tashkent). 23:00–07:00 post yo'q. Hammasi jim: ekran, sichqoncha, Telegram Desktop'ga tegmaslik, foydalanuvchiga bildirishnoma yubormaslik. Rejali vazifa har 6 soatda ishga tushadi (trigger_id: trig_01UwduMcFPzEu6i7wLLDha2Q).

## Qayerda nima
- Repo: `Umarkhujaev/ai-creators-assets` (main)
  - `engine/WORKFLOW.md` — to'liq yo'riqnoma (**5.0 va 5.0.1 bo'limlari yangi — albatta o'qing**)
  - `engine/kit.py` — dizayn + `render()` + `contact_sheet()` (1080×1350 PNG)
  - `engine/batch10.py`, `captions10.py/.json` — oxirgi namunalar
  - `engine/wk_helpers.js` — Telegram Web helperlari (+ yangi: __sclick, __setTime2, __confirm2, __cap2, __sched)
  - `engine/state.json` — last_scheduled_slot, **pending_schedule**, topics_done, history
  - `posts/<slug>/NN.png` — rasmlar

## Hozirgi holat
- `last_scheduled_slot`: **2026-12-17T20:00+05:00** (server API bilan tekshirilgan)
- 16-dek run (~09:45 Toshkent) joyladi: 17-dek 08:00 — 83_oqish-konspekt (10), 12:00 — 84_email-marketing (9) [avvalgi pending], 16:00 — 86_hafta-dayjest (8), 20:00 — 87_instagram-caption (8). `pending_schedule` bo'sh.
- Rejalashtirilgan jami: **90/100** (free 10). Bugun 12:00 (9) + 12:01 (1), 16:00 (8), 18:00 (9), 20:00 (8) chiqqach sig'im bo'shaydi. Keyingi ishga tushishda avval `(await __sched()).free` ni ko'ring; karusellar 6–8 slayd.
- Keyingi bo'sh slotlar: **18-dek 08:00, 12:00, 16:00, 20:00**. 18-dek 06:00 band (64_reels-subtitr, foydalanuvchi ko'chirgan). Keyingi slug: **88_...**
- Scheduled ro'yxatida foydalanuvchining postlari bor (PDF 12:01, 18:00 postlar, 18-dek 06:00) — TEGMANG.

## Usul (15-dek dan o'zgardi!)
1. WebSearch: releasebot.io/updates/anthropic, claude.com/changelog, anthropic.com/news, support.claude.com — faktlarni tekshirish.
2. `batchN.py` → render → `maybe_overflow` bo'sh → contact sheet → captions ≤1000 belgi. **Karusellar 6–8 slayd** (100 limit).
3. `posts/<slug>/` ga push.
4. Telegram Web: oddiy yuklash yashirin panelda bo'sh qoladi → WORKFLOW 5.0 boot usuli (robots.txt → document.write + rAF polyfill), har qadamdan keyin `computer screenshot scale 0.1` bilan kadr pompalash, `__setTime2/__confirm2/__cap2`. Tekshirish — faqat `await __sched()`.
5. Yuklash tugamaguncha (~60 s, `__schedCount()` oshguncha) sahifani qayta yuklamang.
6. state.json yangilash va push.

## Mavzu g'oyalari (hali qilinmagan)
- Claude Partner Network: Samsung SDS, LG CNS, SK AX rezellerlar (15-dek, Koreya/Yaponiya) — tekshirib yozing
- Artefaktni desktop ilova sifatida o'rnatish ("Install as app", beta) — tekshirib yozing
- Claude Code 2.1.347 chuqurroq: /desktop, MCP tasks, CLAUDE_CONFIG_DIR breaking change (dasturchilar uchun)
- Vidjetlar uchun 8 ta tayyor g'oya/prompt (davomi)
- Qo'llanmalar: YouTube tavsif SEO, Notion/Gmail konnektor workflow, mijozlar bilan ishlash CRM, Telegram kanal uchun kontent-reja, narx belgilash (pricing) promptlari
