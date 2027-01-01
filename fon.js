// Orqa fon: 16 tomondan olingan majmua, bitta video. Yozuvlar kamera bilan birga yuradi.
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const fon=(()=>{const v=$('vd'),t=$('tus'),F=$('fon');let cur='',sh=0;
// Tor ekranga tik kadr, keng ekranga yotiq. Kamera raqamlari video bilan bir xil (proj3.c).
const TIK=matchMedia('(max-aspect-ratio:3/4)').matches,K=TIK?{fl:3,r:190,ra:0,h:150,ha:0,amp:.09,ly:10,lz:4,vw:720,vh:1280,f:'tik'}:{fl:1.25,r:208,ra:16,h:98,ha:16,amp:0,ly:13,lz:2,vw:1920,vh:1080,f:'aylanma'};
v.poster=`v/${K.f}.jpg`;const qoy=av=>{if(v.src)return;v.src=`v/${K.f}${av?'-av1':''}.mp4`;if(RM)v.pause();else v.play&&v.play().catch(()=>{})};
// AV1 silliq o'ynaydigan qurilmada yengil fayl, bo'lmasa H.264
try{const m=navigator.mediaCapabilities;if(m&&m.decodingInfo)Promise.race([m.decodingInfo({type:'file',video:{contentType:'video/mp4; codecs="av01.0.08M.08"',width:K.vw,height:K.vh,bitrate:15e5,framerate:30}}),new Promise(r=>setTimeout(r,400))]).then(r=>qoy(!!(r&&r.supported&&r.smooth&&r.powerEfficient)),()=>qoy(0));else qoy(0)}catch(e){qoy(0)}
v.addEventListener('error',()=>{if(/-av1/.test(v.src)){v.src=`v/${K.f}.mp4`;RM||v.play().catch(()=>{})}});
document.addEventListener('pointerdown',()=>{if(!RM&&v.paused&&!F.hidden)v.play().catch(()=>{})},{passive:true});
function pr(x,y,z){const P=6.28318531,q=(v.duration?v.currentTime/v.duration:0)%1,a=P*(K.amp?K.amp*Math.sin(P*q):q),c=Math.cos(P*q),R=K.r-K.ra*c,C=[R*Math.sin(a),13-R*Math.cos(a),K.h-K.ha*c],f=[-C[0],K.ly-C[1],K.lz-C[2]],l=Math.hypot(...f);f.forEach((q,i)=>f[i]=q/l);const rl=Math.hypot(f[0],f[1]),r=[f[1]/rl,-f[0]/rl,0],u=[r[1]*f[2],-r[0]*f[2],r[0]*f[1]-r[1]*f[0]],d=[x-C[0],y-C[1],z-C[2]],D=q=>q[0]*d[0]+q[1]*d[1]+q[2]*d[2],Z=D(f),W=F.clientWidth,H=F.clientHeight,s=Math.max(W/K.vw,H/K.vh);return[W/2+K.fl*D(r)/Z*K.vw*s,H/2-K.fl*D(u)/Z*K.vw*s+sh,a]}
const tint=(c,o)=>{const s=c+o;if(s!==cur){cur=s;t.style.background=c;t.style.opacity=o}};
return{v,pr,tint,tik:TIK,shift(q){q=q*F.clientHeight|0;if(q!==sh){sh=q;v.style.transform=q?`translateY(${q}px)`:''}},show(b){if(F.hidden===!b)return;F.hidden=!b;if(RM)return;b?v.play().catch(()=>{}):v.pause()}}})();
