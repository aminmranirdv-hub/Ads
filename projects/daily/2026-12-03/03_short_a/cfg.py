import json
c={
1:["On est bien chez vous, à Montreux,","It's nice at your place, in Montreux,"],2:["mais j'ai pas les moyens de vivre dans","but I can't afford to live in"],3:["votre ville.","your city."],
4:["Parce qu'ici, même les","Because here, even the"],5:["boulangeries, elles ont des voituriers !","bakeries have valets!"],6:["Qu'est-ce que tu veux faire ?","What can you do?"],
7:["Mais ça n'a rien à voir","But it's nothing like"],8:["avec chez moi, à Paris. J","my place in Paris. I"],9:["'habite vers Porte de la Chapelle, je sais","live near Porte de la Chapelle, I don't know"],10:["pas si ça vous parle, Porte de la","if you know it, Porte de la"],11:["Chapelle... Vous voyez le Mordor dans","Chapelle... You know Mordor in"],12:["Le Seigneur des Anneaux ?","The Lord of the Rings?"],
13:["C'est ça, sauf que tu rajoutes","That, except you add"],14:["des mecs bizarres, des mecs du","weird guys, guys from"],15:["Valais que tu croises à 5 heures du matin.","Valais you meet at 5 a.m."],
}
cfg={"trans_lang":"en","context_note":"Waly Dia (French comedian) at Montreux Comedy: Paris vs Montreux, Porte de la Chapelle as Mordor.","ranges":[[1,15]],"end_pad":2.0,
"hook":"Waly Dia : « Porte de la Chapelle, c'est Mordor » 😂","highlight_words":["Montreux","Mordor","Valais","voituriers"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"sfx","word":"voituriers","file":"boing","gain":-12},{"type":"zoom","word":"Mordor","nth":1,"offset":-0.5,"dur":2.0,"scale":1.12}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
