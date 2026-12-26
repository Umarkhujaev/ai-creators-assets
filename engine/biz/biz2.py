import sys
sys.path.insert(0, "/home/claude/smm")
from biz import *   # kit_local + guide_cover, page, plist, tmpl, G
import kit_local, biz
_orig_render = kit_local.render


STAFF = [
 ("Sotuv menejeri", "Lidlarga javob, tijorat taklifi, e'tirozlarga javob, qayta aloqa xabarlari.",
  "Sen [kompaniya]ning sotuv menejerisan. Xizmatlarimiz va narxlar: [ro'yxat]. Mijozga xushmuomala, qisqa va aniq yoz. Har javob oxirida keyingi qadamni taklif qil (qo'ng'iroq, uchrashuv, to'lov). E'tirozlarga: avval tushunishingni bildir, keyin qiymatni ko'rsat. Narxni o'zgartirma, chegirma va'da qilma."),
 ("HR menejer", "Vakansiya matni, intervyu savollari, onboarding rejasi, lavozim yo'riqnomasi.",
  "Sen [kompaniya]ning HR menejerisan. Kompaniya madaniyati: [3–5 qadriyat]. Vakansiya, intervyu savollari va onboarding rejalarini shu qadriyatlarga mos yoz. Har lavozim uchun: vazifalar, KPI, birinchi 30 kun rejasi. Kamsituvchi talablar yozma."),
 ("Moliya tahlilchisi", "Kunlik tushum xulosasi, xarajat tahlili, narx hisob-kitobi, pul oqimi rejasi.",
  "Sen [kompaniya]ning moliya tahlilchisisan. Men jadval yoki raqamlar beraman. Har safar: 1) 3 qatorlik xulosa, 2) o'tgan davr bilan farq, 3) 1 ta xavf, 4) 1 ta tavsiya. Raqamlarni o'zingdan to'qima — yetishmasa, so'ra."),
 ("SMM menejer", "Kontent-reja, post va Reels ssenariylari, izohlar, reklama matnlari.",
  "Sen [brend]ning SMM menejerisan. Auditoriya: [kim]. Ohang: [do'stona / rasmiy]. Har hafta 7 kunlik kontent-reja tuz: kun, format, mavzu, maqsad, CTA. Postlarni o'zbek lotin yozuvida, 1-qatorda kuchli ilmoq bilan yoz."),
 ("Mijozlar xizmati", "FAQ javoblari, shikoyatlarga javob, sharh so'rash, kutib olish xabari.",
  "Sen [kompaniya]ning mijozlar xizmati xodimisan. FAQ va qoidalar: [matn]. Har javob: salom, savolga aniq javob, kerak bo'lsa keyingi qadam. Shikoyatda: kechirim, sabab, yechim, muddat. Bilmagan narsangni \"menejerga uzataman\" deb ayt."),
 ("Operatsion menejer", "SOP yozish, jarayon xaritasi, yig'ilish kun tartibi, vazifa taqsimoti.",
  "Sen [kompaniya]ning operatsion menejerisan. Men jarayonni og'zaki tushuntiraman. Sen uni: 1) qadam | mas'ul | vosita | vaqt jadvaliga, 2) 1 sahifalik SOP'ga aylantir. Har jarayonda 3 ta xatolik nuqtasini va 1 ta avtomatlashtirish imkoniyatini belgila."),
]
P = [guide_cover("Biznesingizga *6 ta AI xodim*",
                 "Claude'da har biri uchun alohida Project oching — ko'rsatmasini nusxalang, ishga tushiring.", 10,
                 [s[0] for s in STAFF])]
P.append(page("Qanday *ishlaydi?*", plist([
    ("Project = xodim", "Claude'da har bir rol uchun alohida Project yarating: nomi, masalan, «Sotuv menejeri»."),
    ("Ko'rsatma = lavozim yo'riqnomasi", "Keyingi sahifalardagi matnni Project ko'rsatmasiga (instructions) qo'ying va [qavs]larni to'ldiring."),
    ("Bilim = hujjatlar", "Narxlar, xizmatlar, FAQ, namunalar — Project fayllariga yuklang."),
    ("Nazorat = siz", "AI qoralaydi, siz tekshirasiz va yuborasiz. Raqam, narx, shartnomani doim o'zingiz tasdiqlang.")], big=False),
    "Bitta oylik obuna — 6 ta yordamchi. Ular *ishdan bo'shamaydi, kasal bo'lmaydi va hammasini yozib boradi.*"))
for i, (name, does, prompt) in enumerate(STAFF, 1):
    P.append(step(f"{i:02d}", f"*{name}*", does, tmpl("Project ko'rsatmasi", prompt, "NUSXA OLING")))
P.append(page("Birinchi *haftalik reja*", plist([
    ("1-kun", "Eng ko'p vaqt olayotgan rolni tanlang (ko'pincha — sotuv yoki mijozlar xizmati)."),
    ("2-kun", "Project oching, ko'rsatmani qo'ying, narx va FAQ'ni yuklang."),
    ("3–5-kun", "Haqiqiy 10 ta vazifani AI orqali bajaring, xatolarini ko'rsatmaga tuzatish qilib yozing."),
    ("6–7-kun", "Natijani o'lchang: qancha vaqt tejaldi? Keyingi rolga o'ting.")])))
P.append(cta("Tizimni *birga quramiz*", "Segment Team AI xodimlarni biznesingizga moslab sozlaydi: CRM, Telegram bot va hisobotlar bilan.",
             ["Bepul 15 daqiqalik konsultatsiya: @segment_mijozlar", "Ko'proq fayllar: @biznes_tizimchilar"]))
GUIDES2 = [("G4_6-ai-xodim", G, P)]
if __name__ == "__main__":
    import json
    print(json.dumps(render(GUIDES2, "/home/claude/smm/build_biz2"), ensure_ascii=False)[:300])
