import json
EPS=[
("RZ053","The House on Channel 9","Channel 9 shows your house. Live. And someone is inside.","mystery","tv",
 "Channel 9 is showing her house. Live.",
 [("hook","At 3 a.m., channel 9 started showing Lena's house. Live.","CHANNEL 9 SHOWS HER HOUSE."),
  ("setup","The camera was in her living room. But there was no camera there.","THERE'S NO CAMERA."),
  ("conflict","On screen, a figure stood behind her couch. She turned around. Nothing.","SOMEONE BEHIND HER."),
  ("escalation","On TV, the figure walked upstairs, toward her bedroom. Toward her.","IT'S COMING UPSTAIRS."),
  ("twist","She unplugged the TV. The screen stayed on. Now it showed her, from inside the room.","THE SCREEN STAYED ON."),
  ("question","Rule Zero. Would you keep watching?","WOULD YOU KEEP WATCHING?")],
 "a young woman named Lena, late twenties, long dark hair, grey hoodie"),
("RZ054","The Price of Tomorrow","A shop sells tomorrow. The price is one memory.","dilemma","shop",
 "A shop sells tomorrow. The price is a memory.",
 [("hook","There's a shop that sells tomorrow. The price is one memory.","IT SELLS TOMORROW."),
  ("setup","Marcus paid with his first birthday party. He saw tomorrow's lottery numbers.","HE SAW THE NUMBERS."),
  ("conflict","He came back every night. Rich. Happy. Forgetting a little more each time.","EVERY NIGHT."),
  ("escalation","One day, a woman cried when she saw him. He didn't know who she was.","WHO IS SHE?"),
  ("twist","The shopkeeper smiled. You sold her last week. She was your wife.","SHE WAS HIS WIFE."),
  ("question","Rule Zero. What memory would you sell?","WHAT WOULD YOU SELL?")],
 "a man named Marcus, mid thirties, short brown hair, beard, dark wool coat"),
("RZ055","The Elevator to Floor Zero","Press zero, and the elevator goes somewhere that isn't in the building.","danger","elevator",
 "There's a button for floor zero. Don't press it.",
 [("hook","Every elevator in the building has a button for floor zero. Nobody presses it.","FLOOR ZERO."),
  ("setup","Jay was late, alone, and curious. He pressed it.","HE PRESSED IT."),
  ("conflict","The elevator dropped for a full minute. The building only had ten floors.","IT KEPT GOING DOWN."),
  ("escalation","The doors opened onto his office. Same desks. Same people. All facing the wall.","ALL FACING THE WALL."),
  ("twist","His own face turned toward him from his chair. And smiled. Your turn to wait.","\"YOUR TURN.\""),
  ("question","Rule Zero. Would you press zero?","WOULD YOU PRESS IT?")],
 "a man named Jay, late twenties, short black hair, white shirt and loose tie"),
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
