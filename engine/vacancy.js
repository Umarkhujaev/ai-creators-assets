// Vakansiyalar tahlili (Segment Team). wk_helpers.js dan KEYIN o'rnating.
// __vacScan(hours) -> window.__VAC = [{ch,id,d,rem,t,contacts}] (xizmatlarga mos postlar)
// __pmGroup() -> "PROYEKT MENEJERLAR (sinovdagilar)" peer (CEO bot bilan umumiy guruh)
// __pmSend(text) -> guruhga oddiy matn yuboradi
window.__VAC_KW=/smm|таргет|target|marketolog|маркетолог|marketing|маркетинг|kontent|контент|reels|montaj|монтаж|video|видео|motion|dasturchi|программист|developer|frontend|backend|full ?stack|telegram ?bot|бот|sayt|сайт|web|ilova|приложен|mobile|flutter|python|\bai\b|ии|sun'?iy|нейросет|avtomatlashtir|автоматизац|crm|tizimla|систематиз|amocrm|bitrix|битрикс|brend|бренд|kopirayter|копирайт|copywrit|prompt|chatbot|no-?code|vibe/i;
window.__VAC_EX=/mobilograf|мобилограф|sotuv menejer|savdo menejer|sotuv bo.lim|sotuv operator|менеджер по продаж|sales manager|\bROP\b|РОП/i; // foydalanuvchi 28-dek: bular kerak emas (e'lonning boshida bo'lsa o'tkaziladi)
window.__VAC_CT=/(@[A-Za-z0-9_]{4,}|\+?998[\s\-()]*\d{2}[\s\-)]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}|https?:\/\/\S+)/g;
window.__vacPeers=async()=>{const r=await __api('messages.getDialogFilters',{}); const f=(r.filters||r).find(x=>(typeof x.title==='string'?x.title:(x.title?.text||''))==='Vakansiyalar'); if(!f) throw new Error('Vakansiyalar papkasi topilmadi');
  const peers=[...(f.pinned_peers||[]),...(f.include_peers||[])]; const pd=await __api('messages.getPeerDialogs',{peers:peers.map(p=>({_:'inputDialogPeer',peer:p}))}); return {peers, chats:pd.chats};};
window.__vacScan=async(hours=6)=>{const since=Date.now()/1000-hours*3600; const {peers,chats}=await __vacPeers(); window.__VAC=[]; const stats={};
  for(const p of peers){ const c=chats.find(x=>String(x.id)===String(p.channel_id)); if(!c) continue; try{
    const h=await __api('messages.getHistory',{peer:p,offset_id:0,offset_date:0,add_offset:0,limit:100,max_id:0,min_id:0,hash:0});
    const ms=(h.messages||[]).filter(m=>m.date>=since&&m.message); stats[c.username||c.title]=ms.length;
    for(const m of ms){ if(!__VAC_KW.test(m.message)||__VAC_EX.test(m.message.slice(0,250))) continue; const btn=(m.reply_markup?.rows||[]).flatMap(r=>r.buttons.map(b=>b.url||b.type?.url||'')).filter(Boolean);
      const ct=[...new Set(m.message.match(__VAC_CT)||[])].filter(x=>!/(_ads|admin|shablon|_chat)$/i.test(x)&&x.toLowerCase()!=='@'+(c.username||'').toLowerCase());
      __VAC.push({ch:c.username||String(c.id), id:m.id, d:m.date, t:m.message, contacts:[...ct,...btn]}); }
  }catch(e){stats[c.title]='ERR '+(e?.type||e)} }
  __VAC.sort((a,b)=>b.d-a.d); return {stats, matches:__VAC.length};};
window.__vacList=(from=0,n=40,len=320)=>__VAC.slice(from,from+n).map((v,i)=>`#${i+from} [${v.ch}/${v.id}] ${new Date(v.d*1000).toLocaleString('en-GB',{timeZone:'Asia/Tashkent',day:'2-digit',hour:'2-digit',minute:'2-digit'})} {${v.contacts.join(' ')}} :: ${v.t.replace(/\s+/g,' ').slice(0,len)}`).join('\n');
window.__pmGroup=async()=>{const rr=await __api('contacts.resolveUsername',{username:'segment_CEO_bot'}); const u=rr.users[0];
  const com=await __api('messages.getCommonChats',{user_id:{_:'inputUser',user_id:u.id,access_hash:u.access_hash},max_id:0,limit:50}); const g=com.chats.find(c=>c.title.startsWith('PROYEKT MENEJERLAR'));
  if(!g) throw new Error('PM guruh topilmadi'); return {_:'inputPeerChannel',channel_id:g.id,access_hash:g.access_hash,title:g.title};};
window.__pmSend=async(text)=>{const g=await __pmGroup(); const {title,...peer}=g; const r=await __api('messages.sendMessage',{peer,random_id:__rid(),message:text,no_webpage:true}); return title+' '+r?._;};
'vacancy ok';
