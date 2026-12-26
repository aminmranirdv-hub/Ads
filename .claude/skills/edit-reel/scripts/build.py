"""build.py <workdir> [--until SEC] : edit.json -> final.mp4, cover.jpg, check.jpg"""
import argparse,glob,json,os,re,subprocess as sp,wave,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));A=argparse.ArgumentParser();A.add_argument('w');A.add_argument('--until',type=float);A=A.parse_args()
os.chdir(A.w);E=json.load(open('edit.json'));SP=E.get('speed',1.06);FF=['ffmpeg','-v','error','-y'];run=lambda c:sp.run(c,check=True)
D=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','src.mp4']));END=min(D-.05,A.until or E.get('end',D))
# --- what to keep
o=sp.run(['ffmpeg','-hide_banner','-i','a.wav','-af','silencedetect=n=-33dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
rm=sorted([tuple(c) for c in E.get('cuts',[])]+[(float(a)+.09,float(b)-.09) for a,b in zip(re.findall(r'silence_start: ([\d.]+)',o),re.findall(r'silence_end: ([\d.]+)',o))])
K=[];p=0
for a,b in rm+[(END,END)]:
    a=min(a,END)
    if a-p>.12:K.append((round(p*30)/30,round(a*30)/30))
    p=max(p,b)
m=lambda t:sum(max(0,min(t,b)-a) for a,b in K)/SP
F=[round(m(b)*30) for a,b in K];N=F[-1];TOT=N/30
caps=[dict(a=m(a),b=m(b),text=t) for a,b,t in E['captions'] if m(b)-m(a)>.1]
vis=[dict(v,a=m(v['a']),b=m(v['b'])) for v in sorted(E.get('visuals',[]),key=lambda v:v['a']) if m(v['b'])-m(v['a'])>.1]
for x,y in zip(vis,vis[1:]):
    if y['a']<x['b']-.02:print(f"WARNING visuals overlap at {y['a']:.1f}s (final time)")
json.dump(dict(frames=N,captions=caps,visuals=vis,dir=E.get('dir','rtl')),open('plan.json','w'),ensure_ascii=False)
# --- cut footage, straight from the source
os.makedirs('seg',exist_ok=True);[os.remove(f) for f in glob.glob('seg/*')]
def seg(i):
    a,b=K[i];z=1.07 if i%2 else 1;w,h=int(1080*z)//2*2,int(1920*z)//2*2
    run(FF+['-ss',str(a),'-t',str(b-a+.4),'-i','src.mp4','-an','-vf',f'setpts=(PTS-STARTPTS)/{SP},fps=30,scale={w}:{h}:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.35,eq=contrast=1.04:saturation=1.06,format=yuv420p','-frames:v',str(F[i]-(F[i-1] if i else 0)),'-c:v','libx264','-preset','ultrafast','-crf','15',f'seg/{i:03d}.mp4'])
def footage():
    with T(3) as t:list(t.map(seg,range(len(K))))
    open('seg/l.txt','w').write(''.join(f"file '{i:03d}.mp4'\n" for i in range(len(K))));run(FF+['-f','concat','-safe','0','-i','seg/l.txt','-c','copy','base.mp4'])
# --- voice and original music
def audio():
    sr=48000;run(FF+['-i','src.mp4','-vn','-ac','1','-ar',str(sr),'a48.wav']);a=np.frombuffer(wave.open('a48.wav').readframes(10**9),np.int16)/32768;f=int(.008*sr);out=[];r=np.linspace(0,1,f)
    for x,y in K:s=a[round(x*sr):round(y*sr)].copy();s[:f]*=r;s[-f:]*=r[::-1];out.append(s)
    def W(n,x):
        w=wave.open(n,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
    W('v.wav',np.concatenate(out));t=np.arange(int(sr*TOT))/sr;o=np.zeros_like(t);Q=lambda n:440*2**((n-69)/12);C=[[57,60,64,67],[53,57,60,64],[48,55,60,64],[55,59,62,67]]
    for k in range(int(TOT/2.5)+1):
        ch=C[k%4];s=k*2.5;i0=int(s*sr);i1=min(len(t),int((s+3)*sr));q=t[i0:i1]-s
        if not len(q):break
        e=np.clip(q/.5,0,1)*np.clip((2.95-q)/.5,0,1);b=.11*e*np.sin(2*np.pi*Q(ch[0]-12)*q)
        for n in ch:
            for d in(-.4,.4):b+=.05*e*np.sin(2*np.pi*(Q(n)+d)*q)
        for j in range(8):z=q-j*.3125;g=(z>=0)*np.exp(-np.clip(z,0,9)*5);n=ch[[0,2,1,3,2,3,1,2][j]]+12;b+=.1*g*(np.sin(2*np.pi*Q(n)*q)+.3*np.sin(4*np.pi*Q(n)*q))
        o[i0:i1]+=b
    o*=np.clip(t/.5,0,1)*np.clip((TOT-t)/2,0,1);W('m.wav',o/abs(o).max()*.7)
    run(FF+['-i','v.wav','-i','m.wav','-filter_complex',f"[0]atempo={SP},highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-15:TP=-2:LRA=9,aresample=48000,asplit[v][k];[1]volume={E.get('music_db',-21)}dB[n];[n][k]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=300[m];[v][m]amix=2:normalize=0,alimiter=limit=0.7:level=false[o]",'-map','[o]','mix.wav'])
def overlay():
    run(['node',H+'/overlay.js','.'])
    # frames without transparency are dropped by ffmpeg when mixed with transparent ones
    for f in glob.glob('fr/*.png'):
        i=Image.open(f)
        if i.mode!='RGBA':i.convert('RGBA').save(f,compress_level=1)
with T(3) as t:[x.result() for x in [t.submit(footage),t.submit(audio),t.submit(overlay)]]
# --- assemble
k=Image.new('L',(960,960));ImageDraw.Draw(k).ellipse((0,0,959,959),fill=255);k.resize((240,240)).save('mask.png');k=Image.new('RGBA',(1024,1024));ImageDraw.Draw(k).ellipse((0,0,1023,1023),fill='white');k.resize((256,256)).save('ring.png')
L=[v for v in vis if v['type']=='label'];S='+'.join(f"between(t,{v['a']:.3f},{v['b']-.01:.3f})" for v in vis if v['type']=='scene') or '0'
c=FF+['-i','base.mp4','-framerate','30','-i','sq/%05d.png','-loop','1','-r','30','-i','mask.png','-loop','1','-r','30','-i','ring.png']
for v in L:c+=['-ss',str(v.get('clip_start',1)),'-t',f"{v['b']-v['a']+.2:.3f}",'-i',v['clip']]
x,y,s=E.get('face',[100,260,880]);g=f"[0]split[a][b];[b]crop={s}:{s}:{x}:{y},scale=240:240,format=rgba[f];[2]format=gray[mk];[f][mk]alphamerge[bub];[1]format=rgba[ov];";p='a'
for i,v in enumerate(L):g+=f"[{4+i}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setpts=PTS-STARTPTS+{v['a']:.3f}/TB[r{i}];[{p}][r{i}]overlay=enable='between(t,{v['a']:.3f},{v['b']-.01:.3f})':eof_action=pass[x{i}];";p=f'x{i}'
g+=f"[{p}][ov]overlay=eof_action=repeat[y];[y][3]overlay=52:212:enable='{S}'[z];[z][bub]overlay=60:220:enable='{S}',format=yuv420p[o]"
run(c+['-i','mix.wav','-filter_complex',g,'-map','[o]','-map',f'{4+len(L)}:a','-t',f'{TOT:.3f}','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','8M','-bufsize','16M','-c:a','aac','-b:a','192k','-movflags','+faststart','final.mp4'])
# --- checks
[os.remove(f) for f in glob.glob('q*.png')];ts=[(v['a']+v['b'])/2 for v in vis] or [TOT/2]
with T(4) as t:list(t.map(lambda z:run(FF+['-ss',f'{z[1]:.2f}','-i','final.mp4','-frames:v','1','-vf','scale=216:-2',f'q{z[0]:03d}.png']),enumerate(ts)))
run(FF+['-framerate','1','-i','q%03d.png','-vf',f'tile=8x{-(-len(ts)//8)}','-frames:v','1','check.jpg']);run(FF+['-ss',str(min(1.5,TOT/2)),'-i','final.mp4','-frames:v','1','-q:v','2','cover.jpg'])
l=sp.run(['ffmpeg','-hide_banner','-nostats','-i','final.mp4','-vn','-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
print(f"final.mp4 {TOT:.1f}s (source {END:.1f}s), {os.path.getsize('final.mp4')/1e6:.0f} MB, loudness{re.findall(r' I: +(.*)',l)[-1:]}, peak{re.findall(r'Peak: +(.*)',l)[-1:]}")
if TOT>180:print('WARNING over 3:00')
print('visuals (final time):',' '.join(f"{int(v['a']//60)}:{v['a']%60:04.1f}={v.get('title') or v.get('text')}" for v in vis).replace('\n',' '))
