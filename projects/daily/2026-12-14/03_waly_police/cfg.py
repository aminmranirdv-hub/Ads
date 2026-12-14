import json
S=open('subs.srt').read().strip().split('\n\n')
fr={}
for b in S:
    l=b.split('\n'); fr[int(l[0])]=' '.join(l[2:])
enA={59:"And sometimes they accept them at 5 out of",60:"20",61:"depending on the needs of the service.",62:"Who needs this service?",
63:"First, what adult gets 5 out of 20 on the",64:"police exam? You should see the police exam,",65:"it's coloring books.",66:"It's numbered dots to connect",67:"in order.",68:"At the end, it makes a whale.",
69:"So basically you got 5 out of",70:"20 on the game on the back of the",71:"cereal box. That says a lot about who you are.",72:"A bakery diploma, you get 5 out of 20.",
73:"You don't get the bakery diploma.",74:"It means you're not allowed to",75:"make bread.",76:"They consider you're not capable",77:"of handling flour.",
78:"But a cop with 5 out of 20 is capable",79:"of handling a loaded weapon, go on,",80:"out you go, interact with random people,",81:"we'll see what happens."}
fixA={61:"selon les besoins du service.",62:"Qui a besoin de ce service ?",70:"20 au jeu qui est derrière la boîte de",76:"On considère que tu n'es pas en capacité",77:"de manipuler de la farine.",78:"Par contre un flic à 5 sur 20 est en capacité",79:"de manipuler une arme chargée. Allez, va",80:"dehors, interagis avec des gens au",81:"hasard. On verra bien ce qu'il se passe."}
cues={}
for n,e in enA.items(): cues[str(n)]=[fixA.get(n,fr[n]),e]
json.dump({"trans_lang":"en","ranges":[[59,81]],"end_pad":1.2,"hook":"Flic à 5 sur 20 😂","highlight_words":["baleine","boulangerie","Kellogg"],"cues":cues,"effects":[]},open("config.json","w"),ensure_ascii=False,indent=1)
