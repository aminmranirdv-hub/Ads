import json
c={
39:["Covid-19, vous vous rappelez ce","Covid-19, you remember that"],40:["truc qui nous est tombé dessus ?","thing that fell on us?"],41:["Et rappelez-vous, quand on en a","And remember, when we"],42:["entendu parler pour la première fois,","first heard about it,"],43:["on s'en foutait un peu.","we didn't care much."],
57:["Les gens sont devenus complètement","People went completely"],58:["fous pendant cette crise du Covid.","crazy during the Covid crisis."],59:["Il y a eu des émeutes de PQ :","There were toilet paper riots:"],60:["« Chéri, on va mourir !","\"Darling, we're going to die!\""],61:["— Oui, mais on aura le cul propre. »","\"Yes, but we'll have a clean bum.\""],62:["C'est des malades !","They're sick!"],
65:["Alors nous, on s'en foutait.","So we didn't care."],66:["Nous, on s'en foutait.","We didn't care."],67:["Sauf que l'autre, qu'est-ce qu'il a dit ?","Except the other guy, what did he say?"],68:["Il a dit...","He said..."],69:["« Nous sommes en guerre. »","\"We are at war.\""],
70:["Quand il a dit « Nous sommes en","When he said \"We are at"],71:["guerre », moi, il m'a tué.","war\", it killed me."],72:["Il nous a laissés sur place.","He left us frozen."],73:["Moi, j'étais tout seul à la maison :","I was home alone:"],74:["« Attends, attends, attends !","\"Wait, wait, wait!"],75:["J'ai un Thermomix, au pire, je peux...","I have a Thermomix, at worst, I can..."],
76:["J'ai le temps d'aller chez Jiffy ? »","Do I have time to go to Jiffy?\""],78:["« OK Manu, OK, on est","\"OK Manu, OK, we're"],79:["en guerre, mais c'est qui qu'on","at war, but who are we"],80:["combat ? C'est qui l'ennemi ? »","fighting? Who's the enemy?\""],81:["Un virus invisible.","An invisible virus."],82:["Une bactérie mondiale,","A global bug,"],83:["venue semer la panique.","come to spread panic."],
}
cfg={"trans_lang":"en","ranges":[[39,43],[57,62],[65,76],[78,83]],"end_pad":1.2,
"hook":"Ahmed Sylla : « Nous sommes en guerre » 😂","highlight_words":["guerre","Covid","Macron"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"guerre","nth":1,"offset":-0.4,"dur":2.0,"scale":1.1},{"type":"zoom","word":"Thermomix","nth":1,"offset":-0.4,"dur":2.0,"scale":1.12}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
