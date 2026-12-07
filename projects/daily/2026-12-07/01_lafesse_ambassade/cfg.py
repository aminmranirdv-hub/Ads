import json
c={
3:["Oui, bonjour monsieur,","Yes, hello sir,"],4:["c'est l'ambassade d'Italie.","this is the Italian embassy."],5:["Oui, c'est quoi, monsieur ?","Yes, what is it, sir?"],6:["Bonjour monsieur, je voudrais me faire","Hello sir, I'd like to have"],7:["livrer une pizza, s'il vous plaît.","a pizza delivered, please."],8:["Pardon ?","Sorry?"],9:["Je voudrais me faire livrer une pizza.","I'd like a pizza delivered."],
10:["Pardon ?","Sorry?"],11:["C'est pas ici, l'ambassade, monsieur.","This isn't a restaurant, sir. It's an embassy."],12:["Je suis à l'ambassade.","I'm at the embassy."],13:["Oui, alors ? Je voudrais une pizza aux","Yes, so? I'd like an anchovy"],14:["anchois.","pizza."],
15:["Je sais pas qui vous...","I don't know who you..."],16:["Bon,","Well,"],17:["alors très bien.","very well."],18:["Vous en êtes certain ?","Are you sure?"],19:["Ah d'accord, vous ne faites pas les","Oh okay, you don't do"],20:["livraisons ? Non, monsieur, désolé.","deliveries? No, sir, sorry."],
21:["Bon, alors, de pizza il n'y en a pas ?","So, there's no pizza?"],22:["Non, monsieur.","No, sir."],23:["Bon, alors, je voudrais à ce moment-là des","Well then, in that case I'd like"],24:["lasagnes.","lasagna."],
25:["Vous ne faites pas les lasagnes non plus ?","You don't do lasagna either?"],26:["Non, monsieur.","No, sir."],27:["Bon,","Well,"],28:["d'accord. Alors, des scampi fritti,","okay. Then, scampi fritti,"],29:["ça vous fait ?","how much would that be?"],
30:["Écoutez, monsieur,","Listen, sir,"],31:["je... Mais attendez, on m'a dit, à l'","I... But wait, I was told that at the"],32:["ambassade d'Italie, ce sont les meilleures","Italian embassy they have the best"],33:["pizzas de Paris.","pizzas in Paris."],
34:["Mais c'est qui qui aurait dit ça ? Qui ?","But who said that? Who?"],35:["Monsieur l'ambassadeur d'Italie.","The Italian ambassador."],36:["Pas du tout, monsieur.","Not at all, sir."],
37:["Et moi je vous dis que l'ambassade","And I'm telling you the"],38:["italienne ne livre pas de pizza,","Italian embassy doesn't deliver pizza,"],39:["ni de lasagnes, ni de spaghettis.","or lasagna, or spaghetti."],
40:["Écoutez, monsieur, puisqu'il n'y a pas de","Listen, sir, since there's no"],41:["pizza, puisqu'il n'y a pas de lasagnes,","pizza, since there's no lasagna,"],42:["puisque... Il n'y a pas de pineapple, ni","since... There's no pineapple, no"],43:["de salade, ni de cappuccino.","salad, no cappuccino."],44:["D'accord ?","Okay?"],
}
cfg={"trans_lang":"en","context_note":"Jean-Yves Lafesse (French prank caller): ordering pizza from the Italian embassy.","ranges":[[3,44]],"end_pad":2.0,
"hook":"Lafesse commande une pizza à l'ambassade d'Italie 🍕😂","highlight_words":["pizza","lasagnes","spaghettis","ambassade"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"anchois","nth":1,"offset":-0.5,"dur":2.0,"scale":1.1},{"type":"sfx","word":"scampi","file":"boing","gain":-12},{"type":"zoom","word":"cappuccino","nth":1,"offset":-0.5,"dur":2.0,"scale":1.1}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
