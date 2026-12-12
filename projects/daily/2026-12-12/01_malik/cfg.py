import json
c={
247:["Par exemple, C'est pas sorcier.","For example, \"C'est pas sorcier\"."],248:["J'adore C'est pas sorcier, je sais pas si","I love it, not sure if"],249:["vous connaissez.","you know it."],250:["C'est deux mecs.","It's two guys."],
251:["Un mec toujours dans un","One guy always in a"],252:["camion.","truck."],253:["Et un autre qui va au charbon dans des","And another who goes into"],254:["endroits super dangereux.","super dangerous places."],
255:["Et le mec qui va au charbon dans des","And the guy who goes into"],256:["endroits dangereux, il intervient","dangerous places, he steps in"],257:["pendant l'émission.","during the show."],
258:["Mais Jamy, pourquoi il fait chaud en haut","But Jamy, why is it hot at the top"],259:["du volcan ?","of the volcano?"],
260:["L'autre regarde l'écran,","The other looks at the screen,"],261:["l'écran s'éteint, il tourne, ça fait...","it goes off, he turns, goes..."],262:["Souff.","Pfff."],
263:["Alors, pourquoi il fait chaud en haut du","So, why is it hot at the top of the"],264:["volcan ?","volcano?"],265:["C'est très simple.","It's very simple."],266:["C'est dû au magma qui subit une récession.","It's due to the magma undergoing a recession."],
267:["Les décors de France 3, 50 euros de","France 3 sets, 50 euros"],268:["budget, un tabouret, un camion, allez !","budget, a stool, a truck, go!"],
269:["J'aurais aimé un C'est pas sorcier","I'd have loved a \"C'est pas sorcier\""],270:["avec de vrais problèmes de société.","with real social issues."],271:["Fred qui serait là :","Fred would be there:"],
272:["Jamy,","Jamy,"],273:["pourquoi je suis défoncé ?","why am I high?"],274:["Alors pourquoi tu es défoncé, Fred ?","So why are you high, Fred?"],275:["Oui, très intéressant.","Yes, very interesting."],276:["C'est dû aux cannabinoïdes, très néfastes","It's due to cannabinoids, very harmful"],277:["pour le cortex cérébral.","to the cerebral cortex."],
278:["Ce qui nous permet à la fois...","Which allows us both..."],279:["Jamy, va te faire voir !","Jamy, get lost!"],
}
cfg={"trans_lang":"en","ranges":[[247,279]],"end_pad":1.2,
"hook":"Malik Bentalha : « C'est pas sorcier » 😂","highlight_words":["Jamy","volcan","défoncé"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"volcan","nth":1,"offset":-0.3,"dur":2.0,"scale":1.1},{"type":"zoom","word":"défoncé","nth":1,"offset":-0.4,"dur":2.0,"scale":1.12}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
