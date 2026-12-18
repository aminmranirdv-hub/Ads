import json
S=open('subs.srt').read().strip().split('\n\n')
fr={}
for b in S:
    l=b.split('\n'); fr[int(l[0])]=' '.join(l[2:])
fr[186]="C'est très simple,";fr[187]="Fred.";fr[190]="";fr[183]="Alors,"
en={167:"By the way, end of middle school,",168:"start of high school, I discovered",169:"my favorite show, C'est pas sorcier.",170:"I'm a huge fan of C'est pas sorcier,",171:"it's magnificent.",172:"It's two guys: one is always",173:"in a truck, Jamy,",174:"and another who goes into",175:"super dangerous places, Fred.",
176:"And the guy in the dangerous places",177:"cuts in during the show, like:",178:"but Jamy, why is it hot",179:"at the top of a volcano?",180:"",181:"You look at the screen, it goes off,",182:"he turns around and does this...",183:"So,",184:"why is it hot at the top of a volcano?",185:"It's very simple.",186:"It's very simple,",187:"Fred.",188:"Why is it hot at the top of a volcano?",189:"It's due to magma going through a recession",190:"",191:"France 3 special effects, 50 euros",192:"budget, a truck, a stool, go!"}
cues={str(n):[fr[n],en[n]] for n in en}
json.dump({"trans_lang":"en","ranges":[[167,192]],"end_pad":1.2,"hook":"Le truc dans C'est pas sorcier 😂","highlight_words":["Jamy","Fred","volcan"],"cues":cues,"effects":[]},open("config.json","w"),ensure_ascii=False,indent=1)
