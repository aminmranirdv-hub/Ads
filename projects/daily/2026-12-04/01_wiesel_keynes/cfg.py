import json
c={
6:["Il y a un économiste anglais du siècle","There was an English economist last century,"],7:["dernier, John Maynard Keynes. Il a dit en","John Maynard Keynes. In"],8:["1930, il a prédit : « D'ici un","1930 he predicted: \"Within a"],9:["siècle,","century,"],
10:["mes petits-enfants travailleront 15 heures","my grandchildren will work 15 hours"],11:["par semaine pour un salaire plein, grâce au","a week for a full salary, thanks to"],12:["progrès de la technologie. »","technological progress.\""],
13:["Et là, on est quasi un siècle plus tard :","And now, almost a century later:"],14:["qui dans la salle travaille 15 heures par","who in this room works 15 hours a"],15:["semaine pour un salaire plein ?","week for a full salary?"],
28:["D'ailleurs, ils ont fait la recherche pour","They actually researched"],29:["voir s'il y avait des gens sur la planète","whether anyone on the planet"],30:["qui bossaient 15 heures par semaine pour","worked 15 hours a week for"],31:["un salaire plein.","a full salary."],
32:["Et les seuls qu'ils aient trouvés, c'est","And the only ones they found are"],33:["les pays du Golfe, ceux qui","the Gulf countries, the ones who"],34:["possèdent des puits de pétrole.","own oil wells."],
35:["Ce qui donne envie de creuser dans son","Which makes you want to dig in your"],36:["jardin pour trouver du pétrole,","garden to find oil,"],37:["ce qui donne envie d'avoir un jardin.","which makes you want a garden."],
}
cfg={"trans_lang":"en","context_note":"Thomas Wiesel (Swiss comedian): Keynes predicted a 15-hour work week.","ranges":[[6,15],[28,37]],"end_pad":2.4,
"hook":"Qui travaille 15 h par semaine ? 😂","highlight_words":["Keynes","15","pétrole","jardin"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"Keynes","nth":1,"offset":-0.4,"dur":2.0,"scale":1.15},{"type":"sfx","word":"Golfe","file":"boing","gain":-12},{"type":"zoom","word":"pétrole","nth":2,"offset":-0.5,"dur":2.0,"scale":1.15}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
