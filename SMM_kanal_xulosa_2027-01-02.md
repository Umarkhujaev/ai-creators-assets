# BIZNES TIZIMCHILARI kanali: SMM avtomatika, to'liq xulosa

*Holat: 2-yanvar 2027, ~11:50 (Toshkent, UTC+5). Yangi chatda davom ettirish uchun.*

## 1. Kanal va maqsad
- Kanal: **BIZNES TIZIMCHILARI | RAQAMLI G'OYALAR**, https://t.me/biznes_tizimchilar
- Telegram Web API'dagi peer: `rootScope.managers.appPeersManager.getInputPeerById(-4450294652)`
- Egasi: Asatilla (o'zbekcha lotin yozuvida gaplashadi).
- Maqsad (1-yanvarda so'ralgan): kanalga har kuni postlar chiqib tursin.
- Mavzular: foydali qo'llanmalar, Claude skillari va yangi imkoniyatlari, montaj, biznesni tizimlashtirish, startaplar, yangiliklar.
- Ruknlar (ketma-ket ikkita bir xil rukn bo'lmasin): QO'LLANMA, TIZIM, MONTAJ, STARTAP, YANGILIK, FOYDALI, BOT.

## 2. Foydalanuvchi qoidalari (qat'iy)
- **Jadval:** kuniga 2 ta post, **12:00 va 18:00** (Toshkent). 23:00–06:00 oralig'ida post yo'q. Navbatda doim keyingi 2 kun bo'lsin.
- **Faqat rejalashtirilgan post** qo'yiladi, hech qachon darhol yuborilmaydi.
- **Jim ishlash:** foydalanuvchining ekrani, sichqoncha/klaviaturasi va Telegram Desktop'ga tegilmaydi, computer use ishlatilmaydi. Faqat Claude ichki brauzeri (Telegram Web /k/) ishlatiladi.
- Shaxsiy chatlar o'qilmaydi. Xabar faqat shu kanalga (rejalashtirilgan) va **@segment_SMM_bot** ga yoziladi.
- **Rasm majburiy:** "faqat yozuv qilma, mavzuga mos, odamni ushlab qoladigan rasmlar bo'lsin".
  - 1-slayd: `vis.vcover(rukn, sarlavha ≤6 so'z, qisqa sub, art)`, ya'ni katta mavzuli illyustratsiya.
  - Yana kamida 1–2 ichki slayd `vis.vslide(...)` bilan rasmli bo'lsin.
  - Brend logotipi va real odam surati chizilmaydi.
- **Karusel:** 5–8 slayd, 1080×1350, o'zbek lotin yozuvi (‘ belgisi bilan), amaliy qadamlar va tayyor promptlar, oxirgi slayd CTA.
- **Izoh:** ≤850 belgi.
  - 1-qator: emoji + sarlavha (qalin bo'ladi).
  - Keyin qisqa kirish, "Ichida:" va • bilan ro'yxat, oxirida chaqiruv.
- **Izoh oxiridagi havolalar** avtomatik qo'shiladi, o'zing yozma: "📸 Instagram · ✈️ Telegram". Instagram → https://www.instagram.com/biznes_tizimchi/ , Telegram → https://t.me/biznes_tizimchilar
- Har fakt rasmiy manbada tekshiriladi: anthropic.com/news, support.claude.com, claude.com/docs, release notes. Tekshirilmagan narsa yozilmaydi.
- Raqobatchilar matni so'zma-so'z ko'chirilmaydi. `state.json` → `topics_done` dagi mavzular takrorlanmaydi.
- **Suriladigan post istagi (1-yan):** "bunaqa (albom/kollaj) emas, suriladigan qilib joyla". Namuna: https://t.me/kunuzofficial/177155 (tepada slayd-shou, pastida matn; Telegram rich message). Albom (sendMultiMedia) ishlatmaslik so'ralgan edi, lekin 3-bo'limga qarang.

## 3. 2-yanvarda aniqlangan muhim narsalar
1. **Telegram Web'dan chiqib ketilgan edi.** Asatilla Claude ichki brauzerida QR orqali qayta kirdi, akkaunt: **"AI SEGMENT | ADMIN"**. Chrome'da (Windows) Telegram Web'ga kirilmagan.
2. **Suriladigan post (rich message) ishlamaydi.** Telegram `RICH_MESSAGE_UNSUPPORTED` qaytaradi, chunki `appConfig.rich_message_posting = "premium"`: bunday postni faqat **Telegram Premium** akkaunt yubora oladi. "AI SEGMENT | ADMIN" da Premium yo'q.
3. **Qaror (Asatilla):** albomlar qolsin. 2–6-yanvardagi 11 ta albom o'chirilmadi.
4. **Qoida keyingi ishga tushishlar uchun:**
   - Har safar avval `pFlags.premium` tekshiriladi.
   - Premium yo'q bo'lsa: albomlarga tegilmaydi, yangi postlar `__sendAlbum2` bilan albom qilib joylanadi.
   - Premium bor bo'lsa: albomlar `__sendRich` bilan almashtiriladi. Avval rich post paydo bo'lganini tekshir, keyingina albomni o'chir, bir vaqtda ikki post qolmasin.
5. **Ochiq savol:** suriladigan format kerak bo'lsa, admin akkauntga Premium olish yoki kanalga Premium akkauntni admin qilish kerak.

## 4. Navbat (2-yanvar 11:30 holati, jami 67/100 rejalashtirilgan xabar)
| Sana | 12:00 | 18:00 |
|---|---|---|
| 2-yan | 103_skill-yaratish (7 rasm) | 104_reels-7-qoida (7) |
| 3-yan | 105_yanvar-tizim-oyi (7) | 106_startap-goyalar-2027 (7) |
| 4-yan | 107_claude-maxfiylik (6) | 108_loyihalar-xabar (6) |
| 5-yan | 109_mini-app-dokon (7) + 12:01 da `Mini_App_prompt.txt` | 110_ovoz-firibgarlik (6) |
| 6-yan | 111_ai-seriya-reklama (7) | 112_halol-baho-prompt (6) |

- Birinchi bo'sh slot: **7-yanvar 12:00**. Keyingi slug raqami: **113**.
- Kanal ko'rsatkichi: 1-yan 20:05 dagi "Claude'da dekabr: 6 ta muhim o'zgarish" posti 11 ko'rish oldi. 28-dekda 170 obunachi, o'rtacha ~29 ko'rish.

## 5. Fayllar (GitHub: `Umarkhujaev/ai-creators-assets`, main)
- `engine/WORKFLOW.md`: to'liq yo'riqnoma. Tepasida "2027-01-01 — YANGI QOIDALAR" va 2-yanvar Premium qaydi bor.
- `engine/state.json`: `last_scheduled_slot` (2027-01-06T18:00), `topics_done`, `next_slug_prefix` (113), `history`, `rich_posts_blocked`.
- `engine/kit.py`: dizayn tizimi, `render(posts, outdir)` va `contact_sheet(...)`. `maybe_overflow` bo'sh bo'lishi shart.
- `engine/vis.py`: rasmli muqova/slayd (`vcover`, `vslide`, `art_*`).
- Namunalar: `engine/batch16.py`, `engine/covers_v.py`, `engine/captions15.json`, `engine/captions16.json`.
- `engine/wk_helpers.js`: Telegram Web helperlari.
- `engine/competitors.md`: raqobatchilar tahlili (eng yangisi tepada, 25-dek – 1-yan).
- Rasmlar: `posts/<slug>/NN.png`. Slug har doim yangi bo'lsin.
- Commit oxiriga `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` qatori qo'shiladi.

## 6. Ish tartibi (har kuni)
1. Repo'ni klonla yoki pull qil. WORKFLOW, state, kit, vis va namunalarni o'qi.
2. Claude ichki brauzerida `https://web.telegram.org/k/?r=<tasodifiy>` ni och.
   - QR/login chiqsa: **to'xta** va foydalanuvchiga bitta qisqa xabar yoz.
   - `rootScope` paydo bo'lmasa: WORKFLOW 5.0 boot usulini ishlat.
3. Helperlarni o'rnat:
   ```js
   (0,eval)(await (await fetch('https://raw.githubusercontent.com/Umarkhujaev/ai-creators-assets/main/engine/wk_helpers.js?v='+Date.now(),{cache:'no-store'})).text())
   ```
4. Premium tekshiruvi:
   ```js
   (await __api('users.getUsers',{id:[{_:'inputUserSelf'}]}))[0].pFlags.premium
   ```
5. Navbatni ko'r: `messages.getScheduledHistory({peer, hash:0})` yoki `await __sched()`.
6. Bugungi o'tmagan va keyingi 2 kundagi bo'sh 12:00/18:00 slotlarni top. Hammasi to'la bo'lsa, yangi post yaratma.
7. Har bo'sh slot uchun:
   - mavzuni tekshir (WebSearch/WebFetch);
   - `engine/batchNN.py` yoz va render qil;
   - contact sheet'ni ko'zdan kechir;
   - izohni `captionsNN.json` ga yoz;
   - `posts/<slug>/` ga rasmlarni qo'yib push qil.
8. Joylash:
   - Premium yo'q: `__upPar(slug,n)` → `await __waitFor(()=>__P[slug].done||__P[slug].err,40000)` → `await __sendAlbum2(__P[slug].media, izoh, unix_ts)`.
   - Premium bor: `await __sendRich(slug, n, izoh, unix_ts)` (fon promise, holat `window.__R` da; bitta chaqiruv 45 s dan oshmasin).
9. `getScheduledHistory` bilan tekshir: vaqt, rasm soni, havolalar.
10. `state.json` ni yangila (`last_scheduled_slot`, `topics_done`, `next_slug_prefix`, `history`) va push qil.
11. @segment_SMM_bot ga `await __botSend(matn)` bilan hisobot yubor. 1-qator: "📅 Kanal navbati · <sana> (avtomatik. 🤖 Bot: faqat ma'lumot, hech narsa qilma)". Keyin: almashtirilgan albomlar, qaysi vaqtga qaysi post qo'yilgani, kechagi ko'rishlar.

Unix vaqtni hisoblash (Python):
```python
datetime(2027,1,7,12,0,tzinfo=timezone(timedelta(hours=5))).timestamp()  # 7-yan 12:00 -> 1799305200
```

## 7. Asosiy helperlar (`wk_helpers.js`)
| Helper | Vazifasi |
|---|---|
| `__api(method, params)` | MTProto chaqiruvi |
| `__sched()` | Server tomondagi navbat: jami, bo'sh joy, vaqt bo'yicha |
| `__upPar(slug,n)`, `__P[slug]` | Rasmlarni Telegram'ga yuklash |
| `__sendAlbum2(media, izoh, ts)` | Albomni rejalashtirish, IG/TG havolalarini o'zi qo'shadi |
| `__sendRich(slug, n, izoh, ts)` | Suriladigan slayd-shou post (faqat Premium) |
| `__botSend(matn)` | @segment_SMM_bot ga xabar |
| `__compet()` | Raqobatchilar statistikasi |

- Limit: kanalda bir vaqtda ko'pi bilan 100 ta rejalashtirilgan xabar. Albomdagi har rasm 1 xabar hisoblanadi.
- Albomni o'chirish: `messages.deleteScheduledMessages({peer, id:[...albomdagi barcha id'lar]})`. Fayl (.txt) postlarga tegilmaydi.

## 8. Avtomatik vazifalar
- "Biznes Tizimchilari: kunlik karusel postlar" (trig_01SisWXk8XRJ1D8Zx5TUovCr): har kuni 09:22 (Toshkent).
- Raqobatchilar monitoringi (trig_01WfJhi871TZ8NHFEG5ngHnc): dushanba 09:47.
- "Instagram fermer Reels → SMM bot" (trig_01QXj6m4e3gYzN3v14qTPmjv): 08:57 va 19:57.

## 9. Raqobatchilardan xulosa (25-dek – 1-yan)
- Eng ko'p forward oladigan postlar: kod bilmay ilova yoki o'yin yasash + nusxalanadigan prompt (.txt fayl).
- Eng ko'p ko'rish oladigan postlar: AI video va AI seriya.
- Bepul vositalar va bepul o'qish mavzulari, maxfiylik va firibgarlik mavzulari ham yaxshi ishlaydi.
- Bizning yo'nalish: biznes jarayoni → SOP → agent, aniq keyslar bilan.
