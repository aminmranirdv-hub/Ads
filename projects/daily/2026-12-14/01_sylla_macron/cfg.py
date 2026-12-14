import json
S=open('subs.srt').read().strip().split('\n\n')
fr={}
for b in S:
    l=b.split('\n'); fr[int(l[0])]=' '.join(l[2:])
en={2:"5 years since I've been on stage,",3:"5 years is too long,",4:"oh no, 5 years is long,",5:"5 years is a presidential term.",
6:"We haven't seen each other for 1 Macron,",7:"and if you look closely, 1 Macron is longer",8:"than 5 years, you see the joke or not?",
9:"Don't you feel like he's been there",10:"for over 20 years, this guy,",11:"he doesn't want to leave power?",
12:"I mean he's there, playing Polly",13:"Pocket, you see the joke?",14:"No, you're Prime Minister.",15:"No, I don't like it, now it's you.",
16:"No, I don't like it, don't you want to try?",17:"",18:"That's it Manu, let go of the controller,",19:"let go of the controller",20:"! Oh no!",
21:"Don't worry, we'll talk about Macron.",22:"",23:"Normally, after this show, I have two",24:"tax audits.",25:"Don't worry,",26:"it'll be fine."}
cues={str(n):[fr[n],en[n]] for n in en}
cues["16"]=["Non, j'aime pas, tu veux pas essayer, toi ?",en[16]];cues["17"]=["",""]
cues["21"]=["Vous inquiétez pas, on va en parler de Macron.",en[21]];cues["22"]=["",""]
json.dump({"trans_lang":"en","ranges":[[2,20],[21,26]],"end_pad":1.2,"hook":"5 ans, c'est un quinquennat 😂","highlight_words":["Macron","quinquennat","manette"],"cues":cues,"effects":[{"type":"zoom","word":"manette","nth":1,"offset":-0.4,"dur":2.0,"scale":1.12}]},open("config.json","w"),ensure_ascii=False,indent=1)
