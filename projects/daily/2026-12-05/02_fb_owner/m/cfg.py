import json
c={
1:["Malik Bentalha, mesdames, messieurs !","Malik Bentalha, ladies and gentlemen!"],2:["Bonsoir Marrakech !","Good evening Marrakech!"],
3:["Je suis désolé, je sais que je ne suis pas","I'm sorry, I know I'm not"],4:["prévu dans la programmation cette année,","on the programme this year,"],5:["mais comme j'ai acheté un smoking avec ma","but since I bought a tuxedo with my"],6:["mère, je me suis dit,","mum, I thought,"],7:["je peux faire un sketch ou un truc.","I could do a sketch or something."],
8:["S'il te plaît, peut-être.","Please, maybe."],9:["Non, je suis désolé, c'est programmé,","No, I'm sorry, it's scheduled,"],10:["c'est coordonné.","it's coordinated."],
11:["T'étais déjà là l'année dernière ?","You were already here last year?"],12:["Toi aussi, t'étais déjà là l'année","You too, you were already here last"],13:["dernière.","year."],
14:["C'est quoi cette insolence, là ?","What is this insolence?"],15:["C'est juste que regarde, Jeremy Ferrari,","It's just that look, Jeremy Ferrari,"],16:["il fait le gala, il n'est même pas","he's doing the gala, he's not even"],17:["marocain.","Moroccan."],
18:["Ça n'a rien à voir, ça ?","That's got nothing to do with it?"],19:["Bah si, c'est à voir.","Well yes, it does."],
20:["Depuis le début de la journée, tout le","Since the start of the day, everyone"],21:["monde va à la piscine, le soir ils font","goes to the pool, in the evening they do"],22:["des afters, des befores, ça tweete grave","afters, befores, it's all over Twitter"],23:["en plus, regarde.","too, look."],
24:["Tout le monde en parle sur Twitter,","Everyone's talking about it on Twitter,"],25:["regarde.","look."],
26:["Le gars, là, se passe super bien. Dommage,","The guy's doing great. Too bad,"],27:["il n'y a pas de sketch de Malik Bentalha.","there's no Malik Bentalha sketch."],
28:["Dommage, dommage, ils ont dit.","Too bad, too bad, they said."],29:["Dommage, voilà, regarde.","Too bad, there you go, look."],
31:["C'est ta mère, ça, c'est ta mère qu'on voit","That's your mother, that's your mother we see"],32:["ici. Mais non, c'est n'importe quoi, c'est","here. No, that's nonsense, that's"],33:["pas ma mère, c'est pas ça, c'est","not my mother, it's not that, it's"],34:["que... je la connais pas trop, mais c'est","that... I barely know her, but it's"],35:["pas... Bref, c'est pas ça, c'est juste que","not... Anyway, it's not that, it's just"],36:["laisse-moi faire un sketch, un truc.","let me do a sketch, something."],
50:["Et puis, il y a les invités retardataires.","And then there are the late guests."],51:["Oh là là, vraiment, Huguette !","Oh my, really, Huguette!"],52:["Je t'avais dit qu'on était en retard !","I told you we were late!"],53:["J'ai dit pardon !","I said sorry!"],54:["T'étais chiant, toi !","You were annoying!"],55:["Je t'ai dit qu'on était en retard !","I told you we were late!"],
56:["T'as pas voulu me croire, vous me","You wouldn't believe me, you"],57:["poussez. Voilà, c'est commencé, t'es","push me. There, it's started, are you"],58:["content ? Deux heures pour faire un","happy? Two hours to do a"],59:["brushing.","blow-dry."],
60:["Pour voir le résultat du brushing.","To see the result of the blow-dry."],61:["Qu'est-ce qu'il a, mon brushing ?","What's wrong with my blow-dry?"],62:["Il est très gelé, mon brushing !","It's very stiff, my blow-dry!"],
63:["Toi, évidemment, avec Tarré au milieu, il","You, of course, with Tarré in the middle, the"],64:["est vite fait, le brushing.","blow-dry is quick."],65:["Tu pourrais faire des efforts quand même.","You could make an effort though."],
66:["Ça fait 40 ans que je fais des efforts.","I've been making an effort for 40 years."],67:["Assieds-toi.","Sit down."],
68:["Ça va ? Ça va, Rémont ? Ça va, Huguette ?","How are you? You okay, Rémont? You okay, Huguette?"],69:["C'est dommage que vous ayez coupé le début","It's a shame you cut the start"],70:["du spectacle.","of the show."],71:["On va s'en remettre.","We'll get over it."],
}
cfg={"trans_lang":"en","context_note":"Malik Bentalha (French comedian) at Marrakech du Rire: begging to be added to the programme.","ranges":[[1,29],[31,36],[50,71]],"end_pad":2.0,
"hook":"Malik Bentalha : « Je suis pas dans la programmation » 😂","highlight_words":["smoking","Marrakech","Huguette","brushing"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"smoking","nth":1,"offset":-0.4,"dur":2.0,"scale":1.1},{"type":"sfx","word":"insolence","file":"boing","gain":-12},{"type":"zoom","word":"brushing","nth":1,"offset":-0.5,"dur":2.0,"scale":1.1}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
