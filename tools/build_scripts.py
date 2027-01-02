"""Authoring helper: writes the first 10 fully developed scripts to data/scripts/*.json.
Every script follows Hook (0-2s) → Conflict (2-8s) → Escalation (8-20s) → Twist (20-35s) → Interaction."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "scripts"
OUT.mkdir(parents=True, exist_ok=True)


def S(phase, t0, t1, narration, text, shot, setting, action, camera, mood, motif="", figures=1, chars=(), sfx=""):
    return dict(phase=phase, start=t0, end=t1, narration=narration, on_screen_text=text,
                visual=dict(shot=shot, setting=setting, action=action, camera=camera, mood=mood,
                            motif=motif, figures=figures, characters=list(chars)), sfx=sfx)


SCRIPTS = {
"RZ001": dict(voice_style="calm", characters=["elias"], scenes=[
  S("hook", 0, 2.5, "In this world, every lie removes one year from your life.", "EVERY LIE = −1 YEAR",
    "extreme close-up", "dim hotel bathroom", "a white floating number '58' above a man's head flickers", "slow push-in", "mystery", "counter", 1, ["elias"], "low impact hit"),
  S("conflict", 2.5, 8, "Elias is getting married in an hour. He's rehearsing his vows.", "",
    "medium shot", "hotel bathroom mirror, warm bulb lights", "Elias holds a crumpled vow card, practising to his reflection", "static, slight handheld breathing", "warm", "mirror", 1, ["elias"], "room tone, distant church bells"),
  S("escalation", 8, 16, "'You're the most beautiful woman I've ever seen.' Fifty-seven. 'I've never doubted us.' Fifty-five.", "57… 55…",
    "over-the-shoulder into mirror", "same mirror", "with each line the counter drops; Elias's hand starts shaking", "slow push-in on counter", "dread", "counter", 1, ["elias"], "tick per number drop"),
  S("escalation", 16, 23, "He crosses out line after line. Forty-nine years left. One sentence remains.", "49",
    "insert shot", "vow card on marble sink", "pen strikes through every line except the last", "top-down, locked", "dread", "counter", 0, [], "pen scratch, heartbeat"),
  S("twist", 23, 31, "'I'll love you forever.' He waits. The number doesn't move. It's the only thing he's said today that was true.", "49",
    "close-up", "mirror", "Elias reads the last line; the counter stays still; he exhales and almost laughs", "slow pull-out", "warm", "counter", 1, ["elias"], "silence, then soft swell"),
  S("question", 31, 35, "Would you still say 'I'm fine'?", "WOULD YOU STILL SAY 'I'M FINE'?",
    "wide", "empty bathroom, counter hanging in the air", "Elias leaves; his number glows alone in the mirror", "static", "mystery", "counter", 0, [], "RULE ZERO sting")]),

"RZ005": dict(voice_style="emotional", characters=["aurel"], scenes=[
  S("hook", 0, 2.5, "Everyone is born with a fixed number of words. When they're gone, you're silent forever.", "YOUR WORDS ARE LIMITED",
    "extreme close-up", "kitchen table", "an old man's lips pressed shut; a small counter '1' glows on his notebook", "slow push-in", "mystery", "number", 1, ["aurel"], "low impact hit"),
  S("conflict", 2.5, 9, "Grandpa Aurel has barely spoken in sixty years. Birthdays. Weddings. Funerals. Nothing.", "",
    "montage of medium shots", "family celebrations through the decades", "Aurel sits silent at every table while everyone talks around him", "slow lateral dolly", "melancholy", "", 3, ["aurel"], "muffled party chatter"),
  S("escalation", 9, 17, "His family decided he simply didn't care. His daughter stopped inviting him.", "",
    "medium shot", "empty kitchen, rain on the window", "Aurel alone, opening a pocket notebook where every page is crossed out", "static", "melancholy", "", 1, ["aurel"], "rain"),
  S("escalation", 17, 23, "Then the phone rings. A baby boy. Born twenty minutes ago.", "",
    "close-up", "hospital corridor", "Aurel walking fast, out of breath, notebook in hand", "handheld follow", "urgent", "", 1, ["aurel"], "heartbeat, footsteps"),
  S("twist", 23, 32, "He'd been saving one word for sixty years. He leans over the crib and spends it: 'Tomas.' The boy's name.", "'TOMAS.'",
    "close-up two-shot", "hospital nursery, warm window light", "Aurel whispers to the newborn; the counter on his notebook turns to 0", "slow push-in", "warm", "number", 2, ["aurel"], "silence, single piano note"),
  S("question", 32, 35, "What would you save your last word for?", "WHAT WOULD YOU SAVE YOUR LAST WORD FOR?",
    "wide", "nursery", "the notebook lies open on the windowsill, last page reading 'Tomas'", "static", "warm", "", 0, [], "RULE ZERO sting")]),

"RZ006": dict(voice_style="playful", characters=["pip"], scenes=[
  S("hook", 0, 2, "In this town, every secret you keep makes you heavier.", "SECRETS HAVE WEIGHT",
    "wide", "small-town main street", "the mayor is carried to work on a forklift", "static wide", "surreal", "", 2, [], "forklift beep"),
  S("conflict", 2, 8, "The mayor needs a forklift. The priest can't climb his own stairs. The bank manager hasn't left his chair since 2014.", "",
    "quick medium shots", "town hall steps, church, bank", "three people straining under their own weight", "snap zooms", "surreal", "", 1, [], "creaking floorboards, comedic thud"),
  S("escalation", 8, 16, "And then there's Pip. Pip weighs four kilos. Pip floats a little when he laughs.", "PIP: 4 KG",
    "medium shot", "sunny square", "Pip in a yellow raincoat, feet hovering above the cobblestones, laughing", "slow tilt up", "warm", "", 1, ["pip"], "wind chimes"),
  S("escalation", 16, 22, "Everyone loves Pip. Everyone trusts Pip. Nobody ever tells Pip anything.", "",
    "over-the-shoulder", "café terrace", "neighbours stop whispering as Pip walks past, smiling politely", "slow dolly", "mystery", "", 3, ["pip"], "conversation cuts to silence"),
  S("twist", 22, 30, "On the windiest day of the year, Pip floats away. Nobody even knew his address.", "",
    "extreme wide", "sky above the town", "a tiny yellow figure drifting above rooftops like a lost balloon", "slow crane up", "surreal", "", 1, ["pip"], "wind, a lone kazoo-like note"),
  S("question", 30, 33, "How much would you weigh?", "HOW MUCH WOULD YOU WEIGH?",
    "wide", "empty square", "a single yellow button falls from the sky", "static", "warm", "", 0, [], "RULE ZERO sting")]),

"RZ014": dict(voice_style="emotional", characters=["oskar", "captain"], scenes=[
  S("hook", 0, 2.5, "If nobody says your name for seven days, you disappear.", "7 DAYS WITHOUT YOUR NAME",
    "close-up", "dim flat", "an old man's hand flickers translucent", "slow push-in", "mystery", "", 1, ["oskar"], "low impact hit"),
  S("conflict", 2.5, 9, "Oskar has no family. No friends. No phone. Somehow, he's survived forty years.", "",
    "medium wide", "cluttered one-room flat, green lamp", "Oskar making tea for one; a calendar with no circled dates", "static", "melancholy", "", 1, ["oskar"], "kettle, clock tick"),
  S("escalation", 9, 15, "Every morning at seven, Captain says it. 'Oskar.' That's the whole conversation.", "'OSKAR.'",
    "close-up", "brass birdcage by the window", "the grey parrot tilts its head and squawks his name", "locked", "warm", "", 1, ["captain"], "parrot call"),
  S("escalation", 15, 23, "Today, Captain is sick. Day one, silent. Day four, Oskar's hands go clear. Day six, he can see the floor through his feet.", "DAY 6",
    "medium shot", "flat at night", "Oskar sitting by the cage, his body fading to transparency", "slow pull-out", "dread", "clock", 1, ["oskar", "captain"], "heartbeat slowing"),
  S("twist", 23, 32, "On the seventh morning there's a knock. The girl from downstairs: 'Mr. Oskar? Your bird used to wake me up. Is he okay?'", "'MR. OSKAR?'",
    "two-shot through doorway", "stairwell, morning light", "a young neighbour at the door; Oskar solidifies as she says his name", "slow push-in", "warm", "", 2, ["oskar"], "door knock, warm swell"),
  S("question", 32, 35, "Who says your name every day?", "WHO SAYS YOUR NAME EVERY DAY?",
    "wide", "window", "Captain on the cage, feathers ruffled but alive", "static", "warm", "", 0, ["captain"], "RULE ZERO sting")]),

"RZ021": dict(voice_style="calm", characters=["daniel"], scenes=[
  S("hook", 0, 2.5, "At 25, everyone gets one message from their future self. Four words.", "4 WORDS FROM THE FUTURE",
    "extreme close-up", "dark bedroom", "a phone screen lights up: 'Message from: You (2036)'", "locked", "mystery", "", 0, [], "notification chime, low hit"),
  S("conflict", 2.5, 8, "Daniel's message says: 'Don't answer her call.'", "'DON'T ANSWER HER CALL.'",
    "close-up", "bedroom, blue phone glow", "Daniel reading, confused", "slow push-in", "mystery", "", 1, ["daniel"], "room tone"),
  S("escalation", 8, 15, "That night, his mother calls. Twice. Three times. He stares at the screen. He listens to his future self.", "MUM — 3 MISSED CALLS",
    "insert + medium", "bedroom", "the phone vibrating on the bed; Daniel's hand hovering, then pulling back", "handheld", "dread", "", 1, ["daniel"], "vibration buzz, heartbeat"),
  S("escalation", 15, 21, "In the morning, the hospital calls instead.", "",
    "wide", "hospital corridor, dawn", "Daniel sliding down a wall, phone loose in his hand", "slow pull-out", "melancholy", "", 1, ["daniel"], "distant monitor beep"),
  S("twist", 21, 31, "Ten years later, it's his turn to send the message. He finally understands. He never listens to advice. He types: 'Don't answer her call.' Because it was always meant to make him pick up.", "SEND?",
    "close-up", "same bedroom, ten years older", "older Daniel, greying temples, thumb over 'send'", "slow push-in", "melancholy", "", 1, ["daniel"], "single piano note"),
  S("question", 31, 35, "What four words would you send?", "WHAT 4 WORDS WOULD YOU SEND?",
    "extreme close-up", "phone screen", "cursor blinking", "locked", "mystery", "", 0, [], "RULE ZERO sting")]),

"RZ012": dict(voice_style="emotional", characters=["lin", "kai"], scenes=[
  S("hook", 0, 2.5, "Everyone is born with 1,000 sunrises. After the last one, you live in permanent night.", "1,000 SUNRISES. THEN NIGHT.",
    "wide", "city at dawn", "light sweeping across rooftops; every person has a small glowing number on their wrist", "time-lapse", "warm", "number", 2, [], "low impact hit"),
  S("conflict", 2.5, 9, "Kai is nine. He's noticed something. His mum never goes outside before noon.", "",
    "medium shot", "kitchen at dawn", "Kai at the window in the sun; Lin standing just outside the light", "static", "warm", "", 2, ["kai", "lin"], "birds, kettle"),
  S("escalation", 9, 16, "'I just like the dark,' she says. Every single morning.", "'I JUST LIKE THE DARK.'",
    "close-up", "hallway shadow", "Lin smiling, half her face in darkness", "slow push-in", "melancholy", "", 1, ["lin"], "soft drone"),
  S("escalation", 16, 23, "On his tenth birthday, Kai checks his wrist. He should have six hundred left. He has nine hundred and ninety.", "990",
    "insert", "kitchen table, birthday cake", "Kai's wrist counter glowing, he frowns at it", "locked", "mystery", "number", 1, ["kai"], "tick"),
  S("twist", 23, 32, "His mum ran out years ago. Every morning she stayed in the dark, she gave him her sunrise.", "",
    "wide", "the doorway at dawn", "Kai pulls Lin by the hand into the sunlight; only he is lit, she stays in shadow", "slow pull-out", "warm", "", 2, ["kai", "lin"], "swell, then silence"),
  S("question", 32, 35, "Who would you give your sunrises to?", "WHO WOULD YOU GIVE YOUR SUNRISES TO?",
    "extreme wide", "sunrise over the city", "one window stays dark", "static", "warm", "", 0, [], "RULE ZERO sting")]),

"RZ031": dict(voice_style="urgent", characters=[], scenes=[
  S("hook", 0, 2, "Three doors. Ten seconds. You must choose.", "10 SECONDS. 3 DOORS.",
    "wide", "endless white corridor", "three identical black doors; a red timer '10' above them", "slow push-in", "urgent", "door", 0, [], "alarm pulse"),
  S("conflict", 2, 7, "Door one: home. Door two: your best day ever — forever.", "1: HOME   2: BEST DAY, FOREVER",
    "close-up pans", "doors 1 and 2", "warm light leaks under door 1; golden glow under door 2", "whip pan", "urgent", "door", 0, [], "ticking"),
  S("escalation", 7, 13, "Door three: the person you lost. But you can never come back.", "3: THE PERSON YOU LOST",
    "close-up", "door 3", "a hand print fogs the inside of the door's tiny window", "slow push-in", "dread", "door", 0, [], "ticking accelerates, heartbeat"),
  S("escalation", 13, 20, "Five. Four. Three.", "5… 4… 3…",
    "POV", "corridor", "camera drifts between doors as the timer burns down", "handheld POV", "urgent", "clock", 0, [], "ticks, breath"),
  S("twist", 20, 28, "Here's the catch nobody tells you: whoever is behind door three gets the same ten seconds. They're choosing too.", "THEY'RE CHOOSING TOO.",
    "reverse angle", "the other side of door 3", "a silhouette on the other side, hand on the handle, timer reading 3", "slow push-in", "dread", "door", 1, [], "timer stops, silence"),
  S("question", 28, 32, "Which door do you choose? One, two, or three?", "1, 2 OR 3? COMMENT.",
    "wide", "corridor", "all three doors begin to open by a crack", "static", "mystery", "door", 0, [], "RULE ZERO sting")]),

"RZ013": dict(voice_style="playful", characters=["bartholomew"], scenes=[
  S("hook", 0, 2.5, "Once every four years, the dead get to vote.", "THE DEAD CAN VOTE",
    "wide", "foggy cemetery, campaign banners on headstones", "a ballot box on a grave", "slow push-in", "surreal", "", 0, [], "low impact hit, organ chord"),
  S("conflict", 2.5, 9, "So candidates campaign where it matters. Fresher flowers. Quieter lawnmowers. Free moss removal.", "FREE MOSS REMOVAL",
    "medium shots", "cemetery", "a politician in a suit handing out flyers to headstones", "snap zoom", "surreal", "", 1, [], "megaphone, crow caw"),
  S("escalation", 9, 17, "The polls are tied. Fifty-fifty. It all comes down to one grave.", "50% — 50%",
    "insert", "election-night TV graphic in a pub", "the whole pub staring at a TV showing a headstone", "locked", "mystery", "", 3, [], "crowd murmur"),
  S("escalation", 17, 23, "Bartholomew Crane. Died 1826. Inscription: 'He disagreed.'", "B. CRANE 1771–1826 — 'HE DISAGREED'",
    "close-up", "mossy headstone", "a translucent ghost in a top hat rises, arms crossed", "slow tilt up", "surreal", "", 1, ["bartholomew"], "ghostly whoosh"),
  S("twist", 23, 30, "He reads both candidates' promises. Takes a long, dead breath. And votes for himself.", "WINNER: B. CRANE",
    "medium shot", "voting booth among graves", "the ghost stamps his own name; TV shows him winning", "static", "surreal", "", 1, ["bartholomew"], "stamp thud, tiny fanfare"),
  S("question", 30, 33, "Who would your ancestors vote for?", "WHO WOULD YOUR ANCESTORS VOTE FOR?",
    "wide", "cemetery at dawn", "a 'CRANE 2028' banner flapping", "static", "mystery", "", 0, [], "RULE ZERO sting")]),

"RZ037": dict(voice_style="calm", characters=["clerk"], scenes=[
  S("hook", 0, 2.5, "Every night, somewhere, a new rule is stamped onto the world.", "SOMEONE WRITES THE RULES",
    "extreme close-up", "grey office, single green lamp", "a brass stamp lifts from a red ink pad", "slow push-in", "mystery", "", 0, ["clerk"], "stamp thud"),
  S("conflict", 2.5, 9, "The one who stamps them is called the Clerk. Nobody has seen his face.", "THE CLERK",
    "medium wide", "endless filing cabinets", "a tall thin figure in a grey suit, face lost in hat-shadow, sorting cards", "slow lateral dolly", "mystery", "", 1, ["clerk"], "paper rustle, clock tick"),
  S("escalation", 9, 16, "Every rule you've seen on this channel came from his desk. Tonight he has two cards left.", "",
    "top-down", "the desk", "two cards slide into frame side by side, face down", "locked top-down", "mystery", "", 0, ["clerk"], "card slide"),
  S("escalation", 16, 24, "Card A: Everyone hears their own thoughts out loud for one hour a day. Card B: Every hug you give, you can never get back.", "A: THOUGHTS OUT LOUD   B: HUGS RUN OUT",
    "insert", "desk", "cards flip; the Clerk's long fingers hover between them", "slow push-in", "dread", "", 0, ["clerk"], "two soft hits"),
  S("twist", 24, 30, "He looks up — at you. 'You decide,' he says. And the stamp waits.", "'YOU DECIDE.'",
    "low angle", "office", "the stamp hangs in mid-air, glowing red", "slow push-in, freeze", "dread", "", 1, ["clerk"], "silence, held note"),
  S("question", 30, 34, "Comment A or B. The rule with the most votes becomes the next episode.", "A OR B? COMMENT.",
    "wide", "office", "the lamp flickers off", "static", "mystery", "", 0, [], "RULE ZERO sting")]),

"RZ003": dict(voice_style="emotional", characters=["ada", "june"], scenes=[
  S("hook", 0, 2.5, "You can buy any memory — but only by selling one of yours.", "BUY A MEMORY. SELL A MEMORY.",
    "extreme close-up", "dim market stall", "glass vials of glowing memories on velvet", "slow lateral dolly", "warm", "glass", 0, [], "glass chime, low hit"),
  S("conflict", 2.5, 8, "Ada has never seen the ocean. The memory costs more than she has.", "",
    "medium shot", "memory market at night", "Ada staring at a vial glowing ocean-blue", "static", "warm", "glass", 1, ["ada"], "market murmur"),
  S("escalation", 8, 15, "So she sells the only thing she has that's worth enough: the sound of her mother's voice.", "",
    "close-up", "trader's counter", "Ada hands over an amber vial; her face goes blank for a second", "slow push-in", "melancholy", "glass", 1, ["ada"], "vial clink, sharp silence"),
  S("escalation", 15, 22, "She sees the ocean. It's beautiful. And she can't remember why she ever cried at her mother's phone calls.", "",
    "wide", "beach at dusk", "Ada standing at the shoreline, waves glowing", "slow crane up", "melancholy", "", 1, ["ada"], "waves"),
  S("twist", 22, 31, "Across town, an old woman uncorks an amber vial. June forgot her own voice to dementia years ago. She's been saving to buy it back.", "",
    "medium close", "small flat, lamplight", "June opens Ada's vial, amber light on her face, she starts humming", "slow push-in", "warm", "glass", 1, ["june"], "a woman humming softly"),
  S("question", 31, 35, "Which memory would you never sell?", "WHICH MEMORY WOULD YOU NEVER SELL?",
    "extreme close-up", "June's hands", "the empty vial on the table, still faintly glowing", "static", "warm", "glass", 0, [], "RULE ZERO sting")]),
}

concepts = {c["id"]: c for c in json.loads((OUT.parent / "concepts.json").read_text())}
for cid, s in SCRIPTS.items():
    c = concepts[cid]
    for i, sc in enumerate(s["scenes"], 1):
        sc["n"] = i
    doc = {"concept_id": cid, "title": c["title"], "rule": c["rule"], "category": c["category"],
           "hook_type": c["hook_type"], "duration": s["scenes"][-1]["end"], **s, "status": "scripted"}
    (OUT / f"{cid}.json").write_text(json.dumps(doc, indent=2))
print("wrote", len(SCRIPTS), "scripts")
