import json
S=open('subs.srt').read().strip().split('\n\n')
fr={}
for b in S:
    l=b.split('\n'); fr[int(l[0])]=' '.join(l[2:])
en={12:"Anyway, I've never been lucky",13:"with girls, since my school days,",14:"at school I've never been lucky",15:"with girls. One of my best",16:"school memories is a subject:",17:"tech class.",
18:"For the old-timers, we made",19:"light-up keychains.",20:"Soldering.",21:"I don't know why we did that.",22:"We were kids, damn, why did we",23:"do that? Sometimes I'd ask my tech",24:"teacher: sir,",25:"why are we doing all this?",26:"He'd say: Malik, please,",27:"respect me!",
33:"For me, tech class was invented",34:"just to calm the bad students down,",35:"because remember when the real class,",36:"math for example,",37:"starts going in all directions,",38:"the math teacher always had the same line,",39:"he'd put on his serious face,",40:"face us and say:",41:"okay kids, calm down, okay?",42:"That's enough kids, I've had enough,",43:"but stop!",44:"Stop! After this you have Tech,",45:"you'll do what you want in Tech!",46:"You'd need an hour of petanque",47:"if you want us to do what we want!",
130:"And then you had the other teachers.",131:"The teachers who handed back tests",132:"from the best grade to the worst.",133:"And there, it just kept going.",134:"Michael 20, congratulations, Michael bravo,",135:"nothing to add as usual.",136:"Anais 19, very very good Anais.",137:"Aurelien 17, Aurelien.",138:"But you usually do better?",139:"How far are we going, Aurelien?",140:"16 and a half? And the other one was crying"}
cues={str(n):[fr[n],en[n]] for n in en}
json.dump({"trans_lang":"en","ranges":[[12,27],[33,47],[130,140]],"end_pad":1.2,"hook":"Au collège, la techno 😂","highlight_words":["techno","soudure","Aurélien"],"cues":cues,"effects":[]},open("config.json","w"),ensure_ascii=False,indent=1)
