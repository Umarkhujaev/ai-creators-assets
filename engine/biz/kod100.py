"""'100 ta biznes kodi' — telefon formatidagi (1080x2100) qo'llanma. Chiqish: build_kod/*.png + PDF."""
import os, html, asyncio
from playwright.async_api import async_playwright

W, H = 1080, 2100
ACC = "#5EE6A8"   # brend yashil
ACC2 = "#F5B841"  # oltin
OUT = "/home/claude/smm/build_kod"

CATS = [
 ("Sotuv", [
  ("/tijorat_taklifi", "1 sahifalik tijorat taklifi: muammo, yechim, narx, keyingi qadam"),
  ("/sotuv_skripti", "Telefon yoki chat uchun 5 bosqichli sotuv skripti"),
  ("/etiroz_javob", "«Qimmat», «O'ylab ko'raman» kabi e'tirozlarga 3 xil javob"),
  ("/qayta_aloqa", "Javob bermagan mijozga 1–3–7 kunlik eslatmalar"),
  ("/lid_saralash", "Lidlar ro'yxatini issiq / iliq / sovuqqa ajratish"),
  ("/narx_jadvali", "Xizmatlar uchun 3 paketli narx jadvali"),
  ("/chegirma_taklifi", "Muddatli aksiya matni va shartlari"),
  ("/sotuv_voronka", "Voronka bosqichlari va har biriga xabar"),
  ("/kp_email", "Tijorat taklifini yuborish uchun xat"),
  ("/shartnoma_qoralama", "Xizmat shartnomasining qoralamasi (yurist tekshiradi)")]),
 ("Marketing va SMM", [
  ("/kontent_reja", "7 yoki 30 kunlik kontent-reja: kun, format, mavzu, CTA"),
  ("/reels_ssenariy", "30 soniyalik Reels: ilmoq, asosiy qism, chaqiruv"),
  ("/post_ilmoq", "Bitta mavzuga 10 xil birinchi qator (hook)"),
  ("/karusel_matn", "6–8 slaydli karusel matni"),
  ("/reklama_matn", "Target reklama uchun 3 xil matn varianti"),
  ("/mijoz_portreti", "Ideal mijoz: og'riq, istak, e'tiroz, qayerda yuradi"),
  ("/raqobatchi_tahlil", "Raqobatchilar postlari bo'yicha kuchli/zaif tomonlar"),
  ("/aksiya_goya", "Bayram yoki mavsum uchun 5 ta aksiya g'oyasi"),
  ("/izohga_javob", "Izohlarga xushmuomala javoblar to'plami"),
  ("/heshteg_toplam", "Soha va shahar bo'yicha heshteglar")]),
 ("Mijozlar xizmati", [
  ("/faq", "15 ta tez-tez beriladigan savol va qisqa javoblar"),
  ("/shikoyat_javob", "Shikoyatga javob: kechirim, sabab, yechim, muddat"),
  ("/kutib_olish", "Yangi mijozga xush kelibsiz xabari"),
  ("/sharh_sorash", "Xizmatdan keyin sharh so'rash xabari"),
  ("/sodiqlik_dasturi", "Doimiy mijozlar uchun bonus tizimi"),
  ("/qaytarish_qoidasi", "Tovar qaytarish va almashtirish qoidalari"),
  ("/yetkazish_xabar", "Buyurtma holati haqida xabarlar seriyasi"),
  ("/uzr_xati", "Kechikish yoki xato uchun samimiy uzr"),
  ("/sorovnoma", "Mijoz qoniqishini o'lchash uchun 5 savol"),
  ("/chat_shablon", "Operatorlar uchun 20 ta tayyor javob")]),
 ("HR va jamoa", [
  ("/vakansiya", "Vakansiya e'loni: vazifa, talab, shart, murojaat"),
  ("/intervyu_savol", "Lavozim bo'yicha 10 savol va yaxshi javob belgisi"),
  ("/onboarding", "Yangi xodimning birinchi 5 kunlik rejasi"),
  ("/lavozim_yoriqnoma", "Vazifalar, KPI va mas'uliyat chegaralari"),
  ("/kpi_xodim", "Xodim uchun 3–5 ta o'lchanadigan KPI"),
  ("/fikr_mulohaza", "Qiyin fikrni hurmat bilan yetkazish matni"),
  ("/jamoa_qoidalari", "Jamoa ichki qoidalari (1 sahifa)"),
  ("/motivatsiya_tizimi", "Bonus va rag'batlantirish tizimi"),
  ("/trening_reja", "Xodimlarni o'qitish rejasi"),
  ("/ishdan_ketish", "Ketayotgan xodim bilan suhbat savollari")]),
 ("Moliya", [
  ("/kunlik_hisobot", "Jadvaldan 5 qatorlik kunlik xulosa"),
  ("/xarajat_tahlil", "Xarajatlar ro'yxatidan 3 ta tejash imkoniyati"),
  ("/tannarx", "Mahsulot tannarxi va marjasini hisoblash"),
  ("/pul_oqimi", "3 oylik pul oqimi rejasi"),
  ("/byudjet", "Oylik byudjet: reja va fakt"),
  ("/qarzdorlik_eslatma", "To'lovni kechiktirgan mijozga eslatma"),
  ("/oylik_xulosa", "Rahbar uchun 1 sahifalik oylik xulosa"),
  ("/narx_strategiya", "3 xil narx strategiyasi va natijasi"),
  ("/foyda_zarar", "Foyda va zarar hisobotini o'qib tushuntirish"),
  ("/unit_ekonomika", "Bitta mijozdan foyda: CAC, LTV, marja")]),
 ("Operatsiya va SOP", [
  ("/sop", "Jarayon tavsifidan 1 sahifalik standart ish tartibi"),
  ("/jarayon_xaritasi", "Qadam | mas'ul | vosita | vaqt jadvali"),
  ("/chek_list", "Har kuni bajariladigan tekshiruv ro'yxati"),
  ("/vazifa_taqsimot", "Loyiha vazifalarini jamoaga taqsimlash"),
  ("/yigilish_kun_tartibi", "30 daqiqalik yig'ilish rejasi"),
  ("/yigilish_bayonnoma", "Yozuvdan qarorlar, mas'ullar, muddatlar"),
  ("/muammo_5nega", "«5 ta nega» bilan asosiy sababni topish"),
  ("/risk_xaritasi", "Asosiy xavflar va oldini olish choralari"),
  ("/loyiha_reja", "Bosqichlar, muddatlar va natijalar"),
  ("/haftalik_reja", "Jamoa uchun haftalik ish rejasi")]),
 ("Hujjat va xatlar", [
  ("/rasmiy_xat", "Tashkilotga rasmiy xat"),
  ("/ariza", "Ariza namunasi"),
  ("/hamkorlik_taklif", "Hamkorlik taklifi xati"),
  ("/taklifnoma", "Tadbirga taklifnoma matni"),
  ("/hujjat_xulosa", "Uzun hujjatdan 10 qatorlik xulosa"),
  ("/shartnoma_tekshir", "Shartnomadagi xavfli bandlarni belgilash"),
  ("/tarjima_uz_ru", "O'zbekcha ↔ ruscha ish xati tarjimasi"),
  ("/prezentatsiya_reja", "10 slaydlik taqdimot tuzilmasi"),
  ("/rezyume", "Lavozimga mos rezyume"),
  ("/tavsiyanoma", "Xodim yoki hamkor uchun tavsiyanoma")]),
 ("Strategiya", [
  ("/swot", "Kuchli, zaif tomonlar, imkoniyat va xavflar"),
  ("/biznes_reja", "Qisqa biznes-reja tuzilmasi"),
  ("/yangi_mahsulot", "Yangi mahsulot g'oyasini tekshirish"),
  ("/okr", "Chorak uchun maqsad va o'lchanadigan natijalar"),
  ("/raqobat_ustunlik", "Sizni raqobatchidan nima ajratadi"),
  ("/bozor_tahlil", "Bozor hajmi va mijoz segmentlari"),
  ("/hamkor_topish", "Hamkorlar ro'yxati va birinchi xabar"),
  ("/kengayish_reja", "Yangi filial yoki shahar uchun reja"),
  ("/90_kunlik_reja", "90 kunlik o'sish rejasi"),
  ("/pitch", "Investor yoki hamkor uchun 1 daqiqalik taqdimot")]),
 ("Shaxsiy samaradorlik", [
  ("/kun_rejasi", "Vazifalardan bugungi reja"),
  ("/ustuvorlik", "Eyzenxauer matritsasi bo'yicha saralash"),
  ("/qaror_matritsa", "Variantlarni mezonlar bo'yicha solishtirish"),
  ("/maqsad_smart", "Maqsadni SMART shaklga keltirish"),
  ("/vaqt_audit", "Haftalik vaqt sarfini tahlil qilish"),
  ("/oqish_xulosa", "Kitob yoki maqoladan asosiy g'oyalar"),
  ("/fikr_tartibla", "Tartibsiz fikrlardan aniq reja"),
  ("/xat_qisqartir", "Uzun xabarni 3 qatorga qisqartirish"),
  ("/odat_reja", "Yangi odat uchun 21 kunlik reja"),
  ("/ozimni_rivojlantir", "Ko'nikma uchun 30 kunlik o'quv rejasi")]),
 ("Telegram va avtomatlashtirish", [
  ("/kanal_post", "Telegram kanal uchun post"),
  ("/kanal_reja", "Kanal uchun haftalik ritm va rubrikalar"),
  ("/guruh_qoidalari", "Guruh qoidalari va kutib olish xabari"),
  ("/bot_goya", "Biznesingiz uchun 5 ta Telegram bot g'oyasi"),
  ("/bot_ssenariy", "Bot muloqoti: tugmalar va javoblar"),
  ("/lid_bot", "Ariza yig'adigan bot uchun Claude Code prompti"),
  ("/hisobot_bot", "Kunlik hisobot yuboradigan bot rejasi"),
  ("/avto_javob", "Ish vaqtidan tashqari avto-javob"),
  ("/sheets_formula", "Google Sheets/Excel formulasi tushuntirish bilan"),
  ("/avtomatlashtir", "Qaysi ishni birinchi avtomatlashtirish kerak")]),
]

SETUP = ("Sen mening biznes yordamchimsan. Men xabarni «/» bilan boshlangan kod bilan yozsam "
 "(masalan, /tijorat_taklifi), kod nomidan vazifani tushun va shunday ishla:\n"
 "1) Ma'lumot yetishmasa — avval 3 tagacha aniq savol ber.\n"
 "2) Natijani tayyor holda ber: sarlavha, asosiy qism, keyingi qadam.\n"
 "3) Raqam, narx va faktlarni o'ylab topma — faqat men bergan ma'lumotdan foydalan.\n"
 "4) Men yozgan tilda javob ber (odatda o'zbek lotin).\n"
 "5) Oxirida yaxshilash uchun 2 ta variant taklif qil.\n"
 "Biznesim haqida: [soha], [mahsulot/xizmat], [mijozlar], [ohang: do'stona/rasmiy].")

CSS = f"""
@font-face{{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}}
@font-face{{font-family:I;font-weight:800;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf)}}
@font-face{{font-family:I;font-weight:900;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-Black.otf)}}
@font-face{{font-family:M;src:url(file:///usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf)}}
@font-face{{font-family:M;font-weight:700;src:url(file:///usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;background:#0B0D0C;color:#ECEAE4;font-family:I;overflow:hidden;position:relative}}
.pg{{position:absolute;inset:0;padding:110px 90px 120px;display:flex;flex-direction:column}}
.glow{{position:absolute;right:-200px;top:-200px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(94,230,168,.22),transparent 65%)}}
.top{{display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:28px;letter-spacing:.12em;color:#9AA39E;margin-bottom:70px}}
.top b{{color:{ACC}}}
.foot{{position:absolute;left:90px;right:90px;bottom:60px;display:flex;justify-content:space-between;font-size:26px;color:#6F7772}}
h1{{font-weight:900;font-size:150px;line-height:.92;letter-spacing:-.03em}}
h2{{font-weight:800;font-size:72px;line-height:1.02;letter-spacing:-.02em;margin-bottom:34px}}
.acc{{color:{ACC}}} .gold{{color:{ACC2}}}
.lead{{font-size:40px;line-height:1.45;color:#C9CCC8}}
.pill{{display:inline-block;border:3px solid {ACC};color:{ACC};border-radius:60px;padding:14px 30px;font-weight:600;font-size:28px;letter-spacing:.1em}}
.row{{display:flex;flex-direction:column;gap:6px;padding:19px 0;border-bottom:2px solid #1E2421}}
.code{{font-family:M;font-weight:700;font-size:44px;color:{ACC2};text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:10px}}
.desc{{font-size:32px;line-height:1.35;color:#B9BEBA}}
.num{{font-weight:900;font-size:190px;color:transparent;-webkit-text-stroke:3px {ACC};line-height:.8;margin-bottom:24px}}
.box{{background:#131816;border:2px solid #22302A;border-radius:34px;padding:44px 48px}}
.mono{{font-family:M;font-size:31px;line-height:1.55;color:#E6E3DA;white-space:pre-wrap}}
.tag{{font-weight:600;font-size:26px;letter-spacing:.14em;color:{ACC};margin-bottom:22px}}
.li{{display:flex;gap:26px;align-items:baseline;font-size:38px;line-height:1.4;margin:18px 0}}
.li b{{font-family:M;color:{ACC2};font-size:36px;min-width:60px}}
.big{{font-weight:900;font-size:520px;line-height:.8;color:#141A17;position:absolute;right:40px;bottom:140px;letter-spacing:-.05em}}
"""

def wrap(body, n, total):
    return f"""<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="glow"></div>
<div class="pg"><div class="top"><span><b>●</b> BIZNES TIZIMCHILARI</span><span>{n:02d} / {total:02d}</span></div>{body}</div>
<div class="foot"><span>100 ta biznes kodi · Claude</span><span>t.me/biznes_tizimchilar</span></div></body></html>"""

e = html.escape

def pages():
    P = []
    P.append(f"""<div style="margin-top:40px"><span class="pill">BEPUL QO'LLANMA</span></div>
<h1 style="margin-top:60px">100 ta<br><span class="acc">biznes</span><br>kodi</h1>
<p class="lead" style="margin-top:60px">Kodni yozing — Claude tayyor hujjat qaytaradi: tijorat taklifi, SOP, kontent-reja, hisobot, vakansiya va yana 95 ta ish.</p>
<div class="box" style="margin-top:70px"><div class="tag">ICHIDA</div>
{''.join(f'<div class="li"><b>{i:02d}</b><span>{e(c)}</span></div>' for i,(c,_) in enumerate(CATS,1))}</div>
""")
    P.append(f"""<h2>Qanday <span class="acc">ishlaydi?</span></h2>
<p class="lead">Bu kodlar Claude'ning o'rnatilgan buyruqlari emas — ular <b>yorliqlar</b>. Bir marta sozlash promptini qo'yasiz, keyin Claude har bir kodni bir xil tartibda, tayyor holda bajaradi.</p>
<div class="box" style="margin-top:60px">
<div class="li"><b>1</b><span>Claude'da yangi <b>Project</b> oching — nomi «Biznes yordamchi».</span></div>
<div class="li"><b>2</b><span>14-sahifadagi <b>sozlash promptini</b> Project ko'rsatmasiga qo'ying va [qavs]larni to'ldiring.</span></div>
<div class="li"><b>3</b><span>Narxlar, xizmatlar, FAQ fayllarini Project'ga yuklang.</span></div>
<div class="li"><b>4</b><span>Chatga kodni va qisqa ma'lumotni yozing — tamom.</span></div></div>
<div class="box" style="margin-top:44px"><div class="tag">MISOL</div><div class="mono">/tijorat_taklifi
Mijoz: «Baraka» mebel do'koni.
Xizmat: 3 oylik SMM.
Byudjet: oyiga 4 mln so'm.</div></div>""")
    for i, (cat, items) in enumerate(CATS, 1):
        rows = ''.join(f'<div class="row"><span class="code">{e(c)}</span><span class="desc">{e(d)}</span></div>' for c, d in items)
        P.append(f"""<div class="num">{i:02d}</div><h2>{e(cat)}</h2><div>{rows}</div>""")
    P.append(f"""<h2>Birinchi nimani <span class="acc">sinaysiz?</span></h2>
<div class="row"><span class="code">/tijorat_taklifi</span><span class="desc">Ertangi uchrashuvga tayyor taklif — 2 daqiqada.</span></div>
<div class="row"><span class="code">/kontent_reja</span><span class="desc">Bir oylik post rejasi — har kuni nima yozishni o'ylamaysiz.</span></div>
<div class="row"><span class="code">/sop</span><span class="desc">Xodimga og'zaki tushuntirganingizni yozma yo'riqnomaga aylantiring.</span></div>
<div class="row"><span class="code">/kunlik_hisobot</span><span class="desc">Jadvaldagi raqamlardan rahbar uchun 5 qatorlik xulosa.</span></div>
<div class="box" style="margin-top:60px"><div class="tag">SUHBATDA DAVOM ETING</div>
<p class="lead">«Qisqaroq qil.» «Rasmiyroq.» «3 ta variant ber.» «Endi shuni Telegram post qilib yoz.» — natija shu suhbatning o'zida sayqallanadi.</p></div>""")
    P.append(f"""<div class="pill" style="align-self:flex-start">⚡ BITTA PROMPT</div>
<h2 style="margin-top:40px">Sozlash <span class="acc">prompti</span></h2>
<p class="lead" style="margin-bottom:40px">Nusxa oling va Project ko'rsatmasiga qo'ying:</p>
<div class="box"><div class="mono">{e(SETUP)}</div></div>
<p class="desc" style="margin-top:40px">Maslahat: raqamlar, narxlar va shartnomalarni doim o'zingiz tekshiring. Mijozlarning shaxsiy ma'lumotlarini kerak bo'lmasa yuklamang.</p>""")
    P.append(f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<h1 style="font-size:120px">Foydali<br>bo'ldimi?</h1>
<p class="lead" style="margin-top:50px">Saqlab qo'ying va biznes sherigingizga yuboring — u ham vaqtini tejasin.</p>
<div class="box" style="margin-top:70px"><div class="tag">KEYINGI QO'LLANMALAR</div>
<p class="lead"><span class="acc">t.me/biznes_tizimchilar</span><br>Raqamli g'oyalar · har hafta yangi fayl</p></div>
<div class="box" style="margin-top:40px"><div class="tag">TIZIMNI BIRGA QURAMIZ</div>
<p class="lead">Segment Team: AI, Telegram bot, CRM va sotuvni tizimlashtirish.<br><span class="gold">@segment_mijozlar</span></p></div></div>""")
    return P

async def main():
    os.makedirs(OUT, exist_ok=True)
    P = pages(); total = len(P)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, body in enumerate(P, 1):
            fn=f"{OUT}/p{i:02d}.html"; open(fn,"w").write(wrap(body, i, total))
            await pg.goto("file://"+fn, wait_until="load"); await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(150)
            over = await pg.evaluate("(()=>{const f=document.querySelector('.foot').getBoundingClientRect().top;return Math.max(...[...document.querySelectorAll('.pg *')].map(e=>e.getBoundingClientRect().bottom))>f-10})()")
            await pg.screenshot(path=f"{OUT}/{i:02d}.png")
            if over: print("OVERFLOW", i)
        await b.close()
    print("pages", total)

if __name__ == "__main__":
    asyncio.run(main())
