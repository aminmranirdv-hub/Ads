import json
c={
1:["Les mères de famille nombreuses, c","Large-family mums are my heroes,"],2:["'est mes héroïnes, c'est les forces","they're the driving"],3:["vives de la nation, attention.","force of the nation, careful."],
10:["Je sais pas pourquoi on continue","I don't know why we keep"],11:["d'envoyer des négociateurs du GIGN","sending GIGN negotiators"],12:["aux preneurs","to hostage"],13:["d'otages, que ça dure des plombes.","takers, it takes forever."],
14:["Envoie une mère de famille","Send a mum of many,"],15:["nombreuse, elle règle le problème","she'll fix the problem"],16:["en deux temps trois mouvements.","in no time."],17:["Y a autre chose à faire.","Nothing else to do."],
22:["Colonel,","Colonel,"],23:["passez-moi le téléphone.","give me the phone."],24:["Colonel, vous avez assez travaillé.","Colonel, you've worked enough."],25:["Allez vous reposer.","Go and rest."],26:["Profitez-en pour aller boire un verre","Take the chance to have a glass"],27:["de lait.","of milk."],
28:["Allô forcené ?","Hello, madman?"],29:["C'est maman calme à l'appareil.","It's calm mum on the phone."],30:["Comment tu t'appelles d'ailleurs ?","What's your name by the way?"],31:["On ne m'a pas dit ton petit nom.","They didn't tell me your name."],
32:["Francis ? Oh, très joli nom.","Francis? Oh, lovely name."],33:["Dis-moi Francis, c'est quoi","Tell me Francis, what's"],34:["ce petit caprice ?","this little tantrum?"],35:["Qu'est-ce que j'entends là ?","What do I hear?"],36:["Mais c'est très","But it's very"],37:["vilain. C'est très vilain de vouloir","naughty. It's very naughty to want to"],38:["faire du mal aux gens, Francis.","hurt people, Francis."],
40:["Qu'est-ce que tu veux exactement ?","What do you want exactly?"],41:["Oui, je sais.","Yes, I know."],42:["Tu as demandé un million d'euros.","You asked for a million euros."],43:["Je sais, ils sont juste là avec moi.","I know, they're right here with me."],44:["Seulement, il va falloir être très très","But you'll have to be very, very"],45:["sage. D'ailleurs...","good. By the way..."],
46:["Est-ce que tu t'es lavé les dents ce","Did you brush your teeth this"],47:["matin, Francis ?","morning, Francis?"],48:["Je crois pas, non.","I don't think so."],49:["Je suis très déçue, Francis.","I'm very disappointed, Francis."],50:["Je ne fais pas de cadeaux aux garçons","I don't give gifts to boys"],51:["qui ne se lavent pas les dents.","who don't brush their teeth."],
52:["Alors montre-moi, mets-toi à la","So show me, go to the"],53:["fenêtre que je vois tes dents, s'il te","window so I see your teeth, please,"],54:["plaît, voilà, je te vois, fais-moi un","there, I see you, give me a"],55:["grand sourire, oh je suis fière de toi,","big smile, oh I'm proud of you,"],56:["butez-le.","take him out."],
}
cfg={"trans_lang":"en","ranges":[[1,3],[10,17],[22,38],[40,56]],"end_pad":1.5,
"hook":"Florence Foresti : la maman qui négocie 😂","highlight_words":["Francis","dents","maman"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"Francis","nth":1,"offset":-0.3,"dur":2.0,"scale":1.1},{"type":"zoom","word":"dents","nth":1,"offset":-0.4,"dur":2.0,"scale":1.12}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
