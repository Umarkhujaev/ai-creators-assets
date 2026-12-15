# AI CREATORS SMM — holat (15-dekabr 2026, ~11:45 Toshkent)

## Vazifa
"AI CREATORS | SEGMENT" (https://t.me/aicreators_page) kanaliga Claude/Anthropic yangiliklari va foydali qo'llanmalar bo'yicha karusel postlar (rasm + caption). Kuniga 4 marta: 08:00, 12:00, 16:00, 20:00 (Asia/Tashkent). 23:00–07:00 post yo'q. Hammasi jim: ekran, sichqoncha, Telegram Desktop'ga tegmaslik, foydalanuvchiga bildirishnoma yubormaslik. Rejali vazifa har 6 soatda ishga tushadi (trigger_id: trig_01UwduMcFPzEu6i7wLLDha2Q).

## Qayerda nima
- Repo: `Umarkhujaev/ai-creators-assets` (main)
  - `engine/WORKFLOW.md` — to'liq yo'riqnoma (**5.0 va 5.0.1 bo'limlari yangi — albatta o'qing**)
  - `engine/kit.py` — dizayn + `render()` + `contact_sheet()` (1080×1350 PNG)
  - `engine/batch9.py`, `captions9.py/.json` — oxirgi namunalar
  - `engine/wk_helpers.js` — Telegram Web helperlari (+ yangi: __sclick, __setTime2, __confirm2, __cap2, __sched)
  - `engine/state.json` — last_scheduled_slot, **pending_schedule**, topics_done, history
  - `posts/<slug>/NN.png` — rasmlar

## Hozirgi holat
- `last_scheduled_slot`: **2026-12-16T20:00+05:00** (haqiqatda joylangan oxirgi slot)
- Bu partiyadan joylandi (server API bilan tekshirilgan):
  - 16-dek 16:00 — 81_490k-suhbat (8), 20:00 — 85_duet-sozlash (8; 82 ning 8 slaydli versiyasi)
- **PENDING (tayyor, lekin joylanmagan — Telegram 100 xabar limiti to'lgan, 100/100):**
  - 17-dek 08:00 — `83_oqish-konspekt` (10 rasm), caption: `engine/captions9.json["83_oqish-konspekt"]`
  - 17-dek 12:00 — `84_email-marketing` (9 rasm), caption: `engine/captions9.json["84_email-marketing"]`
  - Sig'im bo'shashi: bugun 12:00 (6), 16:00 (8), 18:00 (9), 20:00 (7) postlar chiqqach. Keyingi ishga tushishda avval `__sched()` bilan `free` ni ko'ring, keyin pending'ni joylang. Sig'masa — slaydlarni qisqartirib yangi slug bilan qayta render qiling (masalan 83 → 6–8 slayd).
- Keyingi bo'sh slotlar (pending'dan keyin): **17-dek 16:00, 20:00; 18-dek 08:00, 12:00**. 17-dek 18:00 va 18-dek 06:00 band (foydalanuvchi postlari). Keyingi slug: **86_...**
- Scheduled ro'yxatida foydalanuvchining postlari bor (Jarayon xaritasi, Tijoriy taklif, SOP, PDF 12:01, 62/63/64) — TEGMANG.

## Usul (15-dek dan o'zgardi!)
1. WebSearch: releasebot.io/updates/anthropic, claude.com/changelog, anthropic.com/news, support.claude.com — faktlarni tekshirish.
2. `batchN.py` → render → `maybe_overflow` bo'sh → contact sheet → captions ≤1000 belgi. **Karusellar 6–8 slayd** (100 limit).
3. `posts/<slug>/` ga push.
4. Telegram Web: oddiy yuklash yashirin panelda bo'sh qoladi → WORKFLOW 5.0 boot usuli (robots.txt → document.write + rAF polyfill), har qadamdan keyin `computer screenshot scale 0.1` bilan kadr pompalash, `__setTime2/__confirm2/__cap2`. Tekshirish — faqat `await __sched()`.
5. Yuklash tugamaguncha (~60 s, `__schedCount()` oshguncha) sahifani qayta yuklamang.
6. state.json yangilash va push.

## Mavzu g'oyalari (hali qilinmagan)
- Claude Code 2.1.345–346 (resumable workflows `p` in /workflows, /changelog, Entra ID/Workforce Identity login), VS Code: build xatosini terminalni nusxalamasdan so'rash (13-dek), Claude Tag Slack'da GA (Team/Enterprise)
- Claude Partner Network: Samsung SDS, LG CNS, SK AX rezellerlar (15-dek, Koreya/Yaponiya)
- Artefaktni desktop ilova sifatida o'rnatish ("Install as app", beta, barcha tariflar)
- Vidjetlar uchun 8 ta tayyor g'oya/prompt (davomi)
- Qo'llanmalar: YouTube tavsif SEO, Notion/Gmail konnektor workflow, mijozlar bilan ishlash CRM, Instagram caption seriyasi
