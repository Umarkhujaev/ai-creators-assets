// Harakat: silliq skroll, so'zlarning niqob ortidan chiqishi, kirish pardasi, kursor yozuvi
const silliq=(()=>{const H=document.documentElement,nozik=matchMedia('(hover:hover) and (pointer:fine)').matches;
// o‘ va g‘ uchun to'g'ri belgi (matnda, maydon qiymatlarida emas)
const tuz=n=>{const p=n.parentNode,t=n.nodeValue;if(!p||t.indexOf("'")<0||/^(SCRIPT|STYLE|TEXTAREA|OPTION|PRE)$/.test(p.nodeName))return;n.nodeValue=t.replace(/([OoGg])'/g,'$1\u2018').replace(/'/g,'\u2019')};
const yur=r=>{if(r.nodeType===3)return tuz(r);if(r.nodeType!==1)return;const w=document.createTreeWalker(r,4);let n;while(n=w.nextNode())tuz(n)};
yur(document.body);new MutationObserver(L=>{for(const m of L)if(m.type==='characterData')tuz(m.target);else for(const n of m.addedNodes)yur(n)}).observe(document.body,{childList:true,subtree:true,characterData:true});
// Sarlavhani so'zlarga bo'lish: har so'z o'z niqobida
const soz=e=>{let i=0;const bol=n=>{for(const c of[...n.childNodes])if(c.nodeType===1)bol(c);else if(c.nodeType===3){const f=document.createDocumentFragment();for(const w of c.nodeValue.split(/(\s+)/)){if(!w)continue;if(/^\s+$/.test(w)){f.append(' ');continue}const a=document.createElement('span'),b=document.createElement('span');a.className='sw';b.textContent=w;b.style.setProperty('--i',i++);a.append(b);f.append(a)}c.replaceWith(f)}};e.setAttribute('aria-label',e.textContent.replace(/\s+/g,' ').trim());bol(e)};
let L=null;const to=(y,tez)=>{if(L)L.scrollTo(y,tez?{immediate:true,force:true}:{duration:1.5,easing:t=>1-Math.pow(1-t,4)});else scrollTo({top:y,behavior:tez||RM?'auto':'smooth'})};
if(RM){$('parda').remove();return{to}}
H.classList.add('js');document.querySelectorAll('[data-soz]').forEach(soz);
const io=new IntersectionObserver(E=>E.forEach(x=>{if(x.isIntersecting){x.target.classList.add('kor');io.unobserve(x.target)}}),{threshold:.2,rootMargin:'0px 0px -6% 0px'});
document.querySelectorAll('[data-soz],[data-ko],.q').forEach(e=>e.closest('#bosh')||io.observe(e));
// Kirish: shrift va video tayyor bo'lgach parda ko'tariladi
const ich=location.hash.length>1&&location.hash!=='#bosh',boshla=()=>{H.classList.add('tayyor');setTimeout(()=>$('bosh').querySelector('h1').classList.add('kor'),ich?0:420);setTimeout(()=>$('parda').remove(),1500)},t0=performance.now(),v=$('vd');
Promise.race([Promise.all([document.fonts?document.fonts.ready:0,new Promise(r=>v.readyState>2?r():v.addEventListener('canplay',r,{once:true}))]),new Promise(r=>setTimeout(r,2800))]).then(()=>setTimeout(boshla,ich?0:Math.max(0,1500-(performance.now()-t0))));
// Silliq skroll: faqat sichqonchali qurilmada
if(window.Lenis&&nozik){L=new Lenis({lerp:.1});const raf=t=>{L.raf(t);requestAnimationFrame(raf)};requestAnimationFrame(raf);const hol=()=>H.classList.contains('lock')||$('dlg').open?L.stop():L.start();new MutationObserver(hol).observe(H,{attributes:true,attributeFilter:['class']});new MutationObserver(hol).observe($('dlg'),{attributes:true,attributeFilter:['open']})}
// Bosh sarlavha skroll bilan ohista ketadi
const hi=document.querySelector('.hi');addEventListener('scroll',()=>{const y=scrollY,h=innerHeight;if(y<h&&!$('mijoz').hidden){hi.style.transform=`translate3d(0,${(-y*.16).toFixed(1)}px,0)`;hi.style.opacity=Math.max(0,1-y/h*1.7).toFixed(3)}},{passive:true});
// Xona ustida kursor yonida yozuv; suratni bossa keyingisi
if(nozik){const K=$('kur');let x=innerWidth/2,y=innerHeight/2,tx=x,ty=y,on=false;addEventListener('pointermove',e=>{tx=e.clientX;ty=e.clientY;const h=e.target.closest?e.target.closest('.rg polygon,.fl .lb,.xs_'):null;if(h)K.firstChild.textContent=h.closest('.xs_')?'Keyingi':'Ochish';if(!!h!==on){on=!!h;K.classList.toggle('on',on)}},{passive:true});document.addEventListener('pointerleave',()=>{on=false;K.classList.remove('on')});(function f(){x+=(tx-x)*.2;y+=(ty-y)*.2;K.style.transform=`translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`;requestAnimationFrame(f)})()}
document.addEventListener('click',e=>{const s=e.target.closest&&e.target.closest('.xs_');if(!s)return;const a=document.querySelector('#xona [data-im][aria-pressed=true]');if(a)(a.nextElementSibling||a.parentNode.firstElementChild).click()});
return{to}})();
