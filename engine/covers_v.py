"""1-yanvar: navbatdagi 11 post uchun rasmli muqovalar (birinchi slayd almashtiriladi)."""
import sys, json
sys.path.insert(0, "/home/claude/ai-creators-assets/engine")
from kit import *
from vis import *

C = [
 ("102_dekabr-yakuni","YANGILIK","Claude’da dekabr: *6 ta muhim* o‘zgarish","Yangi modellar, bepul jadvallar va maxfiylik ogohlantirishi — bitta karuselda.",art_dekabr(),5),
 ("103_skill-yaratish","QO‘LLANMA","Claude’ga *o‘z ishingizni* o‘rgating","Bir marta skill yozasiz — Claude kerak bo‘lganda o‘zi eslaydi.",art_skill(),7),
 ("104_reels-7-qoida","MONTAJ","Reels’ni oxirigacha ko‘rdiradigan *7 qoida*","Tomoshabin birinchi soniyalarda qaror qiladi. Montajda nimalar uni ushlab qoladi?",art_reels(),7),
 ("105_yanvar-tizim-oyi","TIZIM","Yanvar — *tizim oyi*","4 haftada biznesni tartibga soling: har haftaga bitta aniq ish.",art_tizim(),7),
 ("106_startap-goyalar-2027","STARTAP","2027 uchun *6 ta AI-startap*","Katta investitsiyasiz boshlasa bo‘ladigan g‘oyalar va 7 kunlik sinov rejasi.",art_startap(),7),
 ("107_claude-maxfiylik","FOYDALI","Claude va maxfiylik: *5 daqiqalik* tekshiruv","Dekabr oxiridagi ikki holat va o‘zingizni qanday himoya qilish.",art_maxfiylik(),6),
 ("108_loyihalar-xabar","QO‘LLANMA","Claude loyihalari endi *bir-biriga yozadi*","Har bo‘lim o‘z loyihasida, loyihalar esa o‘zaro ma’lumot almashadi.",art_loyihalar(),6),
 ("109_mini-app-dokon","BOT","Kod yozmasdan *Telegram Mini App*","Do‘koningiz katalogi Telegram ichida — bir kechada.",art_miniapp(),7),
 ("110_ovoz-firibgarlik","TIZIM","«Rahbar ovozi» bilan *pul so‘rashsa*","AI ovozni nusxalay oladi. Kompaniya pulini 4 qoida bilan himoya qiling.",art_ovoz(),6),
 ("111_ai-seriya-reklama","MONTAJ","Reklama emas, *seriya*","Mahsulotingiz haqida 3 qismli AI-hikoya: odamlar oxirigacha ko‘radi.",art_seriya(),7),
 ("112_halol-baho-prompt","FOYDALI","AI sizni *maqtayaptimi*?","Biznes g‘oyangizga halol baho olish uchun 5 ta prompt.",art_halol(),6),
]

async def main(out):
    from pathlib import Path
    from playwright.async_api import async_playwright
    o = Path(out); o.mkdir(parents=True, exist_ok=True); rep = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": W, "height": H})
        for slug, cat, t, s, art, n in C:
            await pg.set_content(frame(cat, 1, n, vcover(cat, t, s, art)))
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(200)
            over = await pg.evaluate("(()=>{const lim=document.querySelector('.bot').getBoundingClientRect().top+2;return [...document.querySelectorAll('.main h1,.main .sub,.main .pill')].some(e=>e.getBoundingClientRect().bottom>lim)})()")
            await pg.screenshot(path=str(o / f"{slug}.png")); rep[slug] = over
        await b.close()
    print(json.dumps(rep))

if __name__ == "__main__":
    import asyncio; asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ai-creators-assets/engine/covers_v"))
