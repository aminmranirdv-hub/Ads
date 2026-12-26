"""transcribe.py <workdir> --part 0|1   or   --range A-B [--lang fr]"""
import argparse,re,subprocess,wave,numpy as np
from faster_whisper import WhisperModel
p=argparse.ArgumentParser();p.add_argument('w');p.add_argument('--part',type=int);p.add_argument('--range');p.add_argument('--lang',default='ar');p.add_argument('--model',default='large-v3-turbo');A=p.parse_args()
a=np.frombuffer(wave.open(A.w+'/a.wav').readframes(10**9),np.int16).astype('float32')/32768;D=len(a)/16000
if A.range:R=[tuple(map(float,A.range.split('-')))]
else:
    # pieces of 10-22 s, split in the middle of a pause
    o=subprocess.run(['ffmpeg','-hide_banner','-i',A.w+'/a.wav','-af','silencedetect=n=-33dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
    m=[(float(x)+float(y))/2 for x,y in zip(re.findall(r'silence_start: ([\d.]+)',o),re.findall(r'silence_end: ([\d.]+)',o))]
    c=[0]
    while D-c[-1]>22:
        k=[x for x in m if c[-1]+10<x<c[-1]+22];c.append(k[-1] if k else c[-1]+20)
    c.append(D);R=list(zip(c,c[1:]))
    if A.part is not None:h=(len(R)+1)//2;R=R[:h] if A.part==0 else R[h:]
M=WhisperModel(A.model,device='cpu',compute_type='int8',cpu_threads=2);out=[]
for s,e in R:
    for x in M.transcribe(a[int(s*16000):int(e*16000)],language=A.lang,beam_size=3,word_timestamps=True,condition_on_previous_text=False)[0]:
        out.append(f'{x.start+s:.1f} - {min(x.end+s,e):.1f}  {x.text.strip()}')
if A.part is None:print('\n'.join(out))
else:open(f'{A.w}/t{A.part}.txt','w').write('\n'.join(out)+'\n')
