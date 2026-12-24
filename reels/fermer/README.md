# Fermer Reels → Instagram @ai_segment (avtomatik)

Manba: foydalanuvchi kompyuteri `C:\Users\Owner\Desktop\fermer` (35 fayl; "(2)" nusxalari dublikat — o'tkazib yuboring).
Jadval: kuniga 2 ta — **09:00** va **20:00** (Asia/Tashkent). **Rejim (19-dek dan):** tayyor video + muqova + izoh @segment_SMM_bot ga yuboriladi, foydalanuvchi telefondan o'zi joylaydi (Instagram ↔ Facebook ulash ham, Zapier ham bo'lmadi). Har yuborishda tavsiya vaqti = `queue.json` → `next_suggest`, keyin uni keyingi slotga (09:00 / 20:00) suring.

## Holat — `queue.json`
- `ready`: tayyor (montaj qilingan) videolar navbati: slug, mp4, cover, caption kaliti.
- `posted`: joylangan (slug, vaqt, media_id).
- `skipped`: mavzusi aniq bo'lmagani uchun o'tkazilgan fayllar (foydalanuvchidan so'raladi).
- `done_sources`: MONTAJ qilingan (tiniq Reels) manba fayllar. `raw_sent_sources` — 19-dek asl holida yuborilganlar (qayta montaj qilish mumkin).
- Manba olish: avval repo'dagi `orig/vNN/*.partNN` ni yig'ing (`cat part0* > /home/claude/fermer/src/<nom>`; `orig/manifest.json` da vNN↔nom); qurilma papkasi ro'yxatlanmasa ham ishlaydi.
- `make.py` `/home/claude/fermer/posts.json` ni o'qiydi — avval `cp posts.json /home/claude/fermer/`; posts.json dagi `src` → `/home/claude/fermer/src/<nom>`.

## Montaj (make.py)
1. `device_stage_files` bilan keyingi manba faylni oling (sekin: 1 faylga 1-3 daqiqa, 3 daqiqalik limit — qayta chaqiring).
2. 6 ta kadr (frames) bilan mavzuni aniqlang. Fermerlik (mol, qo'y, tovuq, dehqonchilik) bo'lsa — davom eting; mavzu noaniq bo'lsa `skipped` ga yozing.
3. `posts.json` ga yozuv (hook, accent, cover_title, cover_sub, cover_t), `captions.json` ga izoh (o'zbek lotin, ilmoq + 4 ta foyda + savol + "Saqlab qo'ying" + 8-10 heshteg, #uzbekistan #ozbekiston). Nutq matni mavjud emas — faqat videoda ko'rinadigan narsalarni yozing, aniq raqam/da'vo o'ylab topmang.
4. `python3 make.py <slug>` → 1080×1920, 30 fps, H.264 CRF 18, tiniqlash, −14 LUFS, hook (0–3.3 s), CTA (oxirgi 3.2 s), muqova.
5. mp4 + cover ni shu papkaga push qiling (<100 MB).

## Botga video yuborish (Telegram Web, boot usuli + wk_helpers.js dan keyin)
```js
window.__botPeer=async()=>{const rr=await __api('contacts.resolveUsername',{username:'segment_SMM_bot'}); const u=rr.users[0]; return {_:'inputPeerUser',user_id:u.id,access_hash:u.access_hash};};
window.__V={};
window.__upBig=(key,url)=>{const st={done:false,err:null,p:0,n:0}; __V[key]=st; (async()=>{
  const r=await fetch(url,{cache:'no-store'}); if(!r.ok) throw new Error('HTTP '+r.status); const bytes=new Uint8Array(await r.arrayBuffer());
  const PART=512*1024; const parts=Math.ceil(bytes.length/PART); const id=__rid(); st.n=parts; const big=bytes.length>10*1024*1024;
  let next=0; const worker=async()=>{while(next<parts){const p=next++; const chunk=bytes.slice(p*PART,(p+1)*PART);
    for(let a=0;a<4;a++){try{ if(big) await __api('upload.saveBigFilePart',{file_id:id,file_part:p,file_total_parts:parts,bytes:chunk},{fileUpload:true}); else await __api('upload.saveFilePart',{file_id:id,file_part:p,bytes:chunk},{fileUpload:true}); break;}catch(e){if(a===3) throw e;}}
    st.p++;}};
  await Promise.all([worker(),worker(),worker(),worker()]);
  st.file= big?{_:'inputFileBig',id,parts,name:url.split('/').pop()}:{_:'inputFile',id,parts,name:url.split('/').pop(),md5_checksum:''}; st.done=true;
 })().catch(e=>st.err=String(e?.type||e?.message||e)); return 'started';};
// B = 'https://raw.githubusercontent.com/Umarkhujaev/ai-creators-assets/main/reels/fermer/'
// __upBig(slug, B+slug+'.mp4'); __upBig(slug+'_cover', B+slug+'_cover.jpg');  -> __waitFor(...done) bir necha marta (45 MB ~1.5-3 daqiqa)
// window.__FC = captions.json
window.__sendReel=async(slug,n,when,dur)=>{const peer=await __botPeer(); const cap=__FC[slug];
 const v=__V[slug], c=__V[slug+'_cover'];
 await __api('messages.sendMedia',{peer,random_id:__rid(),message:cap,entities:__ents(cap),
   media:{_:'inputMediaUploadedDocument',file:v.file,mime_type:'video/mp4',attributes:[{_:'documentAttributeVideo',pFlags:{supports_streaming:true},supports_streaming:true,duration:dur,w:1080,h:1920},{_:'documentAttributeFilename',file_name:slug+'.mp4'}]}});
 const ph=await __api('messages.uploadMedia',{peer,media:{_:'inputMediaUploadedPhoto',file:{...c.file,md5_checksum:''}}});
 await __api('messages.sendMedia',{peer,random_id:__rid(),message:'🖼 Muqova (oblojka) — Reels #'+n,media:{_:'inputMediaPhoto',id:{_:'inputPhoto',id:ph.photo.id,access_hash:ph.photo.access_hash,file_reference:ph.photo.file_reference}}});
 const t=`📸 @ai_segment uchun Reels #${n} · tavsiya vaqti: ${when}\n\nInstagram ilovasida: ＋ → Reels → videoni tanlang → «Обложка»: yuqoridagi rasm → izohni nusxalang → «Место»: Uzbekistan → «Поделиться».\nOldindan qo'ymoqchi bo'lsangiz: «Расширенные настройки» → «Запланировать» → ${when}.\n\n🤖 Bot: faqat ma'lumot, hech narsa qilma.`;
 await __api('messages.sendMessage',{peer,random_id:__rid(),message:t,no_webpage:true}); return 'ok';};
```
**Sekin internetda (24-dek dan) `__upBig` o'rniga `__upRes` ishlating** — Range bo'laklari bilan yuklab olish va Telegram'ga parallel yuklash, uzilsa qayta chaqirib davom ettirish mumkin (`__upRes(key,url,size)` ni yana chaqiring — tayyor bo'laklar qayta yuborilmaydi). Hajm: `ls -l` dagi bayt soni. Holat: `__stat()`.
```js
window.__upRes=(key,url,size,W=6)=>{let st=__V[key]; if(!st||!st.done_set){const PART=512*1024; st={done:false,err:null,id:__rid(),PART,n:Math.ceil(size/PART),done_set:{},t0:Date.now(),url,size}; __V[key]=st;}
 st.err=null; st.run=(st.run||0)+1; const {PART,n,id}=st; const big=size>10*1024*1024;
 const todo=[...Array(n).keys()].filter(p=>!st.done_set[p]); let qi=0;
 const worker=async()=>{while(qi<todo.length&&!st.err){const p=todo[qi++]; let chunk;
   for(let a=0;a<8;a++){try{const r=await fetch(url,{headers:{Range:`bytes=${p*PART}-${Math.min(size,(p+1)*PART)-1}`},cache:'no-store'}); if(r.status!==206) throw new Error('HTTP '+r.status); chunk=new Uint8Array(await r.arrayBuffer()); break;}catch(e){if(a===7) throw e; await new Promise(r=>setTimeout(r,3000*(a+1)));}}
   for(let a=0;a<8;a++){try{ if(big) await __api('upload.saveBigFilePart',{file_id:id,file_part:p,file_total_parts:n,bytes:chunk},{fileUpload:true}); else await __api('upload.saveFilePart',{file_id:id,file_part:p,bytes:chunk},{fileUpload:true}); break;}catch(e){if(a===7) throw e; await new Promise(r=>setTimeout(r,3000*(a+1)));}}
   st.done_set[p]=1;}};
 (async()=>{await Promise.all([...Array(W)].map(worker)); if(Object.keys(st.done_set).length===n){st.file= big?{_:'inputFileBig',id,parts:n,name:url.split('/').pop()}:{_:'inputFile',id,parts:n,name:url.split('/').pop(),md5_checksum:''}; st.done=true;}})().catch(e=>st.err=String(e?.type||e?.message||e)); return 'started';};
window.__stat=()=>Object.fromEntries(Object.entries(__V).map(([k,v])=>[k,{p:v.done_set?Object.keys(v.done_set).length:v.p,n:v.n,done:v.done,err:v.err}]));
```
Holatni uzoq `await` bilan kutmang (javascript_tool 45 s da uziladi) — Bash'da `sleep 90` qilib, keyin `__stat()` ni qisqa chaqiring.

Tekshirish: `messages.getHistory` (bot peer, limit 6) — video, muqova va matn borligini ko'ring.
