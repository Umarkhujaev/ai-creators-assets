# Vakansiyalar → Proyekt menejerlar (Segment Team)

Foydalanuvchi (19-dek) topshirig'i: Telegram'dagi **"Vakansiyalar"** papkasidagi kanallarni tahlil qilib, Segment Team xizmatlariga mos ishlarni **"PROYEKT MENEJERLAR (sinovdagilar)"** guruhiga yuborish. Vaqt: har kuni **08:00, 13:00, 18:00** (Toshkent), 22:00 dan keyin yo'q. Xabar foydalanuvchi akkauntidan ketadi (CEO bot u guruhda cheklangan).

## Segment Team xizmatlari (11 ta)
01 Targetolog (Instagram/Telegram reklama) · 02 SMM (profil, kontent reja, yuritish) · 03 Brend face (shaxsiy brend) · 04 Kontent maker (g'oya, ssenariy, Reels) · 05 Real video kontent (jonli syomka — joyida) · 06 Video montaj (Reels, motion, reklama) · 07 Sun'iy intellekt (AI video, personaj, AI yechimlar) · 08 Dasturlash (sayt, Telegram bot, ilova) · 09 Vibe coding (AI bilan prototip/MVP) · 10 Tizimlashtirish (sotuv, jamoa, jarayonlar) · 11 AI kurslar.
Aloqa: @segment_mijozlar · +998 93 169 30 70 · Instagram: @ai_tadbirkor, @ai_segment, @segment_blog.
**Asosan masofaviy ishlaymiz**: SMM, target, montaj, dasturlash, tizimlashtirish, kontent — masofaviy. Real video (05) — joyida.

## Ish tartibi
1. Telegram Web (WORKFLOW.md 5.0 boot) → `wk_helpers.js` + `vacancy.js` ni o'rnating.
2. `await __vacScan(soat)` — 08:00 da 14 soat (tungi e'lonlar), 13:00 va 18:00 da 6 soat. `__vacList(0,40)` bilan o'qing.
3. `vacancy_state.json` → `sent` dagi (kanal/id) va bir xil kompaniyaning dublikat (cross-post) e'lonlarini o'tkazib yuboring. "xodim topildi" / yopilgan e'lonlar, rezyumelar, kurs reklamalari, foydali postlar, call-operator/sotuvchi kabi bizga mos bo'lmagan ishlar — o'tkazing.
4. Har mos e'lon: kompaniya — lavozim, maosh, ish turi (ONLINE/ofis) · Talab (1 qator) · Taklif (xizmat raqami + qisqa yondashuv) · Aloqa (@username, telefon, forma yoki "postdagi «Bog'lanish» tugmasi") + t.me/<kanal>/<id>. Onlayn/masofaviylar 🔥 bilan birinchi. Ko'pi bilan 12 ta.
5. Oxirida 💡 MASLAHAT (2–4 qator: qanday yondashish, eng katta lid, agentliklar = hamkor) va ✅ TOPSHIRIQ (har PM 2–3 lid oladi, natijani guruhga yozadi). Oddiy matn, ≤ 3800 belgi.
6. Mos e'lon bo'lmasa — yubormang (jim). `await __pmSend(matn)`.
7. `vacancy_state.json` ga yuborilganlarni yozib, yuborilgan to'liq matnni `engine/vacancy_log.md` ning TEPASIGA (sana-soat sarlavhasi bilan) qo'shing va push qiling. Mos e'lon bo'lmasa ham logga bitta qator yozing: "<sana soat> — yangi mos e'lon yo'q (N ta post ko'rildi)".

Namuna: 19-dek 17:30 da yuborilgan birinchi tahlil (vacancy_state.json → first_digest).
