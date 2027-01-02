import json
EPS=[
("RZ056","The City That Forgot Sleep","In this city, nobody has slept for ten years. Tonight, one man yawns.","danger","sleep",
 "Nobody in this city has slept in ten years.",
 [("hook","Nobody in this city has slept for ten years. Tonight, Elias yawned.","HE YAWNED."),
  ("setup","Every light stays on. Every shop stays open. Sleep is against the law.","SLEEP IS ILLEGAL."),
  ("conflict","People on the train stared at him. Someone whispered: he's a sleeper.","\"HE'S A SLEEPER.\""),
  ("escalation","Men in grey uniforms followed him home. They carried no weapons. Only alarm clocks.","THEY FOLLOWED HIM."),
  ("twist","He closed his eyes anyway. And dreamed of the city as it really is: empty. Everyone else is the dream.","EVERYONE ELSE IS THE DREAM."),
  ("question","Rule Zero. Would you close your eyes?","WOULD YOU SLEEP?")],
 "a man named Elias, early thirties, messy black hair, dark circles under his eyes, grey jacket"),
("RZ057","The Weather Inside","The weather in your home follows your mood.","mystery","storm",
 "It's raining inside her house. Only inside.",
 [("hook","It's raining inside Clara's house. Only inside.","RAINING INSIDE."),
  ("setup","The weather in her home follows her mood. Sunlight when she's happy. Fog when she lies.","IT FOLLOWS HER MOOD."),
  ("conflict","Since the funeral, it hasn't stopped raining. Her furniture floats in the hall.","IT NEVER STOPS."),
  ("escalation","Tonight, lightning struck her kitchen table. She wasn't angry. Someone else was.","SHE WASN'T ANGRY."),
  ("twist","In the flashes of light, she saw him at the window. Her husband. Soaked. Furious. Still here.","HE'S STILL HERE."),
  ("question","Rule Zero. What would the weather be in your home?","WHAT'S YOUR WEATHER?")],
 "a woman named Clara, late thirties, auburn hair tied back, black cardigan"),
("RZ058","The Child in the Group Photo","Every class photo has one child nobody remembers.","mystery","photo",
 "One child in every class photo. Nobody remembers her.",
 [("hook","In every class photo since 1962, the same little girl stands in the back row. Nobody remembers her.","SAME GIRL. SINCE 1962."),
  ("setup","Teacher Noah found her in forty years of school photos. She never grew older.","SHE NEVER AGED."),
  ("conflict","In each photo, she stands one step closer to the front.","ONE STEP CLOSER."),
  ("escalation","This year, she's in the front row. Right next to Noah's daughter.","NEXT TO HIS DAUGHTER."),
  ("twist","He zoomed in on the new photo. The little girl was holding his daughter's hand. And his daughter was fading.","HIS DAUGHTER WAS FADING."),
  ("question","Rule Zero. Would you check your old class photos?","CHECK YOUR PHOTOS.")],
 "a teacher named Noah, early forties, short greying hair, glasses, navy sweater"),
]
concepts=json.load(open("data/concepts.json")); have={c["id"] for c in concepts}
for cid,title,rule,hook,motif,teaser,sc,char in EPS:
    t=0;scenes=[]
    for i,(ph,nar,ost) in enumerate(sc,1):
        d=max(4,round(len(nar.split())/2.6))
        scenes.append({"n":i,"phase":ph,"start":t,"end":t+d,"narration":nar,"on_screen_text":ost,
          "visual":{"shot":"cinematic","setting":"photoreal","action":ost.lower(),"camera":"slow push-in","mood":"dread","motif":motif,"figures":1,"characters":[]},"sfx":"low drone"})
        t+=d
    q=sc[-1][1].replace("Rule Zero. ","")
    json.dump({"concept_id":cid,"title":title,"rule":rule,"category":"A","hook_type":hook,"voice_style":"calm","characters":[char],"duration":t,"status":"scripted","cover_text":title.upper(),"length_experiment":True,"scenes":scenes,
      "caption_override":f"{teaser} 🔴\n\n{q}\n\nWelcome to RULE ZERO. Every world has one impossible rule. 🔴 Fictional story."},open(f"data/scripts/{cid}.json","w"),indent=2)
    if cid not in have:
        concepts.append({"id":cid,"category":"A","hook_type":hook,"title":title,"rule":rule,"logline":teaser,"twist":sc[-2][1],"question":q,"scores":{"hook":17,"curiosity":14,"emotion":11,"originality":13,"visual":9,"shareability":8,"clarity":9,"follow":4},"tags":[motif,"30-day-plan","photoreal"],"experimental":False})
    print(cid,t)
json.dump(concepts,open("data/concepts.json","w"),indent=1)
