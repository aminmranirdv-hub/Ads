import json
fr={};en={}
def a(n,f,e): fr[n]=f; en[n]=e
a(34,"Au fond, tu vois un mec se moucher, et","Across the room, you see a guy blow his nose, and")
a(35,"après il regarde… pourquoi ?","then he looks… why?")
a(36,"Il y a vraiment une chance pour","Is there really a chance")
a(37,"que ce qu'il y trouve n'ait rien à voir","that what he finds in there has nothing to do")
a(38,"avec ce qu'il a envoyé, sérieux ?","with what he sent in, seriously?")
a(39,"Allez, je continue juste pour voir si","Okay, I'll keep going just to see if")
a(40,"on est profondément les mêmes.","we're deeply the same.")
a(41,"Vous êtes dans un ascenseur, il y a quelqu","You're in an elevator, someone")
a(42,"'un qui court pour le prendre,","is running to catch it,")
a(43,"vous appuyez sur le bouton qui ferme les","you press the button that closes the")
a(44,"portes, on est d'accord ?","doors, right?")
a(45,"Il t'a rien fait, tu le connais pas, tu","He did nothing to you, you don't know him, you")
a(46,"deviens méchant.","turn mean.")
a(47,"Et t'es là : allez, lui, j","And you're like: come on, him,")
a(48,"'aime pas.","I don't like him.")
a(49,"Il y en a même qui rajoutent un truc","Some even add something")
a(50,"terrible.","terrible.")
a(51,"","")
a(52,"","")
a(53,"","")
a(54,"Tu rentres dans l'ascenseur, hein ?","You step into the elevator, right?")
a(55,"Tu fais ta tête d'ascenseur.","You put on your elevator face.")
a(56,"Je sais pas qui a inventé cette tête d","I don't know who invented this elevator")
a(57,"'ascenseur. On fait tous la même tête dans","face. We all make the same face in")
a(58,"un ascenseur.","an elevator.")
a(59,"Dès que nos regards se croisent,","As soon as our eyes meet,")
a(60,"","")
a(61,"tu te mets à lire la pancarte.","you start reading the sign.")
a(62,"6 personnes.","6 people.")
a(63,"495 kilos.","495 kilos.")
a(64,"Tu te mets à peser les gens, peut-être.","You start weighing people, maybe.")
cues={str(n):[fr[n],en[n]] for n in fr}
json.dump({"trans_lang":"en","ranges":[[34,64]],"end_pad":1.2,
 "hook":"La tête qu'on fait tous dans l'ascenseur 😂",
 "highlight_words":["ascenseur","495","moucher"],"cues":cues,"effects":[]},
 open("config.json","w"),ensure_ascii=False,indent=1)
