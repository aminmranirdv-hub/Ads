# RULE ZERO — Visual & Sound Identity Guide

**Positioning:** an original fiction universe where every episode is one impossible rule.
**Bio (TikTok, 80 chars):** `Every world has one impossible rule.` ⏎ `Would you survive? 🔴 Original fiction.`

## Logo & mark
- **The Broken Ring:** a signal-red zero with a gap at the top right, plus a bone-white dot in the centre. A rule (the circle) that can be broken once (the gap). The dot is the viewer.
- Files: `brand/logo.png` (horizontal lockup, transparent), `brand/profile.png` (1080², profile picture, reads at 40px), `brand/pinned_cover.png` (9:16 cover for the intro pin). Regenerate with `python -m rulezero brand`.
- Clear space = half the ring's radius. Never recolour the ring, add gradients, or rotate it.

## Colour palette
| Name | Hex | Use |
|---|---|---|
| Void Black | `#0B0B10` | Backgrounds, shadows (70%+ of every frame) |
| Bone | `#EDE6D6` | Captions, skin highlights, main text |
| Signal Red | `#E5242B` | The rule itself: rule cards, counters, the mark. **Only one red element per frame.** |
| Cold Teal | `#3FA7A3` | Mystery / melancholy accent |
| Amber | `#F2A93B` | Warmth, memory, love, payoff scenes |
| Muted Violet | `#5C46A0` | Surreal / dark-comedy accent |

Each scene has **one** accent colour, chosen by mood (`production.MOOD_ACCENT`).

## Lighting
- One motivated light source per shot, hard falloff, deep blacks. Practical lights (lamps, phone screens, windows) preferred.
- Emotional payoff scenes shift from cold to warm light; the twist lands with a light change.

## Camera language
- Default: **slow push-in** (tension). Pull-out = revelation / loneliness. Locked-off top-down = rules and objects.
- No shaky handheld except POV survival episodes. No more than one camera move per shot. Hard cuts only.
- Subject on the vertical centre line, eyes at upper third. Keep the bottom 30% and right 15% free of key detail (TikTok UI).

## Character design
- Grounded, real-world wardrobe, with one signature detail per character (Mara's red wrist thread, the Clerk's hidden face). See `data/characters.json`.
- Every image/video prompt injects the character's full lock string, so appearances stay consistent. Generate a 3-view reference sheet per character first (front, profile, three-quarter), then use it as an image reference in your video tool.

## Environment design
- Ordinary places altered by one impossible element (a counter above a head, a flock of birds, a glowing vial). Not sci-fi cities, not random landscapes.

## Typography
- **Inter Black** (display, captions), **Inter Bold** (UI). Open-licence (SIL OFL).
- **Rule card:** white Inter Black on a signal-red box, top third, appears on the hook and on key numbers.
- **Captions:** bone, all caps, 76px, 6px black outline, max 4 words per chunk, lower-middle safe zone (620px from the bottom).

## Episode formats
- **Title:** `RULE ZERO #NN — <Title>`
- **Caption:** `<The rule.> <The question.> 🔴 Fictional story.` plus `#rulezero #fiction` and 2 category tags plus `#storytime #aiart`
- **End screen (1.5s):** void background, centred lockup. Spoken/written line: *"Every world has one rule."*
- **Pinned comment:** `Rule #NN: <rule> — <question>`

## Sound identity
- **RULE ZERO sting:** a low sub hit (48Hz) with a pink-noise transient, at the hook and at the end card (`SynthAmbience.impact`).
- **Bed:** a brown-noise room plus a low drone tuned by mood (urgent 55Hz, dread 41Hz, warm 65Hz). It is generated, so it's fully original. Ducked to −10dB under the voice.
- **Voice:** a neutral international English narrator. Calm for mystery, urgent for survival, emotional for psychological stories, playful for dark comedy (`voice_style` per script).
- Silence right before the twist line. No copyrighted music. For music, use original tracks you own or have licensed.

## Pinned videos
1. **Intro:** "Every world has one impossible rule. I build them. You decide if you'd survive." It shows rapid flashes of 6 rules on red cards and ends with "Follow. Tomorrow's rule is worse."
2. **Best-performing episode** after day 4 (replaces placeholder RZ001 The Lie Tax).
3. **The Clerk: File a Rule** (RZ037). It invites the audience into the universe.
