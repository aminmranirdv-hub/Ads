import json
c={
4:["Et aujourd'hui encore, en arrivant au","And today again, arriving at"],5:["théâtre, la première chose qu'on m'a dit, c","the theatre, the first thing I was told"],6:["'est : « Ah, c'est toi le Belge ! Alors ça va, on","was: \"Oh, you're the Belgian! So, are you"],7:["n'a plus trop le seum ? »","still bitter?\""],
8:["Immédiatement j'ai été voir le cours des","I immediately checked the price of"],9:["moules-frites sur","mussels and fries on"],10:["la Bourse, et j'ai vu que c'était stable.","the stock market, and it was stable."],
11:["Donc je dis : « Non, ça va, pourquoi ? » Et là le","So I say: \"No, I'm fine, why?\" And the"],12:["gars m'a dit : « Non mais, allô, le seum,","guy says: \"Come on, the bitterness,"],13:["on vous a battus en demi-finale ! »","we beat you in the semi-final!\""],
25:["Non, rien. Insensible. Je veux dire,","No, nothing. Numb. I mean,"],26:["le seul résultat qui aurait pu me donner","the only result that could have made me"],27:["le seum, c'est si la France avait","bitter is if France had"],28:["gagné la bataille de Waterloo.","won the Battle of Waterloo."],
29:["Quelle défaite, putain !","What a defeat!"],30:["Quelle défaite !","What a defeat!"],31:["On peut pas toujours avoir une bonne","You can't always have a good"],32:["défense, hein, mais là, quelle","defence, but wow, what a"],33:["défaite de malade, vraiment.","massive defeat, really."],
34:["Parce que si vous aviez gagné à Waterloo,","Because if you'd won at Waterloo,"],35:["la Belgique n'existerait probablement pas,","Belgium probably wouldn't exist,"],36:["je serais français.","I'd be French."],37:["Et surtout, ça voudrait dire que j'aurais","And above all, I'd have"],38:["Macron comme président.","Macron as president."],
39:["Là, j'aurais le seum.","Then I'd be bitter."],40:["Là, j'aurais le seum de ouf.","Then I'd be so bitter."],41:["Macron, c'est quand même le seul président","Macron is the only president"],42:["au monde qui, pendant la pandémie, a","in the world who, during the pandemic,"],43:["trouvé du temps pour faire un concours d","found time to do an"],44:["'anecdotes avec des youtubeurs.","anecdote contest with YouTubers."],45:["Là, j'aurais le seum.","That would make me bitter."],
}
cfg={"trans_lang":"en","context_note":"A Belgian comedian in France: Belgium vs France, Waterloo, 'le seum'.","ranges":[[4,13],[25,45]],"end_pad":2.0,
"hook":"Le Belge qui n'a pas « le seum » 🇧🇪😂","highlight_words":["seum","Waterloo","Macron","moules"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"moules","nth":1,"offset":-0.3,"dur":2.0,"scale":1.15},{"type":"sfx","word":"Waterloo","file":"boing","gain":-12},{"type":"zoom","word":"Macron","nth":1,"offset":-0.6,"dur":2.0,"scale":1.15}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
