import json
c={
16:["J'habite vers Porte de la Chapelle.","I live near Porte de la Chapelle."],17:["Je sais pas si ça vous parle, Porte de la","Not sure if it rings a bell,"],18:["Chapelle.","Porte de la Chapelle."],
19:["Vous voyez Mordor dans Le Seigneur des","You know Mordor in The Lord of the"],20:["anneaux ?","Rings?"],21:["C'est ça, sauf que tu rajoutes","That, except you add"],22:["des mecs bizarres, des mecs du Valais que","weird guys, guys from Valais"],23:["tu croises à 5 h du matin.","you meet at 5 a.m."],
84:["Ah mais c'est cool ici, vraiment,","Oh it's great here, really,"],85:["ça sent le","it smells of"],86:["bonheur, la joie de vivre,","happiness, the joy of living,"],87:["ça sent l'évasion fiscale, un peu...","a bit of tax evasion..."],
88:["Il y a tellement pas d'impôts ici, j'ai","There are so few taxes here, I"],89:["croisé Florent Pagny au marché de Noël et","ran into Florent Pagny at the Christmas market and"],90:["il était là : « J'adore ce pays,","he was like: \"I love this country,"],91:["je vais pas aller au Portugal finalement. »","I won't go to Portugal after all.\""],
92:["J'ai crié « contrôle fiscal » ici, il a sauté","I shouted \"tax inspection\" here, he jumped"],93:["dans le lac.","into the lake."],94:["Il nage encore, il est à Lausanne.","He's still swimming, he's in Lausanne."],
98:["Ce mec, s'il fait un album où il promet de","If this guy releases an album promising to"],99:["se taire sur toutes les chansons,","shut up on every song,"],100:["je l'achète.","I'll buy it."],
101:["Pareil avec Matt Pokora.","Same with Matt Pokora."],102:["Sauf que lui, pour sortir un album, il","Except he needs a"],103:["faut qu'il y ait un mec qui meurt, sinon","guy to die to release an album,"],104:["il ne peut pas.","otherwise he can't."],
105:["Lui, il s'en fout.","He doesn't care."],106:["Claude François, c'est bon.","Claude François, fine."],107:["Aznavour n'est pas mort, c'est pas grave.","Aznavour isn't dead, never mind."],108:["On va le prendre quand même.","We'll take him anyway."],
}
cfg={"trans_lang":"en","context_note":"Waly Dia (French comedian) at Montreux Comedy: Paris vs Switzerland, tax exile, Matt Pokora.","ranges":[[16,23],[84,94],[98,108]],"end_pad":2.2,
"hook":"Waly Dia : « Ça sent l'évasion fiscale » 🇨🇭😂","highlight_words":["Mordor","Pagny","Pokora","Lausanne"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"Mordor","nth":1,"offset":-0.4,"dur":2.0,"scale":1.15},{"type":"sfx","word":"Lausanne","file":"boing","gain":-12},{"type":"zoom","word":"Pokora","nth":1,"offset":-0.5,"dur":2.0,"scale":1.15}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
