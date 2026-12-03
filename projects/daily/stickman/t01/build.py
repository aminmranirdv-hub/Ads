import subprocess
T=[(0,3.2),(3.2,6.3),(6.3,10.2),(10.2,15.1)]
S=[("Mon patron m'a dit : « Il faut être plus productif. »","My boss told me: \"You need to be more productive.\"",0,3.2),
("Alors j'ai installé une appli de productivité.","So I installed a productivity app.",3.2,6.3),
("Depuis, je passe 8 heures par jour à la configurer.","Since then, I spend 8 hours a day setting it up.",6.3,10.2),
("Je suis très productif.","I'm very productive.",10.2,12.2),
("Je n'ai juste rien produit.","I just haven't produced anything.",12.2,15.1)]
def t(x):h=int(x//3600);m=int(x%3600//60);return f"{h}:{m:02d}:{x%60:05.2f}"
a="[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: FR,DejaVu Sans,58,&H00000000,&H00FFFFFF,&H00000000,1,4,0,2,60,60,300\nStyle: EN,DejaVu Sans,46,&H00B06A00,&H00FFFFFF,&H00000000,1,3,0,2,60,60,150\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"
import textwrap
for fr,en,s,e in S:
  a+=f"Dialogue: 0,{t(s)},{t(e)},FR,,0,0,0,,{(chr(92)+'N').join(textwrap.wrap(fr,26))}\n"
  a+=f"Dialogue: 0,{t(s)},{t(e)},EN,,0,0,0,,{(chr(92)+'N').join(textwrap.wrap(en,34))}\n"
open('subs.ass','w').write(a)
inputs=[];fc=[]
for i,(s,e) in enumerate(T):
  d=e-s+(0.0 if i<3 else 0.0)
  inputs+=['-framerate','30','-loop','1','-t',f'{d:.2f}','-i',f's{i+1}.png']
  fc.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0006,1.08)':d=1:s=1080x1920:fps=30,format=yuv420p[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(4))+"concat=n=4:v=1:a=0[vc]")
fc.append("[vc]drawtext=text='@the_punchlinelab':fontcolor=black@0.6:fontsize=40:x=(w-text_w)/2:y=70,ass=subs.ass[vo]")
subprocess.run(['ffmpeg','-loglevel','error','-y']+inputs+['-i','voice.mp3','-filter_complex',";".join(fc),'-map','[vo]','-map','4:a','-c:v','libx264','-pix_fmt','yuv420p','-r','30','-af','apad=pad_dur=1.2','-c:a','aac','-b:a','160k','-t','15.1','out.mp4'],check=True)
