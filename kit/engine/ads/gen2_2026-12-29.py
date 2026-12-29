# Google広告用（国内の出品者向け・ドパガキ版）2026-12-29 作り直し
import json,os
OUT='/home/claude/sekaoku-media/kit/engine/ads/'
HEAD=r"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<!-- Google広告用（国内の出品者向け・ドパガキ版）2026-12-29。__NAME__ -->
<style>
html,body{margin:0;background:#000}
#stage{position:relative;width:__W__px;height:__H__px;overflow:hidden;background:#111;
  font-family:'Noto Sans CJK JP','Noto Color Emoji',sans-serif;font-weight:900;color:#fff}
#stage *{position:absolute;box-sizing:border-box}
.c{white-space:nowrap;line-height:1.05;text-align:center}
.full{left:0;top:0;width:__W__px;height:__H__px}
</style></head><body><div id="stage"></div>
<script>
const W=__W__,H=__H__,VAR='__VAR__',A='../../assets/';
const Y='#FFE600',P='#E6004F',C='#00E5FF',K='#0B0B12',G='#35E06A',O='#FF8A00',NV='#13307F',R='#FF2D2D';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),pr=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,x)=>a+(b-a)*x,eo=x=>1-Math.pow(1-x,3);
const back=x=>{const c=2.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const pop=(t,t0,d=0.18)=>t<t0?0:back(pr(t,t0,t0+d));
const slam=(t,t0,d=0.13)=>t<t0?0:lerp(3.4,1,eo(pr(t,t0,t0+d)));
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const shk=(t,t0,d,a)=>{if(t<t0||t>t0+d)return[0,0];const k=1-(t-t0)/d,f=Math.floor(t*30+0.01);return[(rnd(f)*2-1)*a*k,(rnd(f+99)*2-1)*a*k]};
const wob=(t,sp=6,a=3)=>Math.sin(t*sp)*a;
function txt(s,o){const {x=W/2,y=H/2,size=100,color='#fff',stroke=K,sw=0,rot=0,sc=1,op=1,sh=''}=o;if(sc<=0||op<=0)return'';
  return `<div class="c" style="left:${x}px;top:${y}px;font-size:${size}px;color:${color};opacity:${op};${sw?`-webkit-text-stroke:${sw}px ${stroke};paint-order:stroke fill;`:''}${sh?`text-shadow:${sh};`:''}transform:translate(-50%,-50%) rotate(${rot}deg) scale(${sc})">${s}</div>`;}
function box(o){const {x,y,w,h,bg='#fff',r=0,rot=0,sc=1,op=1,border=''}=o;if(sc<=0||op<=0)return'';
  return `<div style="left:${x-w/2}px;top:${y-h/2}px;width:${w}px;height:${h}px;background:${bg};border-radius:${r}px;opacity:${op};${border?`border:${border};`:''}transform:rotate(${rot}deg) scale(${sc})"></div>`;}
function burst(t,c1,c2){const cx=W/2,cy=H*0.45;return `<div class="full" style="background:repeating-conic-gradient(from ${t*70}deg at ${cx}px ${cy}px, ${c1} 0 9deg, ${c2} 9deg 18deg)"></div><div class="full" style="background:radial-gradient(circle at ${cx}px ${cy}px,rgba(255,255,255,.35),rgba(0,0,0,0) 45%,rgba(0,0,0,.4) 100%)"></div>`;}
function emo(e,x,y,size,sc=1,rot=0){if(sc<=0)return'';return `<div class="c" style="left:${x}px;top:${y}px;font-size:${size}px;font-family:'Noto Color Emoji';font-weight:400;transform:translate(-50%,-50%) rotate(${rot}deg) scale(${sc})">${e}</div>`;}
function phone(src,x,y,w,sc=1,rot=0){if(sc<=0)return'';const h=w*1342/620;
  return `<div style="left:${x-w/2-14}px;top:${y-h/2-14}px;width:${w+28}px;height:${h+28}px;border-radius:${w*0.12}px;background:${K};border:6px solid #fff;overflow:hidden;transform:rotate(${rot}deg) scale(${sc});box-shadow:0 20px 60px rgba(0,0,0,.5)"><img src="${A}${src}.jpg" style="left:8px;top:8px;width:${w}px;height:${h}px;border-radius:${w*0.09}px"></div>`;}
function fig(x,y,h,sc=1,rot=0){if(sc<=0)return'';const w=h*543/950;
  return `<div style="left:${x-w/2}px;top:${y-h/2}px;width:${w}px;height:${h}px;border-radius:30px;overflow:hidden;border:10px solid ${K};background:#fff;transform:rotate(${rot}deg) scale(${sc});box-shadow:0 0 0 8px #fff,0 20px 60px rgba(0,0,0,.5)"><img src="${A}mirei.jpg" style="left:0;top:0;width:100%;height:100%"></div>`;}
function appIcon(x,y,size,sc=1,rot=0){if(sc<=0)return'';
  return `<div style="left:${x-size/2}px;top:${y-size/2}px;width:${size}px;height:${size}px;border-radius:${size*0.23}px;overflow:hidden;border:${Math.max(4,size*0.035)}px solid #fff;background:#000;transform:rotate(${rot}deg) scale(${sc})"><img src="${A}logo_s.png" style="left:0;top:0;width:100%;height:100%"></div>`;}
function globe(x,y,r,t,sc=1){if(sc<=0)return'';let s=`<div style="left:${x-r}px;top:${y-r}px;width:${2*r}px;height:${2*r}px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 35% 30%,#5BC8FF,#1466E0 60%,#0A2E8A);border:10px solid ${K};transform:scale(${sc})">`;
  for(const [bx,by,bw,bh] of [[0.1,0.3,0.5,0.3],[0.55,0.55,0.4,0.35],[0.95,0.25,0.45,0.25],[1.35,0.6,0.35,0.3],[1.7,0.35,0.4,0.28]]){const px=(((bx-t*0.4)%2)+2)%2;
    s+=`<div style="left:${(px-0.5)*2*r}px;top:${by*2*r}px;width:${bw*2*r}px;height:${bh*2*r}px;border-radius:45% 55% 50% 40%;background:#3EE07A;border:6px solid ${K}"></div>`;}
  return s+`</div>`;}
function pill(s,x,y,size,bgc,color,sc=1,rot=0){if(sc<=0)return'';
  return `<div class="c" style="left:${x}px;top:${y}px;font-size:${size}px;color:${color};background:${bgc};border:6px solid ${K};border-radius:${size}px;padding:${size*0.22}px ${size*0.55}px;transform:translate(-50%,-50%) rotate(${rot}deg) scale(${sc})">${s}</div>`;}
function cross(x,y,s,sc=1){if(sc<=0)return'';return box({x,y,w:s,h:s*0.16,bg:R,r:20,rot:45,sc,border:`6px solid ${K}`})+box({x,y,w:s,h:s*0.16,bg:R,r:20,rot:-45,sc,border:`6px solid ${K}`});}
function qr(x,y,s,sc=1){if(sc<=0)return'';let q=`<div style="left:${x-s/2}px;top:${y-s/2}px;width:${s}px;height:${s}px;background:#fff;border:8px solid ${K};border-radius:16px;transform:scale(${sc})">`;
  const n=9,c=(s-40)/n;for(let i=0;i<n;i++)for(let j=0;j<n;j++){const corner=(i<3&&j<3)||(i<3&&j>5)||(i>5&&j<3);const on=corner?((i%3!==1||j%3!==1)&&!(i%3===1&&j%3===1)):rnd(i*17+j*5)>0.5;
    if(on)q+=`<div style="left:${12+j*c}px;top:${12+i*c}px;width:${c}px;height:${c}px;background:${K}"></div>`;}
  return q+`</div>`;}
function ureCard(x,y,w,t,t0,sc=1){if(sc<=0)return'';const h=w*0.78;let s=`<div style="left:${x-w/2}px;top:${y-h/2}px;width:${w}px;height:${h}px;transform:scale(${sc})">`;
  s+=`<div style="left:0;top:0;width:${w}px;height:${h}px;background:#fff;border:10px solid ${K};border-radius:36px"></div>`;
  s+=`<div style="left:0;top:0;width:${w}px;height:${h*0.24}px;background:${K};border-radius:36px 36px 0 0"></div>`;
  s+=`<div class="c" style="left:${w/2}px;top:${h*0.12}px;font-size:${w*0.085}px;color:${Y};transform:translate(-50%,-50%)">ウレAI　参考相場</div>`;
  s+=`<div class="c" style="left:${w*0.3}px;top:${h*0.45}px;font-size:${w*0.075}px;color:#556;transform:translate(-50%,-50%)">🇯🇵 国内</div>`;
  s+=`<div class="c" style="left:${w*0.68}px;top:${h*0.45}px;font-size:${w*0.1}px;color:#556;transform:translate(-50%,-50%)">5,000円</div>`;
  const p=pop(t,t0+0.35);if(p>0){s+=`<div style="left:${w*0.05}px;top:${h*0.6}px;width:${w*0.9}px;height:${h*0.3}px;background:${Y};border:8px solid ${K};border-radius:24px;transform:scale(${p})"></div>`;
  s+=`<div class="c" style="left:${w*0.3}px;top:${h*0.75}px;font-size:${w*0.075}px;color:${K};transform:translate(-50%,-50%) scale(${p})">🌍 海外</div>`;
  s+=`<div class="c" style="left:${w*0.68}px;top:${h*0.75}px;font-size:${w*0.13}px;color:${P};transform:translate(-50%,-50%) scale(${p})">8,000円</div>`;}
  return s+`</div>`;}
function bars(x,y,hmax,t,t0,sc=1){if(sc<=0)return'';let s='';const bw=W>H?190:200,gap=W>H?60:70;
  const h1=hmax*0.55,h2=hmax*pr(t,t0,t0+0.25);
  s+=box({x:x-bw/2-gap/2,y:y-h1/2,w:bw,h:h1,bg:'#9aa0ad',r:16,border:`8px solid ${K}`,sc});
  s+=txt('国内',{x:x-bw/2-gap/2,y:y+50,size:46,color:'#fff',stroke:K,sw:12,sc});
  s+=txt('5,000円',{x:x-bw/2-gap/2,y:y-h1-46,size:50,color:'#fff',stroke:K,sw:12,sc});
  if(t>=t0){s+=box({x:x+bw/2+gap/2,y:y-h2/2,w:bw,h:h2,bg:Y,r:16,border:`8px solid ${K}`,sc});
    s+=txt('海外',{x:x+bw/2+gap/2,y:y+50,size:46,color:Y,stroke:K,sw:12,sc});
    s+=txt('8,000円！？',{x:BIGX,y:BIGY,size:BIGS,color:Y,stroke:K,sw:30,rot:-5,sc:slam(t,t0+0.15)});s+=sparks(t,t0+0.15,BIGX,BIGY,300);}
  return s;}
function confetti(t,t0,n=50){let s='';const l=t-t0;if(l<0)return'';const cols=[Y,P,C,G,'#fff'];
  for(let i=0;i<n;i++){const x=rnd(i)*W,y=-40+l*(400+rnd(i+7)*600)+rnd(i+3)*H*0.25;if(y>H)continue;s+=`<div style="left:${x}px;top:${y}px;width:20px;height:34px;background:${cols[i%5]};transform:rotate(${l*400+i*40}deg)"></div>`;}return s;}
function sparks(t,t0,cx,cy,rr,n=10){let s='';const l=t-t0;if(l<0||l>0.7)return'';for(let i=0;i<n;i++){const a=i/n*6.283+0.3,d=rr*(0.4+eo(l/0.7)*0.8);s+=emo(i%2?'⚡':'✨',cx+Math.cos(a)*d,cy+Math.sin(a)*d,70,1-l/0.7*0.6,i*30);}return s;}
"""
TAIL=r"""
function frame(T){let g=SC[SC.length-1];for(const x of SC){if(T>=x[0]&&T<x[1]){g=x;break;}}
  const [dx,dy]=shk(T,g[0],0.25,26);const s=FN[g[2]](T,g[0]);
  let fl=0;if(g[0]>0&&T<g[0]+0.1)fl=1-(T-g[0])/0.1;
  return `<div class="full" style="transform:translate(${dx}px,${dy}px)">${s}</div>${hud(T)}${sub(T)}`+(fl>0?`<div class="full" style="background:#fff;opacity:${fl*0.55}"></div>`:'');}
function sub(t){for(const [a,b,s] of SUB){if(t>=a&&t<b){const n=[...s].length;const size=Math.max(34,Math.min(SUBMAX,Math.floor(SUBW/n)));
  return box({x:W/2,y:SUBY,w:SUBBW,h:size*1.75,bg:'rgba(11,11,18,.88)',r:14,border:`5px solid ${Y}`})+txt(s,{x:W/2,y:SUBY-2,size,color:'#fff'});}}return '';}
function note(t){for(const [a,b,s] of NOTES){if(t>=a&&t<b)return s;}return '';}
async function seek(t){const st=document.getElementById('stage');st.innerHTML=frame(t);
  await Promise.all([...st.querySelectorAll('img')].map(i=>i.decode().catch(()=>{})));}
seek(0);
</script></body></html>"""

N_PRICE='※ウレAIの参考相場の表示例です。この値段で売れるとは限りません'
N_FEE='※出金時に振込手数料330円（1回ごと）がかかります'
N_SHIP='※送れる品物・重さは配送先によって異なります'

def times(kind):
    # returns (scene list, line starts) per kind
    if kind=='v':
        return dict(dur=22.3,sc=[[0,3.2,'hook'],[3.2,5.5,'ure'],[5.5,6.6,'f1'],[6.6,8.7,'f2'],[8.7,10.6,'f3'],[10.6,12.2,'f4'],[12.2,15.6,'zero'],[15.6,18.0,'safe'],[18.0,20.8,'cta'],[20.8,22.3,'end']],
          lines=[('hook',0.0,1.15),('ure',3.25,1.08),('f1',5.55,1.0),('f2',6.65,1.1),('f3',8.75,1.08),('f4',10.65,1.08),('zero',12.3,1.1),('safe',15.65,1.1),('cta',18.05,1.1),('end',20.9,1.0)])
    if kind=='h':
        return dict(dur=30.0,sc=[[0,3.1,'hook'],[3.1,7.3,'brand'],[7.3,9.5,'ure'],[9.5,10.6,'f1'],[10.6,12.7,'f2'],[12.7,14.6,'f3'],[14.6,16.2,'f4'],[16.2,19.6,'zero'],[19.6,22.5,'world'],[22.5,25.0,'safe'],[25.0,28.0,'cta'],[28.0,30.0,'end']],
          lines=[('hook',0.0,1.15),('brand',3.15,1.15),('ure',7.35,1.08),('f1',9.55,1.0),('f2',10.65,1.1),('f3',12.75,1.08),('f4',14.65,1.08),('zero',16.3,1.1),('c132',19.65,1.08),('safe',22.6,1.1),('cta',25.05,1.1),('end',28.1,1.0)])
SUBTXT={'hookA':'待って！そのフィギュア、海外だと8,000円！？','hookB':'待って！売れても販売手数料0円のアプリ、知ってる！？','hookC':'待って！英語できなくても、海外に出品できるって知ってた！？',
 'ure':'ウレAIで、海外の相場がすぐ分かる！','f1':'英語、いらない！','f2':'日本語で出品、自動で翻訳！','f3':'発送は、QRかざすだけ！','f4':'売上は、日本円で口座へ！',
 'zero':'しかも！売れても販売手数料0円！！','zeroB':'もう一回！販売手数料0円！！','safe':'支払いを確認してから発送だから、安心！','cta':'まずは、持ってるグッズの海外相場、見てみて！',
 'brand':'海外の相場が分かって、販売手数料0円で出品できるアプリ、セカオク！','c132':'132の国と地域に届く！','end':'セカオク！'}
def build(kind,var):
    T=times(kind);SC=T['sc'];sc_end={x[2]:x[1] for x in SC};sc_start={x[2]:x[0] for x in SC}
    sub=[];notes=[]
    for name,a,b in [(x[2],x[0],x[1]) for x in SC]:
        key={'hook':'hook'+var,'zero':'zeroB' if var=='B' else 'zero','world':'c132'}.get(name,name)
        sub.append([a,b,SUBTXT[key]])
        n={'hook':N_PRICE if var=='A' else (N_FEE if var=='B' else ''),'ure':N_PRICE,'zero':N_FEE,'world':N_SHIP,'cta':N_PRICE,'brand':N_FEE}.get(name,'')
        if n: notes.append([a,b,n])
    lines=[]
    for lid,st,ms in T['lines']:
        clip={'hook':'h'+var,'zero':'zeroB' if var=='B' else 'zero'}.get(lid,lid)
        lines.append({'id':clip,'start':st,'read':SUBTXT.get({'hook':'hook'+var}.get(lid,lid if lid!='zero' else ('zeroB' if var=='B' else 'zero')),''),'min_speed':ms})
    return T,sub,notes,lines

V=r"""
const SUBY=1640,SUBW=980,SUBMAX=60,SUBBW=1040,BIGX=540,BIGY=800,BIGS=170;
function hud(t){let s=box({x:180,y:210,w:318,h:92,bg:Y,r:12,border:`6px solid ${K}`})+appIcon(80,210,64)+txt('セカオク',{x:224,y:208,size:44,color:K});
  s+=box({x:414,y:210,w:112,h:56,bg:P,r:10,border:`5px solid ${K}`})+txt('アプリ',{x:414,y:208,size:30,color:'#fff'});
  const n=note(t);if(n){const w=Math.min(1040,[...n].length*27+60);s+=box({x:540,y:1752,w,h:52,bg:'rgba(0,0,0,.72)',r:26})+txt(n,{x:540,y:1751,size:27,color:'#fff'});}
  s+=txt('【PR】セカオクのプロモーションです',{x:540,y:1830,size:26,color:'#fff',op:.9,sw:6});
  s+=txt('※画面・金額は表示例、演出はイメージです。販売・価格を保証するものではありません',{x:540,y:1868,size:22,color:'#fff',op:.8,sw:5});return s;}
const FN={
 hook:(t)=>{const z=t<0.05;let s='';
  if(VAR==='A'){s+=burst(t,'#B3001B','#E0102F');
    s+=txt('待って！！',{x:540,y:430,size:170,color:Y,stroke:K,sw:30,rot:-4,sc:z?1:slam(t,0)});
    s+=txt('そのフィギュア 海外だと',{x:540,y:600,size:72,color:'#fff',stroke:K,sw:18,sc:z?1:pop(t,0.25)});
    s+=fig(290,1180,560,z?1:pop(t,0.1),-5);s+=bars(780,1450,480,t,1.3,z?1:pop(t,0.3));}
  else if(VAR==='B'){s+=burst(t,'#007A3D','#00B359');
    s+=txt('待って！！',{x:540,y:430,size:170,color:Y,stroke:K,sw:30,rot:-4,sc:z?1:slam(t,0)});
    s+=txt('売れても',{x:540,y:640,size:110,color:'#fff',stroke:K,sw:24,sc:z?1:pop(t,0.3)});
    s+=box({x:540,y:960,w:960,h:420,bg:'#fff',r:44,border:`12px solid ${K}`,rot:-3,sc:z?1:pop(t,0.6)});
    s+=txt('販売手数料',{x:540,y:840,size:96,color:NV,rot:-3,sc:z?1:pop(t,0.6)});
    s+=txt('0円',{x:540,y:1030,size:260,color:P,rot:-3,sc:z?1:slam(t,0.9)});s+=sparks(t,0.9,540,1000,420);
    s+=txt('のアプリ、知ってる！？',{x:540,y:1290,size:84,color:Y,stroke:K,sw:20,sc:z?1:pop(t,1.6)});}
  else {s+=burst(t,'#0A2E8A','#1466E0');
    s+=txt('待って！！',{x:540,y:430,size:170,color:Y,stroke:K,sw:30,rot:-4,sc:z?1:slam(t,0)});
    s+=box({x:540,y:720,w:520,h:220,bg:'#fff',r:30,border:`10px solid ${K}`,sc:z?1:pop(t,0.2)});s+=txt('英語',{x:540,y:716,size:140,color:NV,sc:z?1:pop(t,0.2)});s+=cross(540,720,330,z?1:slam(t,0.7));
    s+=txt('できなくても',{x:540,y:950,size:96,color:'#fff',stroke:K,sw:22,sc:z?1:pop(t,0.9)});
    s+=txt('海外に出品できる！？',{x:540,y:1110,size:104,color:Y,stroke:K,sw:24,rot:-3,sc:z?1:slam(t,1.4)});
    s+=globe(540,1380,150,t,z?1:pop(t,1.6));}
  return s;},
 ure:(t,t0)=>{let s=burst(t,'#E6A800',Y);
  s+=pill('ウレAI',540,420,70,K,Y,slam(t,t0),-3);
  s+=ureCard(540,860,820,t,t0,pop(t,t0+0.1));
  s+=txt('海外の相場が',{x:540,y:1250,size:100,color:'#fff',stroke:K,sw:24,sc:pop(t,t0+0.6)});
  s+=txt('すぐ分かる！',{x:540,y:1390,size:130,color:P,stroke:'#fff',sw:16,rot:-3,sc:slam(t,t0+0.9)});return s;},
 f1:(t,t0)=>{let s=burst(t,'#B3001B','#E0102F');
  s+=box({x:540,y:820,w:700,h:320,bg:'#fff',r:40,border:`12px solid ${K}`,sc:pop(t,t0)});s+=txt('英語',{x:540,y:814,size:210,color:NV,sc:pop(t,t0)});
  s+=cross(540,820,460,slam(t,t0+0.25));s+=txt('いらない！',{x:540,y:1200,size:136,color:Y,stroke:K,sw:30,rot:-4,sc:slam(t,t0+0.45)});return s;},
 f2:(t,t0)=>{let s=burst(t,'#0A2E8A','#1466E0');
  s+=txt('日本語で出品',{x:540,y:420,size:110,color:'#fff',stroke:K,sw:24,sc:slam(t,t0)});
  s+=phone('s05_translate',540,1000,330,pop(t,t0+0.1),-3);
  s+=pill('English',250,850,48,'#fff',NV,pop(t,t0+0.6),-8);s+=pill('中文',850,980,48,'#fff',NV,pop(t,t0+0.8),8);
  s+=txt('自動で翻訳！',{x:540,y:1440,size:130,color:Y,stroke:K,sw:28,rot:-3,sc:slam(t,t0+0.9)});return s;},
 f3:(t,t0)=>{let s=burst(t,'#007A3D','#00B359');
  s+=txt('発送は',{x:540,y:420,size:110,color:'#fff',stroke:K,sw:24,sc:slam(t,t0)});
  s+=phone('s07_ship',360,1000,300,pop(t,t0+0.1),-4);s+=qr(780,930,280,pop(t,t0+0.4));s+=emo('📮',800,1200,150,pop(t,t0+0.6),wob(t,8,6));
  s+=txt('QRかざすだけ！',{x:540,y:1440,size:122,color:Y,stroke:K,sw:28,rot:-3,sc:slam(t,t0+0.7)});return s;},
 f4:(t,t0)=>{let s=burst(t,'#5B2BC9','#7F4DFF');
  s+=txt('売上は',{x:540,y:420,size:110,color:'#fff',stroke:K,sw:24,sc:slam(t,t0)});
  s+=phone('s06_sales',360,1000,300,pop(t,t0+0.1),-4);s+=emo('🏦',800,900,220,pop(t,t0+0.3),wob(t,6,5));
  s+=txt('日本円で口座へ！',{x:540,y:1440,size:116,color:Y,stroke:K,sw:28,rot:-3,sc:slam(t,t0+0.5)});return s;},
 zero:(t,t0)=>{let s=burst(t,'#B3001B','#FF2D55');
  s+=pill(VAR==='B'?'もう一回！':'しかも！',540,420,80,Y,K,slam(t,t0),-4);
  s+=txt('売れても',{x:540,y:600,size:100,color:'#fff',stroke:K,sw:24,sc:pop(t,t0+0.3)});
  s+=box({x:540,y:1000,w:980,h:540,bg:'#fff',r:50,border:`14px solid ${K}`,rot:-3,sc:pop(t,t0+0.5)});
  s+=txt('販売手数料',{x:540,y:840,size:110,color:NV,rot:-3,sc:pop(t,t0+0.5)});
  s+=txt('0円',{x:540,y:1070,size:330,color:P,rot:-3,sc:slam(t,t0+1.1)});s+=sparks(t,t0+1.1,540,1040,480,12);
  return s;},
 safe:(t,t0)=>{let s=burst(t,'#0A2E8A','#1466E0');
  s+=emo('🛡️',540,560,300,slam(t,t0),wob(t,4,4));
  s+=pill('① 購入者が支払い',540,860,58,'#fff',NV,pop(t,t0+0.3),-2);s+=txt('▼',{x:540,y:965,size:60,color:Y,sc:pop(t,t0+0.4)});
  s+=pill('② 支払いを確認',540,1060,58,'#fff',NV,pop(t,t0+0.5),2);s+=txt('▼',{x:540,y:1165,size:60,color:Y,sc:pop(t,t0+0.6)});
  s+=pill('③ それから発送',540,1260,58,Y,K,pop(t,t0+0.7),-2);
  s+=txt('安心！',{x:540,y:1450,size:150,color:Y,stroke:K,sw:30,rot:-4,sc:slam(t,t0+1.3)});return s;},
 cta:(t,t0)=>{let s=burst(t,'#E6A800',Y);
  s+=txt('まずは',{x:540,y:400,size:96,color:K,stroke:'#fff',sw:16,sc:slam(t,t0)});
  s+=txt('持ってるグッズの',{x:540,y:530,size:96,color:'#fff',stroke:K,sw:22,sc:pop(t,t0+0.2)});
  s+=fig(270,950,500,pop(t,t0+0.3),-5);s+=ureCard(730,940,500,t,t0+0.2,pop(t,t0+0.4));
  s+=txt('海外相場、見てみて！',{x:540,y:1400,size:104,color:P,stroke:'#fff',sw:16,rot:-3,sc:slam(t,t0+0.9)});return s;},
 end:(t,t0)=>{let s=burst(t,'#B3001B','#E0102F')+confetti(t,t0,60);
  s+=appIcon(540,700,400,slam(t,t0),-4);
  s+=txt('セカオク',{x:540,y:1080,size:190,color:Y,stroke:K,sw:32,sc:pop(t,t0+0.1)});
  s+=box({x:540,y:1270,w:960,h:100,bg:'#fff',r:50,sc:pop(t,t0+0.35)});
  s+=txt('日本のアニメグッズを、海外のファンへ',{x:540,y:1268,size:52,color:NV,sc:pop(t,t0+0.35)});return s;}};
"""
HZ=r"""
const SUBY=940,SUBW=1500,SUBMAX=56,SUBBW=1760,BIGX=1450,BIGY=640,BIGS=120;
function hud(t){let s=box({x:190,y:66,w:318,h:84,bg:Y,r:12,border:`6px solid ${K}`})+appIcon(90,66,58)+txt('セカオク',{x:234,y:64,size:42,color:K});
  s+=box({x:424,y:66,w:112,h:52,bg:P,r:10,border:`5px solid ${K}`})+txt('アプリ',{x:424,y:64,size:28,color:'#fff'});
  if(t<3.1){s+=box({x:1650,y:66,w:440,h:84,bg:'#fff',r:42,border:`6px solid ${K}`})+txt('アニメグッズを海外へ',{x:1650,y:64,size:40,color:NV});}
  const n=note(t);if(n){const w=Math.min(1500,[...n].length*26+60);s+=box({x:960,y:1006,w,h:46,bg:'rgba(0,0,0,.72)',r:23})+txt(n,{x:960,y:1005,size:26,color:'#fff'});}
  s+=txt('【PR】セカオクのプロモーションです　※画面・金額は表示例、演出はイメージです。販売・価格を保証するものではありません',{x:960,y:1054,size:22,color:'#fff',op:.85,sw:5});return s;}
const FN={
 hook:(t)=>{const z=t<0.05;let s='';
  if(VAR==='A'){s+=burst(t,'#B3001B','#E0102F');
    s+=txt('待って！！',{x:1250,y:210,size:160,color:Y,stroke:K,sw:30,rot:-4,sc:z?1:slam(t,0)});
    s+=txt('そのフィギュア 海外だと',{x:1250,y:360,size:70,color:'#fff',stroke:K,sw:18,sc:z?1:pop(t,0.25)});
    s+=fig(280,540,600,z?1:pop(t,0.1),-5);s+=bars(760,800,340,t,1.3,z?1:pop(t,0.3));}
  else if(VAR==='B'){s+=burst(t,'#007A3D','#00B359');
    s+=txt('待って！！',{x:960,y:220,size:150,color:Y,stroke:K,sw:28,rot:-4,sc:z?1:slam(t,0)});
    s+=txt('売れても',{x:420,y:540,size:110,color:'#fff',stroke:K,sw:24,sc:z?1:pop(t,0.3)});
    s+=box({x:1180,y:560,w:1080,h:380,bg:'#fff',r:44,border:`12px solid ${K}`,rot:-3,sc:z?1:pop(t,0.6)});
    s+=txt('販売手数料',{x:1000,y:560,size:96,color:NV,rot:-3,sc:z?1:pop(t,0.6)});
    s+=txt('0円',{x:1490,y:570,size:230,color:P,rot:-3,sc:z?1:slam(t,0.9)});s+=sparks(t,0.9,1490,560,330);
    s+=txt('のアプリ、知ってる！？',{x:1180,y:830,size:80,color:Y,stroke:K,sw:20,sc:z?1:pop(t,1.6)});}
  else {s+=burst(t,'#0A2E8A','#1466E0');
    s+=txt('待って！！',{x:960,y:220,size:150,color:Y,stroke:K,sw:28,rot:-4,sc:z?1:slam(t,0)});
    s+=box({x:420,y:540,w:520,h:220,bg:'#fff',r:30,border:`10px solid ${K}`,sc:z?1:pop(t,0.2)});s+=txt('英語',{x:420,y:536,size:140,color:NV,sc:z?1:pop(t,0.2)});s+=cross(420,540,330,z?1:slam(t,0.7));
    s+=txt('できなくても',{x:1200,y:450,size:96,color:'#fff',stroke:K,sw:22,sc:z?1:pop(t,0.9)});
    s+=txt('海外に出品できる！？',{x:1200,y:620,size:104,color:Y,stroke:K,sw:24,rot:-3,sc:z?1:slam(t,1.4)});
    s+=globe(1660,800,110,t,z?1:pop(t,1.6));}
  return s;},
 brand:(t,t0)=>{let s=burst(t,'#B3001B','#E0102F');
  s+=appIcon(420,480,360,slam(t,t0),-4);
  s+=txt('セカオク',{x:1240,y:300,size:200,color:Y,stroke:K,sw:32,sc:pop(t,t0+0.1)});
  s+=pill('海外の相場が分かる',1240,520,58,'#fff',NV,pop(t,t0+0.8),-2);
  s+=pill('販売手数料 0円',1240,680,72,Y,P,slam(t,t0+1.6),2);return s;},
 ure:(t,t0)=>{let s=burst(t,'#E6A800',Y);
  s+=pill('ウレAI',480,230,70,K,Y,slam(t,t0),-3);
  s+=ureCard(480,580,640,t,t0,pop(t,t0+0.1));
  s+=txt('海外の相場が',{x:1370,y:420,size:100,color:'#fff',stroke:K,sw:24,sc:pop(t,t0+0.6)});
  s+=txt('すぐ分かる！',{x:1370,y:600,size:140,color:P,stroke:'#fff',sw:16,rot:-3,sc:slam(t,t0+0.9)});return s;},
 f1:(t,t0)=>{let s=burst(t,'#B3001B','#E0102F');
  s+=box({x:620,y:500,w:640,h:300,bg:'#fff',r:40,border:`12px solid ${K}`,sc:pop(t,t0)});s+=txt('英語',{x:620,y:494,size:200,color:NV,sc:pop(t,t0)});
  s+=cross(620,500,440,slam(t,t0+0.25));s+=txt('いらない！',{x:1400,y:520,size:150,color:Y,stroke:K,sw:30,rot:-4,sc:slam(t,t0+0.45)});return s;},
 f2:(t,t0)=>{let s=burst(t,'#0A2E8A','#1466E0');
  s+=phone('s05_translate',480,520,300,pop(t,t0+0.1),-3);
  s+=pill('English',200,330,44,'#fff',NV,pop(t,t0+0.6),-8);s+=pill('中文',760,640,44,'#fff',NV,pop(t,t0+0.8),8);
  s+=txt('日本語で出品',{x:1340,y:380,size:110,color:'#fff',stroke:K,sw:24,sc:slam(t,t0)});
  s+=txt('自動で翻訳！',{x:1340,y:580,size:130,color:Y,stroke:K,sw:28,rot:-3,sc:slam(t,t0+0.9)});return s;},
 f3:(t,t0)=>{let s=burst(t,'#007A3D','#00B359');
  s+=phone('s07_ship',360,520,280,pop(t,t0+0.1),-4);s+=qr(760,470,260,pop(t,t0+0.4));
  s+=txt('発送は',{x:1400,y:380,size:110,color:'#fff',stroke:K,sw:24,sc:slam(t,t0)});
  s+=txt('QRかざすだけ！',{x:1400,y:580,size:120,color:Y,stroke:K,sw:28,rot:-3,sc:slam(t,t0+0.7)});return s;},
 f4:(t,t0)=>{let s=burst(t,'#5B2BC9','#7F4DFF');
  s+=phone('s06_sales',360,520,280,pop(t,t0+0.1),-4);s+=emo('🏦',760,470,200,pop(t,t0+0.3),wob(t,6,5));
  s+=txt('売上は',{x:1400,y:380,size:110,color:'#fff',stroke:K,sw:24,sc:slam(t,t0)});
  s+=txt('日本円で口座へ！',{x:1400,y:580,size:112,color:Y,stroke:K,sw:28,rot:-3,sc:slam(t,t0+0.5)});return s;},
 zero:(t,t0)=>{let s=burst(t,'#B3001B','#FF2D55');
  const zb=VAR==='Z',z0=zb&&t<0.05,d1=zb?0:0.5,d2=zb?0.35:1.1;
  if(!zb)s+=pill(VAR==='B'?'もう一回！':'しかも！',380,230,74,Y,K,slam(t,t0),-4);
  s+=txt('売れても',{x:380,y:450,size:110,color:'#fff',stroke:K,sw:24,sc:z0?1:pop(t,t0+(zb?0:0.3))});
  s+=box({x:1180,y:540,w:1180,h:520,bg:'#fff',r:50,border:`14px solid ${K}`,rot:-3,sc:z0?1:pop(t,t0+d1)});
  s+=txt('販売手数料',{x:1180,y:400,size:110,color:NV,rot:-3,sc:z0?1:pop(t,t0+d1)});
  s+=txt('0円',{x:1180,y:610,size:300,color:P,rot:-3,sc:slam(t,t0+d2)});s+=sparks(t,t0+d2,1180,580,500,12);return s;},
 world:(t,t0)=>{let s=burst(t,'#0A2E8A','#1466E0');
  s+=globe(520,520,300,t,slam(t,t0));['🇺🇸','🇬🇧','🇫🇷','🇹🇼','🇰🇷','🇦🇺'].forEach((f,i)=>{const a=i/6*6.283+t;s+=emo(f,520+Math.cos(a)*380,520+Math.sin(a)*330,90,pop(t,t0+0.3+i*0.1));});
  s+=txt('132の',{x:1400,y:330,size:130,color:Y,stroke:K,sw:28,sc:slam(t,t0+0.4)});
  s+=txt('国と地域に届く！',{x:1400,y:540,size:116,color:'#fff',stroke:K,sw:26,rot:-3,sc:slam(t,t0+0.9)});return s;},
 safe:(t,t0)=>{let s=burst(t,'#0A2E8A','#1466E0');
  s+=emo('🛡️',300,500,300,slam(t,t0),wob(t,4,4));
  s+=pill('① 購入者が支払い',900,300,52,'#fff',NV,pop(t,t0+0.3),-2);s+=txt('▶',{x:900,y:400,size:50,color:Y,rot:90,sc:pop(t,t0+0.4)});
  s+=pill('② 支払いを確認',900,500,52,'#fff',NV,pop(t,t0+0.5),2);s+=txt('▶',{x:900,y:600,size:50,color:Y,rot:90,sc:pop(t,t0+0.6)});
  s+=pill('③ それから発送',900,700,52,Y,K,pop(t,t0+0.7),-2);
  s+=txt('安心！',{x:1550,y:500,size:170,color:Y,stroke:K,sw:30,rot:-4,sc:slam(t,t0+1.3)});return s;},
 cta:(t,t0)=>{let s=burst(t,'#E6A800',Y);
  s+=fig(260,540,600,pop(t,t0+0.3),-5);s+=ureCard(720,560,460,t,t0+0.2,pop(t,t0+0.4));
  s+=txt('まずは',{x:1450,y:260,size:96,color:K,stroke:'#fff',sw:16,sc:slam(t,t0)});
  s+=txt('持ってるグッズの',{x:1450,y:420,size:92,color:'#fff',stroke:K,sw:22,sc:pop(t,t0+0.2)});
  s+=txt('海外相場、',{x:1450,y:580,size:120,color:P,stroke:'#fff',sw:16,rot:-3,sc:slam(t,t0+0.8)});
  s+=txt('見てみて！',{x:1450,y:740,size:120,color:P,stroke:'#fff',sw:16,rot:-3,sc:slam(t,t0+1.1)});return s;},
 what6:(t)=>{const z=t<0.05;let s=burst(t,'#B3001B','#E0102F');
  s+=fig(300,530,640,z?1:pop(t,0),-5);
  s+=txt('個人でも',{x:1250,y:230,size:150,color:'#fff',stroke:K,sw:30,rot:-3,sc:z?1:slam(t,0)});
  s+=txt('アニメグッズを',{x:1250,y:410,size:96,color:'#fff',stroke:K,sw:22,sc:z?1:pop(t,0.45)});
  s+=txt('海外に出品できる',{x:1250,y:580,size:126,color:Y,stroke:K,sw:28,rot:-3,sc:slam(t,0.9)});s+=sparks(t,0.9,1250,580,520);
  s+=pill('アプリ！',1250,770,76,'#fff',P,pop(t,1.7),2);
  s+=globe(1720,800,95,t,pop(t,1.2));return s;},
 end:(t,t0)=>{let s=burst(t,'#B3001B','#E0102F')+confetti(t,t0,70);
  s+=appIcon(500,480,380,slam(t,t0),-4);
  s+=txt('セカオク',{x:1260,y:400,size:200,color:Y,stroke:K,sw:32,sc:pop(t,t0+0.1)});
  s+=box({x:1260,y:610,w:900,h:100,bg:'#fff',r:50,sc:pop(t,t0+0.35)});
  s+=txt('日本のアニメグッズを、海外のファンへ',{x:1260,y:608,size:48,color:NV,sc:pop(t,t0+0.35)});return s;}};
"""
BUMP=r"""
const SUBY=940,SUBW=1500,SUBMAX=56,SUBBW=1760,BIGX=1450,BIGY=640,BIGS=120;
const SC=[[0,3.2,'what6'],[3.2,6.0,'end']];
const SUB=[[0,3.2,'個人でも、アニメグッズを海外に出品できるアプリ！'],[3.2,6.0,'セカオク！']];
const NOTES=[];
"""
def write(name,w,h,body,var,sc=None,sub=None,notes=None):
    pre=''
    if sc is not None: pre=f"const SC={json.dumps(sc)};\nconst SUB={json.dumps(sub,ensure_ascii=False)};\nconst NOTES={json.dumps(notes,ensure_ascii=False)};\n"
    s=(HEAD+pre+body+TAIL).replace('__W__',str(w)).replace('__H__',str(h)).replace('__NAME__',name).replace('__VAR__',var)
    open(OUT+name+'.html','w').write(s)
W='/home/claude/work/ad2/'
for kind,(w,h,body) in {'v':(1080,1920,V),'h':(1920,1080,HZ)}.items():
    for var in 'ABC':
        T,sub,notes,lines=build(kind,var)
        nm=f"ad2_{'vertical' if kind=='v' else 'horizontal'}_{var}"
        write(nm,w,h,body,var,T['sc'],sub,notes)
        json.dump({'end':T['dur'],'lines':lines},open(W+f'lines_{kind}{var}.json','w'),ensure_ascii=False,indent=1)
# bumper reuses horizontal FN (zero/end) with its own SC
bump_body=BUMP+HZ.split('const SUBY')[1].split('\n',1)[1]
write('ad2_bumper_6s_kojin',1920,1080,bump_body,'Z')
json.dump({'end':6.0,'lines':[{'id':'bk','start':0.05,'read':'個人でも、アニメグッズを海外に出品できるアプリ！','min_speed':1.0},{'id':'end','start':3.3,'read':'セカオク！','min_speed':1.0}]},open(W+'lines_b.json','w'),ensure_ascii=False,indent=1)
print('ok')
