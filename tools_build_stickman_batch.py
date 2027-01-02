import json,sys
sys.path.insert(0,"/home/user/Ads")
G={"el":"ground"}
def F(x,pose="stand",**k): return {"el":"figure","x":x,"pose":pose,**k}
EPS=[
("RZ047","The Empty Seat","On the last train, one seat is always empty. Whoever sits in it gets off somewhere else.","mystery","seat",
 "One seat on the last train is always empty. She sat in it.",
 [("hook","On the last train home, one seat is always empty. Tonight, Maya sat in it.","SHE SAT IN IT.",
   [G,{"el":"rect","box":[120,700,960,1500],"w":10,"glow":True},{"el":"rect","box":[460,1150,640,1300],"w":8,"red":True,"glow":True},F(560,"sit")]),
  ("setup","Every passenger turned to look at her. Nobody said a word.","EVERYONE TURNED.",
   [G,F(180,"look_back",scale=.8),F(400,"look_back",scale=.8),F(880,"look_back",scale=.8),F(640,"sit",scale=.9)]),
  ("conflict","The train passed her stop. Then the next one. Then stations she had never seen.","STATIONS SHE'D NEVER SEEN.",
   [G,{"el":"dark","amt":.3},{"el":"rect","box":[200,600,880,1000],"w":8},{"el":"word","text":"???","x":540,"y":800,"size":180,"red":True},F(540,"frozen")]),
  ("escalation","She tried to stand. Her legs wouldn't move. The seat was holding her.","THE SEAT HELD HER.",
   [G,{"el":"rays","x":540,"y":1200,"n":10,"red":True},F(540,"sit",scale=1.05)]),
  ("twist","At the final stop, the doors opened onto her own bedroom. And someone was already asleep in her bed.","SOMEONE WAS IN HER BED.",
   [G,{"el":"dark","amt":.4},{"el":"rect","box":[300,1300,1000,1520],"w":10,"glow":True},F(650,"lie",red=True),F(180,"fear")]),
  ("twist","It was Maya. And the empty seat behind her was waiting for the next passenger.","IT WAS HER.",
   [G,{"el":"rect","box":[400,1150,620,1320],"w":8,"red":True,"glow":True},{"el":"moon","x":540,"y":420,"r":100,"red":True}]),
  ("question","Rule Zero. Would you sit in the empty seat?","WOULD YOU SIT?",
   [G,{"el":"rect","box":[430,1150,650,1320],"w":10,"red":True,"glow":True},F(240,"point")])]),
("RZ048","The Silent City","In this city, anyone who makes a sound disappears.","danger","silence",
 "In this city, one sound and you vanish.",
 [("hook","In this city, if you make a single sound, you disappear.","ONE SOUND. GONE.",
   [G,F(300,"walk"),{"el":"word","text":"SHH","x":760,"y":600,"size":220,"red":True}]),
  ("setup","Nobody talks. Nobody laughs. People cross the street on tiptoe.","NOBODY TALKS.",
   [G,{"el":"lamp","x":120},F(380,"walk",scale=.85),F(620,"walk",scale=.85),F(860,"walk",scale=.85)]),
  ("conflict","Leo had lived here his whole life without a sound. Then his phone began to ring.","HIS PHONE RANG.",
   [G,{"el":"rays","x":540,"y":900,"n":12,"red":True},F(540,"frozen")]),
  ("escalation","The whole street froze. Everyone stared at him, waiting.","EVERYONE WAITED.",
   [G,F(160,"look_back",scale=.8),F(900,"look_back",scale=.8),F(540,"fear",scale=1.05)]),
  ("twist","But Leo didn't vanish. Everyone else did.","EVERYONE ELSE VANISHED.",
   [G,{"el":"lamp","x":120},{"el":"lamp","x":940},F(540,"stand")]),
  ("twist","On the screen, the caller's name read: the city. It said, finally. Someone who can hear me.","\"FINALLY.\"",
   [G,{"el":"rect","box":[380,560,700,1060],"w":10,"red":True,"glow":True},F(540,"reach",scale=.95)]),
  ("question","Rule Zero. Would you answer the call?","WOULD YOU ANSWER?",
   [G,{"el":"moon","x":540,"y":420,"r":110,"red":True},F(540,"stand")])]),
("RZ049","The Second Sunrise","One morning, two suns rise. Only one of them is real.","mystery","sun",
 "This morning, two suns rose.",
 [("hook","This morning, two suns rose over the city.","TWO SUNS.",
   [G,{"el":"moon","x":300,"y":460,"r":110},{"el":"moon","x":780,"y":460,"r":110,"red":True},F(540,"point")]),
  ("setup","The news called it a reflection. But one sun didn't cast any shadows.","NO SHADOWS.",
   [G,{"el":"moon","x":780,"y":420,"r":90,"red":True},F(400,"look_back"),F(700,"stand",scale=.9)]),
  ("conflict","People who stood in its light started to forget. Their names. Their homes.","THEY FORGOT.",
   [G,{"el":"rays","x":780,"y":420,"n":12,"red":True},F(300,"frozen"),F(600,"frozen",scale=.9)]),
  ("escalation","Nora covered every window and waited for night. Night never came.","NIGHT NEVER CAME.",
   [G,{"el":"rect","box":[260,620,820,1300],"w":10},{"el":"rect","box":[300,660,780,1260],"w":6,"red":True,"glow":True},F(540,"sit")]),
  ("twist","When she finally looked, the second sun had a face. And it was looking for her.","IT HAD A FACE.",
   [G,{"el":"dark","amt":.35},{"el":"moon","x":540,"y":520,"r":200,"red":True},{"el":"circle","x":480,"y":500,"r":18,"w":8},{"el":"circle","x":600,"y":500,"r":18,"w":8},F(540,"fear",scale=.85)]),
  ("question","Rule Zero. Which sun would you trust?","WHICH SUN?",
   [G,{"el":"moon","x":300,"y":460,"r":100},{"el":"moon","x":780,"y":460,"r":100,"red":True},F(540,"stand")])]),
("RZ050","The Name Collector","Say a stranger's name out loud and you lose your own.","danger","name",
 "Say a stranger's name, lose your own.",
 [("hook","Sam said a stranger's name out loud. By morning, nobody remembered his.","NOBODY KNEW HIS NAME.",
   [G,F(330,"stand"),{"el":"word","text":"???","x":330,"y":560,"size":180,"red":True},F(760,"look_back",scale=.9)]),
  ("setup","His badge was blank. His mother called him sir.","HIS MOTHER CALLED HIM SIR.",
   [G,{"el":"rect","box":[380,700,700,920],"w":10},F(300,"frozen"),F(780,"stand",scale=.9)]),
  ("conflict","Then a man in a grey coat waved at him, smiling. He knew Sam's name.","HE KNEW HIS NAME.",
   [G,{"el":"lamp","x":540},F(250,"stand"),F(830,"wave",red=True)]),
  ("escalation","The man collected names. Every one he heard became his to keep.","HE COLLECTS NAMES.",
   [G,{"el":"word","text":"SAM","x":800,"y":520,"size":150,"red":True},F(800,"stand",red=True),F(260,"reach")]),
  ("twist","To get his back, Sam had to say the man's name. But no one had ever heard it.","NO ONE KNOWS HIS NAME.",
   [G,{"el":"dark","amt":.4},F(800,"stand",red=True),F(260,"kneel")]),
  ("question","Rule Zero. Would you trade your name to get it back?","WOULD YOU TRADE?",
   [G,{"el":"moon","x":540,"y":420,"r":110,"red":True},F(540,"stand")])]),
("RZ051","The Room That Grows","Every time you lie, your room grows one step bigger.","mystery","room",
 "Every lie makes her room bigger.",
 [("hook","Every time Ava lies, her bedroom grows one step bigger.","ONE LIE. ONE STEP.",
   [G,{"el":"rect","box":[200,700,880,1560],"w":10,"glow":True},{"el":"rect","box":[120,620,960,1560],"w":5,"red":True},F(540,"stand")]),
  ("setup","Little lies at first. I'm fine. I did my homework. The room stretched quietly.","\"I'M FINE.\"",
   [G,{"el":"rect","box":[90,640,990,1560],"w":10},F(540,"walk",scale=.9)]),
  ("conflict","Soon her door was a long walk away. Her parents' voices sounded distant.","THE DOOR WAS FAR AWAY.",
   [G,{"el":"rect","box":[880,1250,960,1560],"w":8,"red":True,"glow":True},F(200,"walk",scale=.7)]),
  ("escalation","She tried to tell the truth. But the room had learned to lie back.","THE ROOM LIED BACK.",
   [G,{"el":"dark","amt":.35},{"el":"rect","box":[150,700,930,1560],"w":10,"red":True,"glow":True},F(540,"fear",scale=.8)]),
  ("twist","Now there are two Avas. One downstairs, smiling at dinner. One still walking toward the door.","TWO AVAS.",
   [G,F(300,"sit",scale=.9),F(780,"walk",scale=.6,red=True)]),
  ("question","Rule Zero. How big would your room be?","HOW BIG IS YOURS?",
   [G,{"el":"rect","box":[60,560,1020,1560],"w":10,"red":True,"glow":True},F(540,"stand",scale=.7)])]),
("RZ052","The Last Notification","Your phone shows a notification from tomorrow.","mystery","phone",
 "His phone got a message from tomorrow.",
 [("hook","At midnight, Owen's phone showed a message dated tomorrow.","FROM TOMORROW.",
   [G,{"el":"rect","box":[380,560,700,1060],"w":10,"red":True,"glow":True},F(540,"reach",scale=.9)]),
  ("setup","It said: Don't go to work. Sent by: you.","SENT BY: YOU.",
   [G,{"el":"rect","box":[300,520,780,900],"w":10,"glow":True},{"el":"word","text":"DON'T GO","x":540,"y":710,"size":110,"red":True},F(540,"frozen",scale=.85)]),
  ("conflict","He stayed home. On the news, his office building went dark.","HE STAYED HOME.",
   [G,{"el":"rect","box":[560,520,960,1560],"w":10},{"el":"dark","amt":.3},F(240,"look_back")]),
  ("escalation","Every night, a new message came. Each one kept him alive.","EVERY NIGHT. A NEW ONE.",
   [G,{"el":"rect","box":[400,600,680,1040],"w":10,"red":True,"glow":True},F(260,"sit")]),
  ("twist","Tonight's message is different. It says: Stop listening to me.","\"STOP LISTENING TO ME.\"",
   [G,{"el":"dark","amt":.45},{"el":"rect","box":[380,560,700,1060],"w":10,"red":True,"glow":True},F(540,"fear",scale=.85)]),
  ("question","Rule Zero. Would you obey a message from yourself?","WOULD YOU OBEY?",
   [G,{"el":"moon","x":540,"y":420,"r":110,"red":True},F(540,"stand")])]),
]
from rulezero import stickman
concepts=json.load(open("data/concepts.json"))
have={c["id"] for c in concepts}
for cid,title,rule,hook,motif,teaser,scenes in EPS:
    t=0;sc=[];specs=[]
    for i,(ph,nar,ost,spec) in enumerate(scenes,1):
        dur=max(4,round(len(nar.split())/2.6)); 
        sc.append({"n":i,"phase":ph,"start":t,"end":t+dur,"narration":nar,"on_screen_text":ost,
          "visual":{"shot":"cinematic","setting":"stickman","action":ost.lower(),"camera":"slow push-in","mood":"dread","motif":motif,"figures":1,"characters":[]},"sfx":"low drone"})
        t+=dur; specs.append(spec)
    q=scenes[-1][1].replace("Rule Zero. ","")
    script={"concept_id":cid,"title":title,"rule":rule,"category":"A","hook_type":hook,"voice_style":"calm","characters":[],
      "duration":t,"status":"scripted","cover_text":title.upper(),"length_experiment":True,"scenes":sc,
      "caption_override":f"{teaser} 🔴\n\n{q}\n\nWelcome to RULE ZERO. Every world has one impossible rule. 🔴 Fictional story."}
    json.dump(script,open(f"data/scripts/{cid}.json","w"),indent=2)
    json.dump(specs,open(f"data/stickman/{cid}.json","w"))
    if cid not in have:
        concepts.append({"id":cid,"category":"A","hook_type":hook,"title":title,"rule":rule,"logline":teaser,"twist":scenes[-2][1],"question":q,
          "scores":{"hook":17,"curiosity":14,"emotion":11,"originality":13,"visual":9,"shareability":8,"clarity":9,"follow":4},"tags":[motif,"30-day-plan","stickman"],"experimental":False})
    stickman.render_episode(cid,specs)
    print(cid,t,"s")
json.dump(concepts,open("data/concepts.json","w"),indent=1)
