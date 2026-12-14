import json
S=open('subs.srt').read().strip().split('\n\n')
fr={}
for b in S:
    l=b.split('\n'); fr[int(l[0])]=' '.join(l[2:])
en={1:"Women are real adventurers,",2:"when you think about it.",3:"In any case, we're the",4:"real huntresses.",
5:"It's always women, it's always",6:"us who have the urge to go out,",7:"the urge for discovery, for something new.",
8:"I mean, who plans",9:"the holidays? Who always",10:"wants to move, redo the decor,",11:"it's not for nothing, right?",
12:"Besides, sorry, but I've",13:"never seen in a couple,",14:"on a Saturday afternoon, a girl slumped",15:"on her couch, with her guy bouncing",16:"around her: come on let's go out,",17:"please, damn,",
18:"I don't know, let's take a walk, walk",19:"with no goal, yes we walk with no goal, or",20:"I don't know, but we walk past",21:"Zara, there you go,",22:"you've never seen that, I swear",23:"you haven't, because,",
24:"contrary to everything we've been",25:"led to believe, women hate",26:"stability,",27:"women hate routine.",
28:"That's why, gentlemen, in",29:"your couple, you notice that at",30:"the moment when everything is going great...",
31:"What does she do to your wife?",32:"She looks for trouble.",33:"Because she's bored, you understand?",34:"So she looks for trouble."}
cues={str(n):[fr[n],e] for n,e in en.items()}
cues["31"]=["Qu'est-ce qu'elle fait, votre femme ?",en[31]]
cues["32"]=["Elle cherche la merde.",en[32]]
json.dump({"trans_lang":"en","ranges":[[1,34]],"end_pad":1.2,"hook":"Les femmes détestent la routine 😂","highlight_words":["Zara","routine","aventurières"],"cues":cues,"effects":[]},open("config.json","w"),ensure_ascii=False,indent=1)
