# Fermer Reels → Instagram @ai_segment (avtomatik)

Manba: foydalanuvchi kompyuteri `C:\Users\Owner\Desktop\fermer` (35 fayl; "(2)" nusxalari dublikat — o'tkazib yuboring).
Jadval: kuniga 2 ta — **09:00** va **20:00** (Asia/Tashkent). Joylash: Zapier "Instagram for Business → Publish Video" (video_url = raw.githubusercontent havola), izoh oxirida joylashuv: O'zbekiston.

## Holat — `queue.json`
- `ready`: tayyor (montaj qilingan) videolar navbati: slug, mp4, cover, caption kaliti.
- `posted`: joylangan (slug, vaqt, media_id).
- `skipped`: mavzusi aniq bo'lmagani uchun o'tkazilgan fayllar (foydalanuvchidan so'raladi).
- `done_sources`: ishlangan manba fayllar.

## Montaj (make.py)
1. `device_stage_files` bilan keyingi manba faylni oling (sekin: 1 faylga 1-3 daqiqa, 3 daqiqalik limit — qayta chaqiring).
2. 6 ta kadr (frames) bilan mavzuni aniqlang. Fermerlik (mol, qo'y, tovuq, dehqonchilik) bo'lsa — davom eting; mavzu noaniq bo'lsa `skipped` ga yozing.
3. `posts.json` ga yozuv (hook, accent, cover_title, cover_sub, cover_t), `captions.json` ga izoh (o'zbek lotin, ilmoq + 4 ta foyda + savol + "Saqlab qo'ying" + 8-10 heshteg, #uzbekistan #ozbekiston). Nutq matni mavjud emas — faqat videoda ko'rinadigan narsalarni yozing, aniq raqam/da'vo o'ylab topmang.
4. `python3 make.py <slug>` → 1080×1920, 30 fps, H.264 CRF 18, tiniqlash, −14 LUFS, hook (0–3.3 s), CTA (oxirgi 3.2 s), muqova.
5. mp4 + cover ni shu papkaga push qiling (<100 MB).
