# Vakansiyalar → Proyekt menejerlar (Segment Team)

Foydalanuvchi (19-dek) topshirig'i: Telegram'dagi **"Vakansiyalar"** papkasidagi kanallarni tahlil qilib, Segment Team xizmatlariga mos ishlarni **"PROYEKT MENEJERLAR (sinovdagilar)"** guruhiga yuborish. Vaqt: har kuni **08:00, 13:00, 18:00** (Toshkent), 22:00 dan keyin yo'q. Xabar foydalanuvchi akkauntidan ketadi (CEO bot u guruhda cheklangan).

## Segment Team xizmatlari (11 ta)
01 Targetolog (Instagram/Telegram reklama) · 02 SMM (profil, kontent reja, yuritish) · 03 Brend face (shaxsiy brend) · 04 Kontent maker (g'oya, ssenariy, Reels) · 05 Real video kontent (jonli syomka — joyida) · 06 Video montaj (Reels, motion, reklama) · 07 Sun'iy intellekt (AI video, personaj, AI yechimlar) · 08 Dasturlash (sayt, Telegram bot, ilova) · 09 Vibe coding (AI bilan prototip/MVP) · 10 Tizimlashtirish (sotuv, jamoa, jarayonlar) · 11 AI kurslar.
Aloqa: @segment_mijozlar · +998 93 169 30 70 · Instagram: @ai_tadbirkor, @ai_segment, @segment_blog.
**Asosan masofaviy ishlaymiz**: SMM, target, montaj, dasturlash, tizimlashtirish, kontent — masofaviy. Real video (05) — joyida.

## Ish tartibi
1. Telegram Web (WORKFLOW.md 5.0 boot) → `wk_helpers.js` + `vacancy.js` ni o'rnating.
2. `await __vacScan(soat)` — 08:00 da 14 soat (tungi e'lonlar), 13:00 va 18:00 da 6 soat. `__vacList(0,40)` bilan o'qing.
   Avval `vacancy_state.json` → `catch_up_from` va `pending` ni tekshiring: bo'lsa, skan oynasini `catch_up_from` dan hozirgacha qiling, `pending` lidlarini (hali faol bo'lsa) shu xabarga qo'shing, yuborgach `sent`/`companies_sent` ga o'tkazib, ikkala maydonni o'chiring. Ishga tushish 22:00 dan keyin bo'lsa — skan qilib qoralamani `pending` ga saqlang, guruhga yubormang.
3. `vacancy_state.json` → `sent` dagi (kanal/id) va bir xil kompaniyaning dublikat (cross-post) e'lonlarini o'tkazib yuboring. "xodim topildi" / yopilgan e'lonlar, rezyumelar, kurs reklamalari, foydali postlar, call-operator/sotuvchi kabi bizga mos bo'lmagan ishlar — o'tkazing.
   **KERAK EMAS (foydalanuvchi, 28-dek 2026):** sotuv menejeri / savdo menejeri / ROP / sotuv operatori va **mobilograf** e'lonlari — umuman yubormang ("Real video" yoki "montaj" taklifi bilan ham). `vacancy.js` dagi `__VAC_EX` ularni avtomatik o'tkazadi.
4. **QISQA FORMAT (foydalanuvchi talabi, 20-dek 2026).** Har lid ko'pi bilan 3 qator:
   `1. 🔥 Kompaniya — lavozim, maosh, onlayn/ofis`
   `Taklif: 1 ta qisqa ibora (xizmat nomi)`
   `Aloqa: @username · telefon`
   Vakansiya manbasini YOZMANG: kanal nomi, t.me/<kanal>/<id> havolasi, "16 ta kanal", "N ta post ko'rildi" kabi gaplar kerak emas. Yagona istisno: postda boshqa aloqa umuman bo'lmasa (faqat «Bog'lanish» tugmasi), Aloqa qatorida post havolasini bering. "Talab" qatori kerak emas; faqat hal qiluvchi shart bo'lsa, 1-qatorga 2–3 so'z qo'shing. Onlayn/masofaviylar 🔥 bilan birinchi. Ko'pi bilan 12 ta.
5. Sarlavha 1 qator: `📋 Vakansiyalar · 21-dekabr, 13:00`. Oxirida `💡` bilan 1 ta maslahat (1–2 qisqa gap) va `✅` bilan 1 qator topshiriq. Oddiy matn; 1–3 ta lid uchun taxminan 600 belgi, hech qachon 2000 dan oshmasin. Manba (kanal/id) faqat `vacancy_state.json` va `vacancy_log.md` da saqlanadi. Eski jurnaldagi uzun xabarlar namuna emas.
   Namuna:
   ```
   📋 Vakansiyalar · 20-dekabr, 13:00

   1. INDOMED klinikasi — Community menejer, 4 mln, ofis
   Taklif: Telegram bot + SMM
   Aloqa: @dinaraalibekova · +998 95 980 91 49

   💡 Avval vazifasini aniqlang, keyin narx ayting.
   ✅ 1 ta PM oladi, natijani shu yerga yozadi.
   ```
6. Mos e'lon bo'lmasa — yubormang (jim). `await __pmSend(matn)`.
7. `vacancy_state.json` ga yuborilganlarni yozib, yuborilgan to'liq matnni (har lid yoniga manba kanal/id ni ham qo'shib) `engine/vacancy_log.md` ning TEPASIGA (sana-soat sarlavhasi bilan) qo'shing va push qiling. Mos e'lon bo'lmasa ham logga bitta qator yozing: "<sana soat> — yangi mos e'lon yo'q (N ta post ko'rildi)".

