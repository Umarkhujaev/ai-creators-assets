window.__sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.__title=()=>document.querySelector('.chat.active .top .peer-title')?.textContent;
window.__waitFor=async(fn,ms=15000)=>{const t=Date.now(); while(Date.now()-t<ms){const v=fn(); if(v) return v; await window.__sleep(250);} return null;};
window.__get=async(u,ms)=>{const ac=new AbortController(); const t=setTimeout(()=>ac.abort(),ms); try{const r=await fetch(u,{signal:ac.signal}); if(!r.ok) throw new Error('HTTP '+r.status); return await r.blob();} finally{clearTimeout(t);}};
window.__prep=(slug,n)=>{window.__files=null; window.__perr=null; (async()=>{const files=[]; for(let i=1;i<=n;i++){const f=String(i).padStart(2,'0')+'.png'; let b; try{b=await window.__get('https://cdn.jsdelivr.net/gh/Umarkhujaev/ai-creators-assets@main/posts/'+slug+'/'+f,25000);}catch(e){b=await window.__get('https://raw.githubusercontent.com/Umarkhujaev/ai-creators-assets/main/posts/'+slug+'/'+f,25000);} files.push(new File([b],f,{type:'image/png'}));} window.__files=files;})().catch(e=>window.__perr=String(e)); return 'started';};
window.__open=async(caption)=>{
  if(!/BIZNES TIZIMCHILARI|AI CREATORS/.test(window.__title())) throw new Error('wrong chat: '+window.__title());
  if(document.querySelector('.chat.active .top')?.innerText.includes('Scheduled')) throw new Error('in scheduled view');
  const dt=new DataTransfer(); window.__files.forEach(f=>dt.items.add(f));
  const input=document.querySelector('.chat.active .chat-input .input-message-input[contenteditable="true"]');
  input.focus(); input.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));
  const pop=await window.__waitFor(()=>document.querySelector('.popup-new-media.active'));
  if(!pop) throw new Error('no media popup');
  const ed=pop.querySelector('[contenteditable="true"]'); ed.focus();
  const d2=new DataTransfer(); d2.setData('text/plain', caption);
  ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d2,bubbles:true,cancelable:true}));
  await window.__sleep(800);
  const btn=pop.querySelector('.simple-message-input-confirm'); const r=btn.getBoundingClientRect();
  btn.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2,button:2}));
  const item=await window.__waitFor(()=>[...document.querySelectorAll('.btn-menu.active .btn-menu-item')].find(e=>e.innerText.includes('Schedule Message')));
  if(!item) throw new Error('no schedule menu'); item.click();
  const sp=await window.__waitFor(()=>document.querySelector('.popup-schedule.active'));
  if(!sp) throw new Error('no schedule popup');
  return {head: pop.querySelector('.popup-title')?.innerText, capLen: ed.innerText.length};
};
window.__setTime=async(month,day,hh,mm)=>{
  const p=document.querySelector('.popup-schedule.active');
  const sec=[...p.querySelectorAll('.date-picker-month-section')].find(s=>s.innerText.trim().startsWith(month));
  if(!sec) throw new Error('no month '+month);
  const d=[...sec.querySelectorAll('.date-picker-month-date')].find(x=>x.innerText.trim()===String(day));
  d.click(); await window.__sleep(500);
  const [h,m]=p.querySelectorAll('input.input-field-input');
  const setv=async(el,v)=>{el.focus(); el.select?.(); document.execCommand('insertText',false,v); el.dispatchEvent(new Event('input',{bubbles:true})); await window.__sleep(200);};
  h.value=''; await setv(h,hh); m.value=''; await setv(m,mm); await window.__sleep(500);
  const confirm=[...p.querySelectorAll('button')].find(b=>/SEND|SCHEDULE/i.test(b.innerText));
  return {h:h.value,m:m.value,confirm:confirm?.innerText.trim()};
};
window.__confirm=async(expect)=>{
  const p=document.querySelector('.popup-schedule.active');
  const confirm=[...p.querySelectorAll('button')].find(b=>/SEND|SCHEDULE/i.test(b.innerText));
  const txt=confirm.innerText.trim(); if(expect && txt!==expect) throw new Error('confirm text mismatch: '+txt);
  confirm.click();
  await window.__waitFor(()=>!document.querySelector('.popup-schedule.active')&&!document.querySelector('.popup-new-media.active'));
  return txt;
};
window.__back=async()=>{const c=document.querySelector('.chat.active'); if(!c.querySelector('.top')?.innerText.includes('Scheduled')) return 'normal'; c.querySelector('.btn-icon.sidebar-close-button').click(); const ok=await window.__waitFor(()=>!document.querySelector('.chat.active .top')?.innerText.includes('Scheduled')&&/BIZNES TIZIMCHILARI|AI CREATORS/.test(window.__title()),10000); return ok?'back':'fail';};
'helpers ok';
// 2026-12-10: yashirin panelda media popup sekin ochiladi (15 s+). __open o'rniga ikki bosqich:
// 1) await __paste()  -> "Send N Photos" (40 s gacha kutadi)   2) await __cap(caption) -> schedule popup ochiladi
window.__paste=async()=>{
  if(!/BIZNES TIZIMCHILARI|AI CREATORS/.test(window.__title())) throw new Error('wrong chat');
  if(document.querySelector('.chat.active .top')?.innerText.includes('Scheduled')) throw new Error('in scheduled view');
  const dt=new DataTransfer(); window.__files.forEach(f=>dt.items.add(f));
  const input=document.querySelector('.chat.active .chat-input .input-message-input[contenteditable="true"]');
  input.focus(); input.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));
  const pop=await window.__waitFor(()=>document.querySelector('.popup-new-media.active'),40000);
  return pop? pop.querySelector('.popup-title')?.innerText : 'pending';
};
window.__cap=async(caption)=>{
  const pop=document.querySelector('.popup-new-media.active'); if(!pop) throw new Error('no active popup');
  const ed=pop.querySelector('[contenteditable="true"]'); ed.focus();
  const d2=new DataTransfer(); d2.setData('text/plain', caption);
  ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d2,bubbles:true,cancelable:true}));
  await window.__sleep(800);
  const btn=pop.querySelector('.simple-message-input-confirm'); const r=btn.getBoundingClientRect();
  btn.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2,button:2}));
  const item=await window.__waitFor(()=>[...document.querySelectorAll('.btn-menu.active .btn-menu-item')].find(e=>e.innerText.includes('Schedule Message')),30000);
  if(!item) throw new Error('no schedule menu'); item.click();
  const sp=await window.__waitFor(()=>document.querySelector('.popup-schedule.active'),30000);
  if(!sp) throw new Error('no schedule popup');
  return {head: pop.querySelector('.popup-title')?.innerText, capLen: ed.innerText.length};
};
'helpers ok';
// 2026-12-15: Telegram Web yangi build (Solid). Sana kataklari va SEND tugmasi delegatsiyali $$click ishlatadi —
// document.write boot usulida .click() ishlamaydi. Quyidagilarni ishlating: __setTime2, __confirm2, __cap2, __schedCount.
window.__sclick=el=>{ if(typeof el.$$click==='function') el.$$click(); else el.click(); };
window.__setTime2=async(month,day,hh,mm)=>{const p=document.querySelector('.popup-schedule.active'); const sec=[...p.querySelectorAll('.date-picker-month-section')].find(s=>s.innerText.trim().startsWith(month)); if(!sec) throw new Error('no month '+month); const d=[...sec.querySelectorAll('.date-picker-month-date')].find(x=>x.innerText.trim()===String(day)); window.__sclick(d); await window.__sleep(500); const [h,m]=p.querySelectorAll('input.input-field-input'); const setv=async(el,v)=>{el.focus(); el.select?.(); document.execCommand('insertText',false,v); el.dispatchEvent(new Event('input',{bubbles:true})); await window.__sleep(200);}; h.value=''; await setv(h,hh); m.value=''; await setv(m,mm); await window.__sleep(500); const confirm=[...p.querySelectorAll('button')].find(b=>/SEND|SCHEDULE/i.test(b.innerText)); return {h:h.value,m:m.value,confirm:confirm?.innerText.trim()};};
window.__confirm2=async(expect)=>{const p=document.querySelector('.popup-schedule.active'); const btn=[...p.querySelectorAll('button')].find(b=>/SEND|SCHEDULE/i.test(b.innerText)); const txt=btn.innerText.trim(); if(txt!==expect) throw new Error('confirm text mismatch: '+txt); window.__sclick(btn); await window.__sleep(2500); return {txt, sched: !!document.querySelector('.popup-schedule.active'), media: !!document.querySelector('.popup-new-media.active')};};
window.__cap2=async(caption,ms=40000)=>{const pop=document.querySelector('.popup-new-media.active'); if(!pop) throw new Error('no active popup'); const ed=pop.querySelector('[contenteditable="true"]'); ed.focus(); const d2=new DataTransfer(); d2.setData('text/plain', caption); ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d2,bubbles:true,cancelable:true})); await window.__sleep(800); const btn=pop.querySelector('.simple-message-input-confirm'); const r=btn.getBoundingClientRect(); btn.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2,button:2})); const item=await window.__waitFor(()=>[...document.querySelectorAll('.btn-menu.active .btn-menu-item')].find(e=>e.innerText.includes('Schedule Message')),ms); if(!item) return 'no menu'; window.__sclick(item); const sp=await window.__waitFor(()=>document.querySelector('.popup-schedule.active'),ms); return {sched: !!sp, head: pop.querySelector('.popup-title')?.innerText, capLen: ed.innerText.length};};
// Server tomondagi haqiqiy ro'yxat (DOM'ga ishonmang — u dangasa va to'liq emas). Kanal peerId: -4450294652. Limit: 100 xabar (har rasm = 1).
window.__sched=async()=>{const m=rootScope.managers; const ip=await m.appPeersManager.getInputPeerById(-4450294652); const r=await m.apiManager.invokeApi('messages.getScheduledHistory',{peer:ip,hash:0}); const g={}; (r.messages||[]).forEach(x=>{const k=new Date(x.date*1000).toLocaleString('en-GB',{timeZone:'Asia/Tashkent',month:'short',day:'2-digit',hour:'2-digit',minute:'2-digit'}); g[k]=g[k]||{n:0,photos:0,cap:''}; g[k].n++; if(x.media?._==='messageMediaPhoto') g[k].photos++; if(x.message) g[k].cap=x.message.slice(0,30);}); return {total:(r.messages||[]).length, free:100-(r.messages||[]).length, byTime:g};};
window.__schedCount=async()=>(await window.__sched()).total;
'helpers2 ok';
// ---- 16-dek 2026: UI'siz API usuli (yashirin panelda UI yuklashi osilib qolsa) ----
window.__rid=()=>{const a=new Uint32Array(2);crypto.getRandomValues(a);return (BigInt(a[0]&0x7fffffff)*4294967296n+BigInt(a[1])).toString();};
window.__ents=(t)=>{const out=[];const re=/#[\p{L}\p{N}_]+/gu;let m;while((m=re.exec(t))){out.push({_:'messageEntityHashtag',offset:m.index,length:m[0].length});}return out;};
window.__api=(method,params,opts)=>rootScope.managers.apiManager.invokeApi(method,params,opts);
window.__upPhoto=async(slug,i)=>{const f=String(i).padStart(2,'0')+'.png';let b;try{b=await window.__get('https://cdn.jsdelivr.net/gh/Umarkhujaev/ai-creators-assets@main/posts/'+slug+'/'+f,25000);}catch(e){b=await window.__get('https://raw.githubusercontent.com/Umarkhujaev/ai-creators-assets/main/posts/'+slug+'/'+f,25000);}
 const bytes=new Uint8Array(await b.arrayBuffer());const PART=512*1024;const parts=Math.ceil(bytes.length/PART);const id=window.__rid();
 for(let p=0;p<parts;p++){await window.__api('upload.saveFilePart',{file_id:id,file_part:p,bytes:bytes.slice(p*PART,(p+1)*PART)},{fileUpload:true});}
 const ip=await rootScope.managers.appPeersManager.getInputPeerById(-4450294652);
 const mm=await window.__api('messages.uploadMedia',{peer:ip,media:{_:'inputMediaUploadedPhoto',file:{_:'inputFile',id,parts,name:f,md5_checksum:''}}});
 const ph=mm.photo; return {_:'inputMediaPhoto',id:{_:'inputPhoto',id:ph.id,access_hash:ph.access_hash,file_reference:ph.file_reference}};};
// Bir nechta postni parallel yuklash: __upPar(slug,n) -> window.__P[slug] = {done, err, media}
window.__P=window.__P||{};
window.__upPar=(slug,n)=>{const st={done:false,err:null,media:null,t0:Date.now()};window.__P[slug]=st;Promise.all(Array.from({length:n},(_,k)=>window.__upPhoto(slug,k+1))).then(m=>{st.media=m;st.done=true;st.t=Date.now()-st.t0}).catch(e=>st.err=String(e?.type||e?.message||JSON.stringify(e)));return 'started';};
// Albomni rejalashtirish (ts = Unix soniya). Caption birinchi rasmda, heshteglar entity bilan.
window.__sendAlbum=async(media,caption,ts)=>{const ip=await rootScope.managers.appPeersManager.getInputPeerById(-4450294652);
 const mm=media.map((m,i)=>{const o={_:'inputSingleMedia',media:m,random_id:window.__rid(),message:i===0?caption:''}; if(i===0){const e=window.__ents(caption); if(e.length) o.entities=e;} return o;});
 const r=await window.__api('messages.sendMultiMedia',{peer:ip,multi_media:mm,schedule_date:ts}); return r?._;};
// 17-dek: qurilma interneti juda sekin (260 KB ~10 s) — 32 ta parallel fetch 25 s timeout bilan uziladi.
// Avval rasmlarni 3 ta oqimda keshga oling: __prefetch([...slugs], 8) -> await __waitFor(()=>__PF.done,40000) (bir necha marta), keyin __upPar.
window.__B=window.__B||{};
window.__prefetch=(slugs,n)=>{const q=[];for(const s of slugs)for(let i=1;i<=n;i++){const k=s+'/'+String(i).padStart(2,'0')+'.png';if(!window.__B[k])q.push(k);}
 const st={done:false,err:[],total:q.length};window.__PF=st;
 const w=async()=>{while(q.length){const k=q.shift();for(let a=0;a<4&&!window.__B[k];a++){const base=a%2?'https://raw.githubusercontent.com/Umarkhujaev/ai-creators-assets/main/posts/':'https://cdn.jsdelivr.net/gh/Umarkhujaev/ai-creators-assets@main/posts/';try{const r=await fetch(base+k);if(r.ok)window.__B[k]=await r.blob();}catch(e){}}if(!window.__B[k])st.err.push(k);}};
 Promise.all([w(),w(),w()]).then(()=>st.done=true);
 if(!window.__get.__cached){const og=window.__get;window.__get=async(u,ms)=>{const m=u.match(/posts\/(.+)$/);if(m&&window.__B[m[1]])return window.__B[m[1]];return og(u,Math.max(ms||0,120000));};window.__get.__cached=true;}
 return 'prefetch '+q.length;};

// ---- 18-dek 2026: raqobatchilar tahlili va SMM botga hisobot ----
window.__compet=async(users=['Mahmudjon_Inomjonov','vibecodingkurs','pulatovjurabek','rsadullaev','xondamirai'],days=7)=>{const since=Date.now()/1000-days*86400; const out={};
 for(const u of users){try{const rr=await window.__api('contacts.resolveUsername',{username:u}); const ch=rr.chats[0]; const ip={_:'inputPeerChannel',channel_id:ch.id,access_hash:ch.access_hash};
  const h=await window.__api('messages.getHistory',{peer:ip,offset_id:0,offset_date:0,add_offset:0,limit:80,max_id:0,min_id:0,hash:0});
  const seen={}; const posts=[]; (h.messages||[]).filter(m=>m.date>=since&&m._==='message').forEach(m=>{const k=m.grouped_id||m.id; if(!seen[k]){seen[k]={v:0,t:'',type:(m.media?._||'text').replace('messageMedia',''),doc:m.media?.document?.attributes?.find(a=>a._==='documentAttributeFilename')?.file_name}; posts.push(seen[k]);} const s=seen[k]; s.v=Math.max(s.v,m.views||0); if(m.message&&!s.t) s.t=m.message.replace(/\s+/g,' ').slice(0,80);});
  posts.sort((a,b)=>b.v-a.v); out[u]={subs:ch.participants_count,posts:posts.length,avg:posts.length?Math.round(posts.reduce((x,p)=>x+p.v,0)/posts.length):0,top:posts.slice(0,3).map(p=>p.v+' ['+p.type+(p.doc?':'+p.doc:'')+'] '+p.t)};
 }catch(e){out[u]='ERR '+(e?.type||e)}} return out;};
window.__botSend=async(text)=>{const rr=await window.__api('contacts.resolveUsername',{username:'segment_SMM_bot'}); const u=rr.users[0]; if(!u||!(u.bot||u.pFlags?.bot)) throw new Error('not bot');
 const r=await window.__api('messages.sendMessage',{peer:{_:'inputPeerUser',user_id:u.id,access_hash:u.access_hash},message:text,random_id:window.__rid(),no_webpage:true}); return r?._;};
'helpers3 ok';
// 2027-01-01: har izoh oxirida Instagram va Telegram havolalari (foydalanuvchi talabi). Kanal: @biznes_tizimchilar.
window.__withLinks=(t)=>{const text=t+'\n\n📸 Instagram  ·  ✈️ Telegram'; const e=window.__ents(text);
 const a=text.lastIndexOf('Instagram'); e.push({_:'messageEntityTextUrl',offset:a,length:9,url:'https://www.instagram.com/biznes_tizimchi/'});
 const b=text.lastIndexOf('Telegram'); e.push({_:'messageEntityTextUrl',offset:b,length:8,url:'https://t.me/biznes_tizimchilar'});
 e.push({_:'messageEntityBold',offset:a,length:9},{_:'messageEntityBold',offset:b,length:8}); return {text,e};};
window.__sendAlbum2=async(media,caption,ts)=>{const ip=await rootScope.managers.appPeersManager.getInputPeerById(-4450294652); const {text,e}=window.__withLinks(caption);
 const mm=media.map((m,i)=>{const o={_:'inputSingleMedia',media:m,random_id:window.__rid(),message:i===0?text:''}; if(i===0&&e.length) o.entities=e; return o;});
 const r=await window.__api('messages.sendMultiMedia',{peer:ip,multi_media:mm,schedule_date:ts}); return r?._;};
// 2027-01-01: SURILADIGAN POST (Telegram rich message, pageBlockSlideshow) — Kun.uz'dagidek. Albom o'rniga shu ishlatiladi.
window.__to=(p,ms,l)=>Promise.race([p,new Promise((_,j)=>setTimeout(()=>j('timeout:'+l),ms))]);
window.__R=window.__R||{log:[]};
window.__getImg=async(slug,i)=>{const f=String(i).padStart(2,'0')+'.png'; const u1='https://raw.githubusercontent.com/Umarkhujaev/ai-creators-assets/main/posts/'+slug+'/'+f+'?v='+Date.now();
 for(let k=0;k<3;k++){ try{ return new Uint8Array(await window.__to(fetch(u1,{cache:'no-store'}).then(r=>{if(!r.ok) throw r.status; return r.arrayBuffer()}),60000,'fetch'+f)); }catch(e){ window.__R.log.push('retry '+f+' '+e);} } throw 'fetch fail '+f;};
window.__upOne=async(slug,i)=>{ const bytes=await window.__getImg(slug,i); const PART=512*1024;const parts=Math.ceil(bytes.length/PART);const id=window.__rid();
 for(let p=0;p<parts;p++){await window.__to(window.__api('upload.saveFilePart',{file_id:id,file_part:p,bytes:bytes.slice(p*PART,(p+1)*PART)},{fileUpload:true}),120000,'part');}
 const ip=await rootScope.managers.appPeersManager.getInputPeerById(-4450294652);
 const mm=await window.__to(window.__api('messages.uploadMedia',{peer:ip,media:{_:'inputMediaUploadedPhoto',file:{_:'inputFile',id,parts,name:'s.png',md5_checksum:''}}}),90000,'uploadMedia');
 window.__R.log.push('up '+slug+' '+i); return {_:'inputPhoto',id:mm.photo.id,access_hash:mm.photo.access_hash,file_reference:mm.photo.file_reference};};
window.__rt=(s)=>({_:'textPlain',text:s});
// Izoh: 1-qator qalin sarlavha, qolgani oddiy matn, oxirida Instagram va Telegram havolalari.
window.__richCaption=(cap)=>{ const lines=cap.split('\n'); const title=lines[0]; const rest=lines.slice(1).join('\n');
 return {_:'textConcat',texts:[{_:'textBold',text:window.__rt(title)}, window.__rt(rest+'\n\n📸 '), {_:'textUrl',text:{_:'textBold',text:window.__rt('Instagram')},url:'https://www.instagram.com/biznes_tizimchi/',webpage_id:'0'}, window.__rt('  ·  ✈️ '), {_:'textUrl',text:{_:'textBold',text:window.__rt('Telegram')},url:'https://t.me/biznes_tizimchilar',webpage_id:'0'}]};};
// __sendRich(slug, rasmlar_soni, izoh, unix_ts): rasmlar raw.githubusercontent'dan, 1 oqimda (sekin internetga chidamli).
window.__sendRich=async(slug,n,cap,ts)=>{ const ip=await rootScope.managers.appPeersManager.getInputPeerById(-4450294652);
 const photos=[]; for(let i=1;i<=n;i++){ photos.push(await window.__upOne(slug,i)); }
 const empty={_:'pageCaption',text:{_:'textEmpty'},credit:{_:'textEmpty'}};
 const rich={_:'inputRichMessage',pFlags:{},blocks:[{_:'pageBlockSlideshow',items:photos.map(p=>({_:'pageBlockPhoto',pFlags:{},photo_id:p.id,caption:empty})),caption:empty},{_:'pageBlockParagraph',text:window.__richCaption(cap)}],photos};
 const r=await window.__to(window.__api('messages.sendMessage',{peer:ip,message:'',random_id:window.__rid(),rich_message:rich,schedule_date:ts}),90000,'send');
 return r?._;};

// 2027-01-02: foydalanuvchi internetida raw.githubusercontent sekin/uzilib qoladi — jsDelivr birinchi (faqat YANGI slug uchun; eski slug rasmi almashtirilgan bo'lsa jsDelivr eski nusxani beradi).
window.__getImg=async(slug,i)=>{const f=String(i).padStart(2,'0')+'.png';
 const urls=['https://cdn.jsdelivr.net/gh/Umarkhujaev/ai-creators-assets@main/posts/'+slug+'/'+f,'https://raw.githubusercontent.com/Umarkhujaev/ai-creators-assets/main/posts/'+slug+'/'+f+'?v='+Date.now()];
 for(let k=0;k<4;k++){ const u=urls[k%2]; try{ return new Uint8Array(await window.__to(fetch(u,{cache:'no-store'}).then(r=>{if(!r.ok) throw r.status; return r.arrayBuffer()}),60000,'fetch'+f)); }catch(e){ window.__R.log.push('retry '+f+' '+String(e).slice(0,40));} } throw 'fetch fail '+f;};
