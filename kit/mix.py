"""ナレーションを動画に混ぜる。
  python3 mix.py lines.json clips_dir video.mp4 bgm.wav out.mp4
lines.json = {"end":終了秒, "lines":[{"id":"01","start":秒,"read":"読み","overlap":0.3,"min_speed":1.0},...]}、clips_dir/<id>.wav が各行の音声。"""
import json, sys, os, subprocess
LJ, clips, VIDEO, BGM, out = sys.argv[1:6]
J=json.load(open(LJ,encoding='utf-8')); L=J['lines']; END=J['end']
os.makedirs(os.path.join(clips,'trim'),exist_ok=True)
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode().strip())
T=[]
for ln in L:
    src=os.path.join(clips,ln['id']+'.wav'); dst=os.path.join(clips,'trim',ln['id']+'.wav')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af','aformat=sample_rates=44100:channel_layouts=mono,silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse',dst],check=True)
    T.append(dur(dst))
VS={}; HARD={}
starts=[];speeds=[];prev_end=0;rep=[]
for i,ln in enumerate(L):
    want=VS.get(ln['id'],ln['start']); st=max(want,prev_end+0.04)
    nxt=VS.get(L[i+1]['id'],L[i+1]['start'])+ln.get('overlap',0.3) if i+1<len(L) else END
    nxt=HARD.get(ln['id'],nxt)
    avail=max(0.3,nxt-st); sp=min(1.5,max(1.0,T[i]/avail)); sp=max(sp,ln.get('min_speed',1.0)); d=T[i]/sp
    starts.append(st);speeds.append(sp);prev_end=st+d
    rep.append(f"{ln['id']} {T[i]:.2f}s x{sp:.2f} 開始{st:.2f} 終了{st+d:.2f}"+(" ※はみ出し" if d>avail+0.01 else ""))
inputs=['-i',VIDEO,'-i',BGM]; parts=[]; labels=[]
for i,ln in enumerate(L):
    k=i+2; inputs+=['-i',os.path.join(clips,'trim',ln['id']+'.wav')]
    t=f"atempo={speeds[i]:.3f}," if speeds[i]>1.001 else ""
    ms=int(starts[i]*1000)
    parts.append(f"[{k}:a]{t}afade=t=in:d=0.01,adelay={ms}|{ms},apad=whole_dur=90[v{k}]"); labels.append(f"[v{k}]")
fc=";".join(parts)+f";{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,highpass=f=90,acompressor=threshold=0.15:ratio=3:attack=5:release=80,volume=2.2,asplit=2[vo][sc];"
fc+="[1:a]aformat=sample_rates=44100:channel_layouts=mono,volume=0.75[bg];[bg][sc]sidechaincompress=threshold=0.02:ratio=10:attack=5:release=220[duck];"
fc+="[duck][vo]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.93,atrim=0:90[aout]"
tmp=out.replace('.mp4','.tmp.mp4')
subprocess.run(['ffmpeg','-y','-loglevel','error',*inputs,'-filter_complex',fc,'-map','0:v','-map','[aout]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',tmp],check=True)
os.rename(tmp,out); print("\n".join(rep))
