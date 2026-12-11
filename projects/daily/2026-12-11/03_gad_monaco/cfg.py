import json
c={
1:["J'ai présenté","I introduced"],2:["mon ex-belle-famille à ma maman à","my ex-in-laws to my mum in"],3:["Monaco.","Monaco."],
11:["Sur le chemin du palais, dans cette","On the way to the palace, in that"],12:["bagnole, je lui disais : « Maman, ça va ?","car, I asked her: \"Mum, are you ok?"],13:["C'est bon, t'es détendue ? »","Are you relaxed?\""],
15:["« Ben quand même, maman, on va dans le","\"Well still, mum, we're going to the"],16:["palais,","palace,"],17:["alors on les connaît pas, nous, les rois et les","we don't know kings and"],18:["reines. »","queens.\""],19:["« Ben non, maman, on connaît pas, hum. »","\"No, mum, we don't, hmm.\""],
20:["Moi j'étais un peu en stress, mais j'","I was a bit stressed, but I"],21:["étais content, j'étais fier.","was happy, I was proud."],22:["J'amenais ma maman dans un palais, je","I was taking my mum to a palace, I was"],23:["vivais quelque chose de fou.","living something crazy."],24:["Je me rappelais d'où je venais, c'était","I remembered where I came from, it was"],25:["fou. Et là,","crazy. And then,"],26:["j'étais un peu en stress et il le voit.","I was a bit stressed and he sees it."],
27:["Et c'est un homme assez élégant, assez","And he's a rather elegant, rather"],28:["prévenant.","considerate man."],29:["Il me serre la main, il me dit : « Je suis","He shakes my hand, he says: \"I'm"],30:["content de vous rencontrer.","glad to meet you."],31:["Bienvenue, détendez-vous,","Welcome, relax,"],32:["on va faire ça très cool.","we'll keep it very casual."],33:["On va manger un morceau avec des amis,","We'll have a bite with friends,"],34:["on va faire ça à la bonne franquette. »","we'll keep it simple.\""],
35:["Et moi dans ma tête je me dis,","And in my head I think,"],37:["« Bonne franquette ? Pour une fois que je t'","\"Keep it simple? For once I'm"],38:["amène ma mère dans un palais ! »","bringing my mother to a palace!\""],
39:["« Fais-nous l'ambiance des palais !","\"Give us the palace atmosphere!"],40:["Sors le truc, éclate-nous, fais-nous ! »","Bring it out, wow us, do it!\""],
41:["J'avais envie de lui dire : « On vient de la","I wanted to tell him: \"We come from"],42:["franquette, frérot, on a passé notre vie","simplicity, bro, we've spent our lives"],43:["dans la franquette. »","in simplicity.\""],
}
cfg={"trans_lang":"en","context_note":"Gad Elmaleh (French comedian): introducing his mum to his ex-in-laws at the Monaco palace.","ranges":[[1,3],[11,13],[15,35],[37,43]],"end_pad":2.2,
"hook":"Gad Elmaleh : « Ma mère dans un palais » 👑😂","highlight_words":["palais","maman","franquette","Monaco"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"Monaco","nth":1,"offset":-0.4,"dur":2.0,"scale":1.1},{"type":"sfx","word":"palais","nth":2,"file":"boing","gain":-12},{"type":"zoom","word":"franquette","nth":3,"offset":-0.5,"dur":2.0,"scale":1.12}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
