import json
c={
23:["Mais ceci dit, je comprends mon père, parce que","That said, I understand my dad, because"],24:["toute ma jeunesse, toute mon enfance,","my whole youth, my whole childhood,"],25:["je lui ai donné beaucoup","I gave him a lot"],26:["de fil à retordre.","of trouble (\"wire to twist\")."],
27:["Énormément de fils à retordre.","Loads of wire to twist."],28:["Beaucoup, beaucoup de fils à retordre.","Lots and lots of wire to twist."],
29:["Le fil de la télé, bam !","The TV cable, bam!"],30:["Le fil du micro-ondes, bam !","The microwave cable, bam!"],31:["Le fil de l'aspirateur, bam !","The vacuum cable, bam!"],
32:["Et comme il est long, le fil de l'aspirateur,","And it's so long, the vacuum cable,"],33:["Sam !","Sam!"],
34:["Il avait que quand il appuyait sur le bouton,","When he pressed the button,"],35:["c'est moi qui rentrais dans l'aspirateur.","I was the one going into the vacuum."],
36:["À la maison, on était quatre","At home, there were four"],37:["frères et sœurs et c'était moi le plus","siblings and I was the most"],38:["turbulent.","unruly."],
95:["Mais bizarrement, ce que je préférais","But oddly, what I liked best"],96:["à l'école, ce qui me motivait le plus","about school, what motivated me most"],97:["à y aller,","to go,"],98:["c'était la rentrée des classes.","was back-to-school day."],
99:["Tu sais, ce fameux jour de la rentrée des","You know, that famous back-to-school day"],100:["classes, où t'as toutes les fournitures de","when you've got all the supplies from"],101:["la liste, bien rangées dans ton","the list, neatly packed in your"],102:["cartable.","school bag."],
103:["Le cahier,","The notebook,"],104:["l'agenda,","the planner,"],105:["la trousse, zip, zip,","the pencil case, zip, zip,"],106:["le compas aussi, tu","the compass too, you"],107:["piques, tu tournes,","stab, you spin,"],108:["et en début d'année, le bout de l'équerre,","and at the start of the year, the tip of the set square"],109:["il est encore pointu.","is still sharp."],
110:["Et c'est aussi ce fameux jour de la rentrée","And it's also that famous back-to-school day"],111:["où le prof passe la journée à te dire deux","when the teacher spends the day telling you two"],112:["phrases : « Oh mais c'est fini","things: \"Well, it's over,"],113:["les vacances »...","the holidays\"..."],
115:["Bah tu commences bien l'année, toi !","Well, you're starting the year well!"],116:["On vous l'a dit, hein ?","We told you, right?"],117:["Vous deux, les derniers de la classe.","You two, last in the class."],
118:["Mais attention !","But careful!"],119:["Dans le monde entier, c'est","All over the world, it's"],120:["pareil. Dans le monde entier, on vit les","the same. All over the world, we live the"],121:["mêmes rentrées des classes.","same back-to-school days."],
}
cfg={"trans_lang":"en","context_note":"Ahmed Sylla (French comedian): dad and cables, back-to-school day.","ranges":[[23,38],[95,109],[110,113],[115,121]],"end_pad":2.2,
"hook":"Ahmed Sylla : « Le fil de l'aspirateur, bam ! » 😂","highlight_words":["fil","aspirateur","rentrée","équerre"],
"cues":{str(k):v for k,v in c.items()},
"effects":[{"type":"zoom","word":"'aspirateur","nth":1,"offset":-0.5,"dur":2.0,"scale":1.15},{"type":"sfx","word":"bam","file":"impact","gain":-11},{"type":"zoom","word":"compas","nth":1,"offset":-0.6,"dur":2.0,"scale":1.15}]}
json.dump(cfg,open("config.json","w"),ensure_ascii=False,indent=1)
