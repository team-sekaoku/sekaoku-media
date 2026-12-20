"""HTMLの動画ページを1080x1920/30fpsのmp4にする（環境変数 VW=1920 VH=1080 で横動画）。
  python3 render.py PAGE.html DURATION OUT.mp4          # 2並列で書き出して結合
  python3 render.py PAGE.html stills OUTDIR t1 t2 ...    # 確認用の静止画
PAGEは seek(t) 関数を持つこと（engine/base_*.html 参照）。"""
import sys, subprocess, os, math
from multiprocessing import Process
from playwright.sync_api import sync_playwright
FPS=30
VW=int(os.environ.get('VW',1080)); VH=int(os.environ.get('VH',1920))  # 横動画は VW=1920 VH=1080
def ctx(p,url):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--font-render-hinting=none'])
    pg=b.new_page(viewport={'width':VW,'height':VH}); pg.goto(url); pg.wait_for_timeout(400); return b,pg
def seg(url,a,b_,out):
    tmp=out.replace('.mp4','.tmp.mp4')
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b,pg=ctx(p,url)
        for f in range(round(a*FPS),round(b_*FPS)):
            pg.evaluate(f'seek({f/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        b.close()
    ff.stdin.close()
    if ff.wait()!=0: sys.exit(1)
    os.rename(tmp,out)
if __name__=='__main__':
    page=os.path.abspath(sys.argv[1]); url='file://'+page
    if sys.argv[2]=='stills':
        od=sys.argv[3]; os.makedirs(od,exist_ok=True)
        with sync_playwright() as p:
            b,pg=ctx(p,url)
            for t in sys.argv[4:]:
                pg.evaluate(f'seek({float(t)})'); pg.screenshot(path=f'{od}/f_{float(t):05.2f}.jpg',type='jpeg',quality=80)
            b.close()
        sys.exit(0)
    dur=float(sys.argv[2]); out=os.path.abspath(sys.argv[3]); d=os.path.dirname(out)
    n=max(1,min(4,os.cpu_count() or 2)); step=math.ceil(dur/n*30)/30
    parts=[]; procs=[]
    for i in range(n):
        a=i*step; b_=min(dur,(i+1)*step)
        if a>=dur: break
        f=os.path.join(d,f'_seg{i}.mp4'); parts.append(f)
        pr=Process(target=seg,args=(url,a,b_,f)); pr.start(); procs.append(pr)
    for pr in procs: pr.join()
    if any(pr.exitcode for pr in procs): sys.exit(1)
    lst=os.path.join(d,'_list.txt'); open(lst,'w').write(''.join(f"file '{f}'\n" for f in parts))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy',out],check=True)
    for f in parts+[lst]: os.remove(f)
    print('ok',out)
