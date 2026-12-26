// Raqobatchilar monitoringi v2 (26-dek). wk_helpers.js dan KEYIN o'rnating.
// await __competScan(days=30, users=__COMPET) -> window.__CH ; __sum(u) -> matn; __competJSON() -> qisqa statistika
window.__COMPET=['xondamirai','vibecodingkurs','rsadullaev','oybekustemirov','ilmixuz','aicreatorsuz','Abdulloh_Zokirovai','pulatovjurabek','Mahmudjon_Inomjonov'];
window.__CH=window.__CH||{};
window.__chPosts=async(ip,since)=>{let all=[]; let off=0; for(let i=0;i<6;i++){ const h=await __api('messages.getHistory',{peer:ip,offset_id:off,offset_date:0,add_offset:0,limit:100,max_id:0,min_id:0,hash:0}); const ms=(h.messages||[]).filter(m=>m._==='message'); if(!ms.length) break; all=all.concat(ms); off=ms[ms.length-1].id; if(ms[ms.length-1].date<since) break; }
 const msgs=all.filter(m=>m.date>=since); const seen={}; const posts=[];
 for(const m of msgs){ const k=m.grouped_id||m.id; if(!seen[k]){ seen[k]={id:m.id,d:m.date,v:0,fw:0,re:0,cm:0,type:'text',n:0,t:'',doc:'',btn:[],links:[]}; posts.push(seen[k]); } const p=seen[k]; p.n++; p.v=Math.max(p.v,m.views||0); p.fw=Math.max(p.fw,m.forwards||0); p.cm=Math.max(p.cm,m.replies?.replies||0); p.re=Math.max(p.re,(m.reactions?.results||[]).reduce((a,r)=>a+r.count,0));
   const mt=m.media?._; if(mt){ if(mt==='messageMediaPhoto') p.type=p.n>1?'album':'photo'; else if(mt==='messageMediaDocument'){ const d=m.media.document; const at=d?.attributes||[]; const fn=at.find(a=>a._==='documentAttributeFilename')?.file_name||''; const vid=at.find(a=>a._==='documentAttributeVideo'); const rnd=vid&&(vid.pFlags?.round_message||vid.round_message); const aud=at.some(a=>a._==='documentAttributeAudio'); p.type=rnd?'krujok':vid?'video':aud?'audio':'file'; if(fn) p.doc=fn; } else if(mt==='messageMediaPoll') p.type='poll'; else if(mt==='messageMediaWebPage') p.type=p.type==='text'?'link':p.type; else p.type=mt.replace('messageMedia','').toLowerCase(); }
   if(m.message&&!p.t) p.t=m.message; (m.reply_markup?.rows||[]).forEach(r=>r.buttons.forEach(b=>p.btn.push(b.text+(b.url?' -> '+b.url:'')))); (m.entities||[]).forEach(e=>{if(e.url) p.links.push(e.url)}); }
 return posts;};
window.__competScan=async(days=30,users=__COMPET)=>{const since=Date.now()/1000-days*86400; const out={};
 for(const u of users){ try{ const rr=await __api('contacts.resolveUsername',{username:u}); const ch=rr.chats[0]; const ip={_:'inputPeerChannel',channel_id:ch.id,access_hash:ch.access_hash};
   let full=null; try{ full=(await __api('channels.getFullChannel',{channel:{_:'inputChannel',channel_id:ch.id,access_hash:ch.access_hash}})).full_chat; }catch(e){}
   const posts=await __chPosts(ip,since); __CH[u]={title:ch.title, subs:full?.participants_count||ch.participants_count, about:full?.about||'', linked:!!full?.linked_chat_id, posts}; out[u]=posts.length;
 }catch(e){ out[u]='ERR '+(e?.type||e?.message||e); } }
 // o'z kanalimiz (id 4450294652, @biznes_tizimchilar)
 try{ const ip=await rootScope.managers.appPeersManager.getInputPeerById(-4450294652); const cc=await rootScope.managers.appChatsManager.getChat(4450294652); let full={}; try{ full=(await __api('channels.getFullChannel',{channel:{_:'inputChannel',channel_id:cc.id,access_hash:cc.access_hash}})).full_chat;}catch(e){}
   __CH['_biz']={title:cc.title, subs:full.participants_count||cc.participants_count, about:full.about||'', linked:!!full.linked_chat_id, posts:await __chPosts(ip,since)}; out['_biz']=__CH['_biz'].posts.length; }catch(e){ out['_biz']='ERR'; }
 return out;};
window.__sum=(u)=>{const c=__CH[u]; const P=c.posts; const vs=P.map(p=>p.v).sort((a,b)=>a-b); const med=vs[Math.floor(vs.length/2)]||0; const avg=Math.round(vs.reduce((a,b)=>a+b,0)/(vs.length||1));
 const fmt={}; P.forEach(p=>{fmt[p.type]=fmt[p.type]||{n:0,v:0}; fmt[p.type].n++; fmt[p.type].v+=p.v;}); const fm=Object.entries(fmt).map(([k,x])=>`${k}:${x.n}(${Math.round(x.v/x.n)})`).join(' ');
 const hrs={}; P.forEach(p=>{const h=new Date(p.d*1000).toLocaleString('en-GB',{timeZone:'Asia/Tashkent',hour:'2-digit',hour12:false}); hrs[h]=(hrs[h]||0)+1;}); const hr=Object.entries(hrs).sort((a,b)=>b[1]-a[1]).slice(0,5).map(([h,n])=>h+'h:'+n).join(' ');
 const top=[...P].sort((a,b)=>b.v-a.v).slice(0,5).map(p=>`  ${p.v}v ${p.re}r ${p.fw}f [${p.type}${p.doc?':'+p.doc:''}] ${p.t.replace(/\s+/g,' ').slice(0,110)}`).join('\n');
 return `### ${u} — ${c.title} | ${c.subs} obunachi | ${P.length} post | avg ${avg}, median ${med} (${Math.round(avg/(c.subs||1)*100)}%)\nformat(avg v): ${fm}\nsoatlar: ${hr}\nTOP:\n${top}`;};
window.__competJSON=()=>Object.fromEntries(Object.entries(__CH).map(([u,c])=>{const P=c.posts; const avg=Math.round(P.reduce((a,p)=>a+p.v,0)/(P.length||1)); return [u,{subs:c.subs,posts:P.length,avg,fwdTop:Math.max(0,...P.map(p=>p.fw))}];}));
'compet2 ok';
