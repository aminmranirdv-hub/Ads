import json
T=["We have the youngest president we've ever had.","We've never had a president this young.","","Never. I mean, when you see Joe","Biden in the United States...","No, no, honestly, we're fine, we've","got time to organize the funeral.","","No, he's...","Joe Biden is beyond old.","He's past the old stage.","He's more...","He's liquid.","It's not Joe Biden anymore, it's Joe Badoit.","He's beyond old.","He looks like an iPhone at 1% battery.","He gets a notification, he swoons, it's over.","Even the Reaper, you know the Reaper,","she's the art director of death,","she's the one who says you're dead,","you're not, we'll see later.","Even she can't take Joe Biden anymore,","when she shows up to take Joe,","she's had enough.","\"Come on Joe, let's go,","I have to pick up Drucker.\""]
FR=["On a le président le plus jeune qu'on ait","jamais eu. On n'a jamais eu un président","aussi jeune.","Jamais. Je veux dire, quand tu vois Joe","Biden aux Etats-Unis...","Non, non, nous, franchement, ça va, on est","là, tu vois. On a le temps de l'organiser","les obsèques.","Non, il est...","Joe Biden, il est au-delà de vieux.","Il a dépassé le stade de vieux.","Il est plus...","Il est liquide.","C'est plus Joe Biden, c'est Joe Badoit.","Il est au-delà de vieux.","On dirait un iPhone avec 1 % de batterie.","Il reçoit une notif, il clame, c'est fini.","Même comme elle s'appelle la faucheuse,","vous connaissez la faucheuse, c'est la","directrice artistique de la mort, c'est","elle qui dit toi t'es mort, toi t'es pas","mort, on verra plus tard.","Même elle, elle n'en peut plus de Joe","Biden, quand elle arrive devant Joe pour","venir le chercher, elle n'en peut plus."]
FR=[""]*0+FR
nums=list(range(89,114))+[114,115]
FR+=["Bon allez Joe, on y va,","il faut que j'ai récupéré Drucker."]
T=T[:25]
T+=["\"Come on Joe, let's go,","I have to pick up Drucker.\""][:0]
# map: cues 89..113 -> FR/T by index; 114,115 explicit
EN={}
en25=["We have the youngest president we've ever had.","We've never had a president","this young.","Never. I mean, when you see Joe","Biden in the United States...","No, no, honestly, we're fine, we've","got time to organize","the funeral.","No, he's...","Joe Biden is beyond old.","He's past the old stage.","He's more...","He's liquid.","It's not Joe Biden, it's Joe Badoit.","He's beyond old.","He's like an iPhone at 1% battery.","He gets a notification, he swoons, it's over.","Even the Reaper, you know the Reaper,","she's death's art director,","she's the one who says you're dead,","you're not, we'll see later.","Even she can't take Joe Biden anymore,","when she shows up to take Joe,","she's had enough.","\"Come on Joe, let's go,"]
# cue 89..113 are 25 cues, but 25th en = cue113 'venir le chercher' -> fix below
cues={}
for i,n in enumerate(range(89,114)):
    cues[str(n)]=[FR[i],en25[i]]
cues["113"]=["venir le chercher, elle n'en peut plus.","she's had enough."]
cues["112"]=["Biden, quand elle arrive devant Joe pour","when she comes to get Joe,"]
cues["111"]=["Même elle, elle n'en peut plus de Joe","Even she can't take Joe"]
cues["114"]=["Bon allez Joe, on y va,","\"Come on Joe, let's go,"]
cues["115"]=["il faut que j'ai récupéré Drucker.","I have to pick up Drucker.\""]
json.dump({"trans_lang":"en","ranges":[[89,115]],"end_pad":1.2,"hook":"Joe Biden, c'est Joe Badoit 😂","highlight_words":["Badoit","iPhone","faucheuse"],"cues":cues,"effects":[{"type":"zoom","word":"Badoit","nth":1,"offset":-0.4,"dur":2.0,"scale":1.12}]},open("config.json","w"),ensure_ascii=False,indent=1)
