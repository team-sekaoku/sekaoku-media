import json
HEAD=r"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<!-- Google広告用（国内の出品者向け）2026-12-29。__NAME__ -->
<style>
html,body{margin:0;background:#000}
#stage{position:relative;width:__W__px;height:__H__px;overflow:hidden;background:#111;
  font-family:'Noto Sans CJK JP','Noto Color Emoji',sans-serif;font-weight:900;color:#fff}
#stage *{position:absolute;box-sizing:border-box}
.c{white-space:nowrap;line-height:1.05;text-align:center}
.full{left:0;top:0;width:__W__px;height:__H__px}
</style></head><body><div id="stage"></div>
<script>
const W=__W__,H=__H__,A='../../assets/';
const Y='#FFE600',P='#E6004F',C='#00E5FF',K='#0B0B12',NV='#13307F',NV2='#0B1B4D';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),pr=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,x)=>a+(b-a)*x,eo=x=>1-Math.pow(1-x,3);
const back=x=>{const c=2.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const pop=(t,t0,d=0.22)=>t<t0?0:back(pr(t,t0,t0+d));
const slam=(t,t0,d=0.16)=>t<t0?0:lerp(3,1,eo(pr(t,t0,t0+d)));
const wob=(t,sp=6,a=3)=>Math.sin(t*sp)*a;
function txt(s,o){const {x=W/2,y=H/2,size=100,color='#fff',stroke=K,sw=0,rot=0,sc=1,op=1}=o;if(sc<=0||op<=0)return'';
  return `<div class="c" style="left:${x}px;top:${y}px;font-size:${size}px;color:${color};opacity:${op};${sw?`-webkit-text-stroke:${sw}px ${stroke};paint-order:stroke fill;`:''}transform:translate(-50%,-50%) rotate(${rot}deg) scale(${sc})">${s}</div>`;}
function box(o){const {x,y,w,h,bg='#fff',r=0,rot=0,sc=1,op=1,border=''}=o;if(sc<=0||op<=0)return'';
  return `<div style="left:${x-w/2}px;top:${y-h/2}px;width:${w}px;height:${h}px;background:${bg};border-radius:${r}px;opacity:${op};${border?`border:${border};`:''}transform:rotate(${rot}deg) scale(${sc})"></div>`;}
function bg(t){return `<div class="full" style="background:repeating-conic-gradient(from ${t*20}deg at 50% 45%, ${NV2} 0 10deg, ${NV} 10deg 20deg)"></div><div class="full" style="background:radial-gradient(circle at 50% 45%,rgba(255,230,0,.22),rgba(0,0,0,0) 60%)"></div>`;}
function phone(src,x,y,w,sc=1,rot=0){if(sc<=0)return'';const h=w*1342/620;
  return `<div style="left:${x-w/2-14}px;top:${y-h/2-14}px;width:${w+28}px;height:${h+28}px;border-radius:${w*0.12}px;background:${K};border:6px solid #fff;overflow:hidden;transform:rotate(${rot}deg) scale(${sc});box-shadow:0 20px 60px rgba(0,0,0,.5)"><img src="${A}${src}.jpg" style="left:8px;top:8px;width:${w}px;height:${h}px;border-radius:${w*0.09}px"></div>`;}
function fig(x,y,h,sc=1,rot=0){if(sc<=0)return'';const w=h*543/950;
  return `<div style="left:${x-w/2}px;top:${y-h/2}px;width:${w}px;height:${h}px;border-radius:30px;overflow:hidden;border:8px solid #fff;background:#fff;transform:rotate(${rot}deg) scale(${sc});box-shadow:0 20px 60px rgba(0,0,0,.5)"><img src="${A}mirei.jpg" style="left:0;top:0;width:100%;height:100%"></div>`;}
function appIcon(x,y,size,sc=1,rot=0){if(sc<=0)return'';
  return `<div style="left:${x-size/2}px;top:${y-size/2}px;width:${size}px;height:${size}px;border-radius:${size*0.23}px;overflow:hidden;border:${Math.max(4,size*0.035)}px solid #fff;background:#000;transform:rotate(${rot}deg) scale(${sc})"><img src="${A}logo_s.png" style="left:0;top:0;width:100%;height:100%"></div>`;}
function globe(x,y,r,t,sc=1){if(sc<=0)return'';let s=`<div style="left:${x-r}px;top:${y-r}px;width:${2*r}px;height:${2*r}px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 35% 30%,#5BC8FF,#1466E0 60%,#0A2E8A);border:10px solid ${K};transform:scale(${sc})">`;
  for(const [bx,by,bw,bh] of [[0.1,0.3,0.5,0.3],[0.55,0.55,0.4,0.35],[0.95,0.25,0.45,0.25],[1.35,0.6,0.35,0.3],[1.7,0.35,0.4,0.28]]){const px=(((bx-t*0.25)%2)+2)%2;
    s+=`<div style="left:${(px-0.5)*2*r}px;top:${by*2*r}px;width:${bw*2*r}px;height:${bh*2*r}px;border-radius:45% 55% 50% 40%;background:#3EE07A;border:6px solid ${K}"></div>`;}
  return s+`</div>`;}
function pill(s,x,y,size,bgc,color,sc=1,rot=0){if(sc<=0)return'';
  return `<div class="c" style="left:${x}px;top:${y}px;font-size:${size}px;color:${color};background:${bgc};border:5px solid ${K};border-radius:${size}px;padding:${size*0.25}px ${size*0.6}px;transform:translate(-50%,-50%) rotate(${rot}deg) scale(${sc})">${s}</div>`;}
function confetti(t,t0,n=50){let s='';const l=t-t0;if(l<0)return'';const cols=[Y,P,C,'#35E06A','#fff'];
  for(let i=0;i<n;i++){const r1=Math.abs(Math.sin(i*12.9898)*43758.5)%1,r2=Math.abs(Math.sin(i*78.233)*43758.5)%1;
    const x=r1*W,y=-40+l*(300+r2*500)+((i*97)%H)*0.2;if(y>H)continue;s+=`<div style="left:${x}px;top:${y}px;width:18px;height:30px;background:${cols[i%5]};transform:rotate(${l*300+i*40}deg)"></div>`;}return s;}
"""
TAIL=r"""
function frame(T){let g=SC[SC.length-1];for(const x of SC){if(T>=x[0]&&T<x[1]){g=x;break;}}
  const s=FN[g[2]](T,g[0]);let fl=0;if(g[0]>0&&T<g[0]+0.08)fl=1-(T-g[0])/0.08;
  return `<div class="full">${s}</div>${hud(T)}${sub(T)}`+(fl>0?`<div class="full" style="background:#fff;opacity:${fl*0.15}"></div>`:'');}
function sub(t){for(const [a,b,s] of SUB){if(t>=a&&t<b){const n=[...s].length;const size=Math.max(34,Math.min(SUBMAX,Math.floor(SUBW/n)));
  return box({x:W/2,y:SUBY,w:SUBBW,h:size*1.75,bg:'rgba(11,27,77,.92)',r:14,border:`4px solid ${Y}`})+txt(s,{x:W/2,y:SUBY-2,size,color:'#fff'});}}return '';}
async function seek(t){const st=document.getElementById('stage');st.innerHTML=frame(t);
  await Promise.all([...st.querySelectorAll('img')].map(i=>i.decode().catch(()=>{})));}
seek(0);
</script></body></html>"""
NOTE0='※出金時の銀行振込手数料はかかります'
# ---------- vertical 9:16 ----------
V=r"""
const SUBY=1646,SUBW=980,SUBMAX=60,SUBBW=1040;
const SC=[[0,2.9,'hook'],[2.9,5.7,'s1'],[5.7,8.7,'s2'],[8.7,11.2,'s3'],[11.2,13.7,'s4'],[13.7,16.1,'zero'],[16.1,18.5,'end']];
const SUB=[[0,2.9,'そのグッズ、海外のファンが探してるかも！'],[2.9,5.7,'セカオクなら、日本語で出品するだけ'],[5.7,8.7,'英語と中国語には、自動で翻訳'],[8.7,11.2,'海外の「探してます」も届きます'],[11.2,13.7,'発送は、QRコードでかんたん'],[13.7,16.1,'月額も、出品も、0円！'],[16.1,18.5,'セカオク！']];
function hud(t){let s=box({x:180,y:210,w:318,h:92,bg:Y,r:12,border:`6px solid ${K}`})+appIcon(80,210,64)+txt('セカオク',{x:224,y:208,size:44,color:K});
  s+=box({x:414,y:210,w:112,h:56,bg:P,r:10,border:`5px solid ${K}`})+txt('アプリ',{x:414,y:208,size:30,color:'#fff'});
  if(t>=13.7&&t<16.1){s+=box({x:540,y:1772,w:760,h:50,bg:'rgba(0,0,0,.6)',r:25})+txt('__NOTE0__',{x:540,y:1771,size:30,color:'#fff'});}
  s+=txt('【PR】セカオクのプロモーションです',{x:540,y:1846,size:24,color:'#fff',op:.85,sw:6});
  s+=txt('※画面・金額は表示例、演出はイメージです。販売・価格を保証するものではありません',{x:540,y:1878,size:21,color:'#fff',op:.75,sw:5});return s;}
function step(t,t0,img,l1,l2,n){let s=bg(t);
  s+=pill(n,540,400,48,Y,K,pop(t,t0),-2);
  s+=txt(l1,{x:540,y:520,size:84,color:'#fff',stroke:K,sw:20,sc:pop(t,t0+0.05)});
  s+=txt(l2,{x:540,y:640,size:96,color:Y,stroke:K,sw:22,rot:-2,sc:slam(t,t0+0.25)});
  s+=phone(img,540,1170,370,pop(t,t0,0.3),wob(t,2,2));return s;}
const FN={
 hook:(t)=>{let s=bg(t);const z=t<0.05;
   s+=txt('そのグッズ',{x:540,y:470,size:130,color:'#fff',stroke:K,sw:26,sc:z?1:slam(t,0)});
   s+=txt('海外のファンが',{x:540,y:630,size:100,color:'#fff',stroke:K,sw:22,sc:z?1:pop(t,0.15)});
   s+=txt('探してるかも？',{x:540,y:770,size:120,color:Y,stroke:K,sw:26,rot:-3,sc:z?1:pop(t,0.35)});
   s+=globe(740,1180,200,t,z?1:pop(t,0.2));s+=fig(380,1160,560,z?1:pop(t,0.1),-4);
   s+=`<div class="c" style="left:850px;top:950px;font-size:110px;font-family:'Noto Color Emoji';transform:translate(-50%,-50%) rotate(${wob(t,4,8)}deg)">🔍</div>`;return s;},
 s1:(t,t0)=>step(t,t0,'s01_detail','日本語で','出品するだけ','セカオクなら'),
 s2:(t,t0)=>step(t,t0,'s05_translate','英語・中国語に','自動で翻訳','かんたん 1'),
 s3:(t,t0)=>step(t,t0,'s04_request','海外の「探してます」','も届く','かんたん 2'),
 s4:(t,t0)=>step(t,t0,'s07_ship','発送は','QRコードで','かんたん 3'),
 zero:(t,t0)=>{let s=bg(t);
   [['月額',0],['出品',0.35]].forEach(([w,d],i)=>{const y=720+i*380,p=pop(t,t0+d);
     s+=box({x:540,y,w:860,h:300,bg:'#fff',r:40,border:`10px solid ${K}`,sc:p,rot:i?2:-2});
     s+=txt(w,{x:330,y,size:110,color:NV,sc:p,rot:i?2:-2});s+=txt('0円',{x:700,y,size:200,color:P,sc:p,rot:i?2:-2});});
   return s;},
 end:(t,t0)=>{let s=bg(t)+confetti(t,t0+0.1,50);s+=appIcon(540,720,380,pop(t,t0,0.3),-3);
   s+=txt('セカオク',{x:540,y:1070,size:170,color:'#fff',stroke:K,sw:28,sc:pop(t,t0+0.1)});
   s+=box({x:540,y:1250,w:960,h:96,bg:'#fff',r:48,sc:pop(t,t0+0.4)});
   s+=txt('日本のアニメグッズを、海外のファンへ',{x:540,y:1248,size:50,color:NV,sc:pop(t,t0+0.4)});
   return s;}};
"""
# ---------- horizontal 16:9 30s ----------
Hz=r"""
const SUBY=930,SUBW=1500,SUBMAX=56,SUBBW=1700;
const SC=[[0,2.75,'open'],[2.75,6.7,'what'],[6.7,13.6,'st1'],[13.6,19.6,'st2'],[19.6,23.35,'st3'],[23.35,25.55,'zero'],[25.55,28.75,'you'],[28.75,30.0,'end']];
const SUB=[[0,2.75,'アニメグッズを海外に売るなら、セカオク！'],[2.75,6.7,'日本語で出品するだけで、海外のファンに届けられるアプリです'],
 [6.7,10.3,'STEP1 いつもどおり、日本語で出品'],[10.3,13.6,'英語と中国語には、自動で翻訳されます'],
 [13.6,16.6,'STEP2 海外の人から注文が入ります'],[16.6,19.6,'「探してます」のリクエストが届くことも'],
 [19.6,23.35,'STEP3 発送は、QRコードでかんたん'],[23.35,25.55,'月額も、出品も、0円'],[25.55,28.75,'しまってあるグッズ、海外のファンに見てもらおう'],[28.75,30.0,'セカオク！']];
function hud(t){let s=box({x:190,y:70,w:318,h:84,bg:Y,r:12,border:`6px solid ${K}`})+appIcon(90,70,58)+txt('セカオク',{x:234,y:68,size:42,color:K});
  s+=box({x:424,y:70,w:112,h:52,bg:P,r:10,border:`5px solid ${K}`})+txt('アプリ',{x:424,y:68,size:28,color:'#fff'});
  if(t>=23.35&&t<25.55){s+=box({x:960,y:1006,w:760,h:44,bg:'rgba(0,0,0,.6)',r:22})+txt('__NOTE0__',{x:960,y:1005,size:28,color:'#fff'});}
  s+=txt('【PR】セカオクのプロモーションです　※画面・金額は表示例、演出はイメージです。販売・価格を保証するものではありません',{x:960,y:1052,size:22,color:'#fff',op:.8,sw:5});return s;}
function stepH(t,t0,imgs,n,l1,l2,t2){let s=bg(t);
  s+=pill(n,520,260,54,Y,K,pop(t,t0),-2);
  s+=txt(l1,{x:520,y:420,size:84,color:'#fff',stroke:K,sw:20,sc:pop(t,t0+0.1)});
  s+=txt(l2,{x:520,y:560,size:t>=t2?(l2.length>9?74:90):0.01,color:Y,stroke:K,sw:22,rot:-2,sc:t>=t2?slam(t,t2):0});
  imgs.forEach((im,i)=>{const at=i?t2:t0;s+=phone(im,1280+i*330,560,280,pop(t,at,0.3),(i?4:-3)+wob(t,2,1.5));});return s;}
const FN={
 open:(t)=>{let s=bg(t);const z=t<0.05;
   s+=appIcon(560,430,330,z?1:slam(t,0),-4);
   s+=txt('セカオク',{x:1220,y:360,size:200,color:'#fff',stroke:K,sw:30,sc:z?1:pop(t,0.1)});
   s+=txt('アニメグッズを海外に売るなら',{x:1260,y:560,size:70,color:Y,stroke:K,sw:18,sc:z?1:pop(t,0.3)});
   s+=globe(1640,760,110,t,z?1:pop(t,0.5));return s;},
 what:(t,t0)=>{let s=bg(t);s+=fig(400,520,640,pop(t,t0,0.3),-4);
   s+=txt('日本語で出品するだけで',{x:1180,y:360,size:80,color:'#fff',stroke:K,sw:20,sc:pop(t,t0+0.1)});
   s+=txt('海外のファンに',{x:1180,y:510,size:110,color:Y,stroke:K,sw:24,rot:-2,sc:pop(t,t0+0.5)});
   s+=txt('届けられる',{x:1180,y:660,size:110,color:Y,stroke:K,sw:24,rot:-2,sc:pop(t,t0+0.8)});
   s+=globe(1660,760,100,t,pop(t,t0+1.0));return s;},
 st1:(t,t0)=>stepH(t,t0,['s01_detail','s05_translate'],'STEP 1','日本語で出品','英語・中国語に自動翻訳',10.3),
 st2:(t,t0)=>stepH(t,t0,['s03_home','s04_request'],'STEP 2','海外から注文','「探してます」も届く',16.6),
 st3:(t,t0)=>stepH(t,t0,['s07_ship'],'STEP 3','発送は','QRコードでかんたん',t0+0.6),
 zero:(t,t0)=>{let s=bg(t);[['月額',0],['出品',0.35]].forEach(([w,d],i)=>{const x=560+i*800,p=pop(t,t0+d);
     s+=box({x,y:500,w:700,h:340,bg:'#fff',r:40,border:`10px solid ${K}`,sc:p,rot:i?2:-2});
     s+=txt(w,{x:x-170,y:500,size:110,color:NV,sc:p,rot:i?2:-2});s+=txt('0円',{x:x+130,y:500,size:190,color:P,sc:p,rot:i?2:-2});});return s;},
 you:(t,t0)=>{let s=bg(t);s+=fig(420,520,620,pop(t,t0,0.3),3);
   s+=txt('しまってあるグッズ',{x:1200,y:380,size:96,color:'#fff',stroke:K,sw:22,sc:pop(t,t0+0.1)});
   s+=txt('海外のファンに',{x:1200,y:540,size:110,color:Y,stroke:K,sw:24,rot:-2,sc:pop(t,t0+0.4)});
   s+=txt('見てもらおう',{x:1200,y:690,size:110,color:Y,stroke:K,sw:24,rot:-2,sc:pop(t,t0+0.7)});return s;},
 end:(t,t0)=>{let s=bg(t)+confetti(t,t0+0.1,50);s+=appIcon(560,480,330,pop(t,t0,0.3),-3);
   s+=txt('セカオク',{x:1220,y:400,size:190,color:'#fff',stroke:K,sw:28,sc:pop(t,t0+0.1)});
   s+=box({x:1220,y:600,w:900,h:96,bg:'#fff',r:48,sc:pop(t,t0+0.3)});
   s+=txt('日本のアニメグッズを、海外のファンへ',{x:1220,y:598,size:48,color:NV,sc:pop(t,t0+0.3)});
   return s;}};
"""
# ---------- bumper 16:9 6s ----------
B=r"""
const SUBY=930,SUBW=1500,SUBMAX=56,SUBBW=1700;
const SC=[[0,2.3,'a'],[2.3,5.9,'end']];
const SUB=[[0,2.3,'アニメグッズを、海外へ。'],[2.3,5.9,'セカオク！']];
function hud(t){let s=box({x:190,y:70,w:318,h:84,bg:Y,r:12,border:`6px solid ${K}`})+appIcon(90,70,58)+txt('セカオク',{x:234,y:68,size:42,color:K});
  s+=box({x:424,y:70,w:112,h:52,bg:P,r:10,border:`5px solid ${K}`})+txt('アプリ',{x:424,y:68,size:28,color:'#fff'});
  s+=txt('【PR】セカオクのプロモーションです　※演出はイメージです。販売・価格を保証するものではありません',{x:960,y:1052,size:22,color:'#fff',op:.8,sw:5});return s;}
const FN={
 a:(t)=>{let s=bg(t);const z=t<0.05;s+=fig(420,520,640,z?1:pop(t,0),-4);
   s+=txt('アニメグッズを',{x:1180,y:400,size:110,color:'#fff',stroke:K,sw:24,sc:z?1:slam(t,0)});
   s+=txt('海外へ',{x:1180,y:580,size:170,color:Y,stroke:K,sw:30,rot:-3,sc:z?1:pop(t,0.3)});
   s+=globe(1640,760,110,t,z?1:pop(t,0.4));return s;},
 end:(t,t0)=>{let s=bg(t)+confetti(t,t0+0.1,50);s+=appIcon(560,480,330,pop(t,t0,0.3),-3);
   s+=txt('セカオク',{x:1220,y:380,size:190,color:'#fff',stroke:K,sw:28,sc:pop(t,t0+0.1)});
   s+=box({x:1220,y:580,w:860,h:96,bg:'#fff',r:48,sc:pop(t,t0+0.3)});
   s+=txt('日本語で出品するだけ',{x:1220,y:578,size:56,color:NV,sc:pop(t,t0+0.3)});
   return s;}};
"""
for name,w,h,body in [('ad_vertical_18s',1080,1920,V),('ad_horizontal_30s',1920,1080,Hz),('ad_bumper_6s',1920,1080,B)]:
    s=(HEAD+body+TAIL).replace('__W__',str(w)).replace('__H__',str(h)).replace('__NAME__',name).replace('__NOTE0__',NOTE0)
    open(f'/home/claude/sekaoku-media/kit/engine/ads/{name}.html','w').write(s)
print('ok')
