import json
c={
43:["Alors je vous vois venir : la Suisse, les","I see you coming: Switzerland,"],44:["clichés, ils sont riches.","the clichés, they're rich."],45:["Vous êtes riches ?","Are you rich?"],
46:["Ah si, votre parking, c'est un cliché","Well, your car park is a cliché"],47:["déjà.","already."],48:["Maserati, Porsche, Ferrari, il y a","Maserati, Porsche, Ferrari, there are"],49:["quelques pauvres en BMW, mais c'est tout,","a few poor people in BMWs, but that's it,"],50:["quoi.","really."],
51:["Non non, ça va. Il y a la route de la","No no, it's fine. There's the silk road,"],52:["soie, la route des épices, ici c'est","the spice road, here it's"],53:["la route du blé, d'accord ?","the wheat road, okay?"],
54:["Tous les chemins mènent à Rome, mais tous","All roads lead to Rome, but all"],55:["les comptes mènent à Genève.","accounts lead to Geneva."],
56:["On a vu les stats, hein :","We saw the stats:"],57:["rien qu'au canton de Genève, il y a 20 %","in the canton of Geneva alone, 20%"],58:["de millionnaires.","are millionaires."],
59:["Tu compares à la France, c'est 0,1","Compare to France, it's 0.1"],60:["% de millionnaires.","% millionaires."],
61:["Bon, en même temps, les millionnaires de","Then again, our millionaires"],62:["chez nous, ils viennent se planquer chez","come and hide at"],63:["vous, hein.","your place."],
240:["On est le seul pays où les","We're the only country where"],241:["mères de famille se sont mis des","mothers headbutted each other"],242:["coups de tête parce qu'il y avait une","because there was a"],243:["promo sur le Nutella.","Nutella promotion."],
244:["Et heureusement que le Nutella, il n'est","And luckily Nutella isn't"],245:["pas au prix suisse.","at Swiss prices."],
246:["L'immigration ici, vous ne la régulez pas","Immigration here, you don't regulate it"],247:["par la loi, vous la régulez par les prix.","by law, you regulate it by prices."],
248:["Sur les étiquettes, il n'y a pas","On the labels, there aren't"],249:["que des chiffres, il y a juste écrit :","just numbers, it simply says:"],250:["« Tu n'as pas les moyens de vivre ici,","\"You can't afford to live here,"],251:["dégage. »","get lost.\""],
}
cfg={"trans_lang":"en","context_note":"Waly Dia (French comedian) at Montreux Comedy: Swiss wealth cliches, Geneva millionaires, Nutella and Swiss prices.","ranges":[[43,63],[240,251]],"end_pad":2.2,
"hook":"Waly Dia : « Tous les comptes mènent à Genève » 💰😂","highlight_words":["Genève","millionnaires","Nutella","prix"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"Genève","nth":1,"offset":-0.4,"dur":2.0,"scale":1.15},{"type":"sfx","word":"millionnaires","file":"boing","gain":-12},{"type":"zoom","word":"Nutella","nth":1,"offset":-0.5,"dur":2.0,"scale":1.15}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
