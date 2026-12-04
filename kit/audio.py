"""BGMと効果音を合成する。python3 audio.py timeline.json out.wav（例: examples/timeline_short_34s.json）"""
import numpy as np, wave
import json,sys
TL=json.load(open(sys.argv[1])); OUT=sys.argv[2]
SR=44100; N=int(SR*(TL['dur']+1)); out=np.zeros(N)
rng=np.random.default_rng(7)
def add(t0,x,g=1.0):
    i=int(t0*SR); 
    if i>=N: return
    x=x[:N-i]; out[i:i+len(x)]+=x*g
def env(n,a=0.002,d=8): t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-d*t)
def tone(f,dur,d=8,shape='sin'):
    n=int(dur*SR); t=np.arange(n)/SR; ph=2*np.pi*f*t
    w=np.sin(ph) if shape=='sin' else np.sign(np.sin(ph))*0.5 if shape=='sq' else (2*((f*t)%1)-1)*0.5
    return w*env(n,d=d)
def kick(): n=int(0.22*SR); t=np.arange(n)/SR; f=45+110*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)
def hat(): n=int(0.05*SR); x=rng.standard_normal(n); x=np.diff(x,prepend=0); return x*np.exp(-np.arange(n)/SR*90)*0.5
def clap(): n=int(0.14*SR); x=rng.standard_normal(n); x=np.diff(x,prepend=0); return x*np.exp(-np.arange(n)/SR*28)*0.6
def boom(): n=int(0.6*SR); t=np.arange(n)/SR; f=40+160*np.exp(-t*12); return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*6)+rng.standard_normal(n)*np.exp(-t*25)*0.5)
def whoosh(d=0.25): n=int(d*SR); x=rng.standard_normal(n); k=np.ones(40)/40; x=np.convolve(x,k,'same')*6; e=np.sin(np.pi*np.arange(n)/n)**2; return x*e*0.5
def ding(f=1568): return tone(f,0.35,d=10)*0.6+tone(f*1.5,0.35,d=12)*0.4
def buzz(d=0.5): n=int(d*SR); t=np.arange(n)/SR; return (np.sign(np.sin(2*np.pi*98*t))*0.5+np.sign(np.sin(2*np.pi*104*t))*0.5)*np.minimum(1,(d-t)*20)*0.6
def blip(f=880): return tone(f,0.09,d=30,shape='sq')

def riser(d=1.2):
    n=int(d*SR); t=np.arange(n)/SR; f=200*2**(t/d*2.5); return np.sin(2*np.pi*np.cumsum(f)/SR)*(t/d)**2
def fanfare(t0,g=0.33):
    for i,f in enumerate((523,659,784,1046,1318,1568)): add(t0+i*0.05,tone(f,0.7,d=4,shape='saw'),g)
def fail(t0): add(t0,buzz(0.35),0.8); add(t0,boom(),0.9)
inr=lambda t,key: any(a<=t<b for a,b in TL.get(key,[]))
B=TL.get('beat',0.3); DUR=TL['dur']
roots=[55.0,55.0,43.65,49.0]
for b in range(int(DUR/B)):
    t=b*B
    if inr(t,'quiet'): continue
    dark=inr(t,'dark'); hot=inr(t,'hot')
    add(t,kick(),0.7 if dark else 0.9); add(t+B/2,hat(),0.35)
    if hot: add(t+B/4,hat(),0.18); add(t+3*B/4,hat(),0.18)
    if b%2==1: add(t,clap(),0.25 if dark else 0.45)
    r=roots[(b//4)%4]*(0.75 if dark else 1)
    for k in range(2): add(t+k*B/2,tone(r*2,B/2,d=6,shape='saw'),0.32); add(t+k*B/2,tone(r,B/2,d=5),0.4)
    if hot:
        arp=[4,4*1.189,4*1.498,8,4*1.498,4*1.189,8,8*1.189]
        for k in range(4): add(t+k*B/4,tone(r*arp[(b*4+k)%8],B/4,d=18,shape='sq'),0.14)
for c in TL.get('cuts',[]): add(c-0.1,whoosh(0.2),0.45)
for h in TL.get('hits',[]):
    t,k,g=h['t'],h['k'],h.get('g',None)
    if k=='boom': add(t,boom(),g or 1.0)
    elif k=='fanfare': add(t,boom(),1.0); fanfare(t,g or 0.33)
    elif k=='fail': fail(t)
    elif k=='ding': add(t,ding(h.get('f',1568)),g or 0.6)
    elif k=='blip': add(t,blip(h.get('f',900)),g or 0.5)
    elif k=='buzz': add(t,buzz(h.get('d',0.3)),g or 0.7)
    elif k=='whoosh': add(t,whoosh(h.get('d',0.4)),g or 0.6)
    elif k=='riser': add(t,riser(h.get('d',1.2)),g or 0.22)
out=out[:int(DUR*SR)]; out=np.tanh(out*0.75)*0.89
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
print('ok',OUT)
