# QWIZLORA Autopilot — runbook for each publishing slot

Slots (US Eastern): **8:00 AM · 12:30 PM · 7:30 PM**. A scheduled task fires ~15 min before each slot and follows this file.

## 1. Pick the episode
- `publish_log.csv` lists what has been published (id, slot time UTC, platform post IDs).
- If a rendered episode in `out/` is not in the log yet, publish it (oldest id first).
- Otherwise create the next one (step 2).

## 2. Create a new episode (`episodes/epNNN.json`, next number)
- Same JSON shape as `episodes/ep001.json`: 8 levels; options 3 (or exactly ["TRUE","FALSE"] for a true/false level); `answer` = index; `explain` ≤ 70 chars; question ≤ 60 chars.
- Rotate the theme by episode number (mod 6): 0 Science & Space · 1 Geography & Countries · 2 History · 3 Animals & Nature · 4 Everyday Knowledge & Food · 5 Language, Words & Pop-culture-safe trivia (no brand logos, no living celebrities' private info).
- Difficulty: L1–3 easy, L4–6 medium, L7 hard, L8 surprising discussion question. Exactly 1 TRUE/FALSE level (L6).
- US-relevant first, understandable in UK/CA/AU/NZ. Family-friendly.
- **Fact-check:** every answer must be a well-established fact with exactly one correct option. If there is any dispute (e.g. number of continents, "tallest" with definition issues), drop the question. Never repeat a question already used in `episodes/` (grep before saving).
- Title: `<hook> 🧠 <Theme> Quiz | QWIZLORA` (≤ 70 chars), e.g. "Only Experts Reach Level 8 🧠 Animal Quiz | QWIZLORA".
- Render: `qwizlora/render/produce.sh qwizlora/episodes/epNNN.json` (~5 min). Check 3 frames (t=11, 44, 76) by extracting with ffmpeg and viewing them.

## 3. Commit & push
Commit episode JSON + mp4 to branch `claude/qwizlora-brand-episodes-hfcau9`, push. Public video URL:
`https://raw.githubusercontent.com/aminmranirdv-hub/ads/claude/qwizlora-brand-episodes-hfcau9/qwizlora/out/QWIZLORA_EPNNN.mp4`
Verify with `curl -sI` that it returns 200 before publishing.

## 4. Publish (Zapier) — ALWAYS pass these exact IDs (other brands share the logins)
- **YouTube** `youtube_upload_video`, connection_id `0268214b-c72e-80b7-afca-f2bd6aaa64f2` (channel QwizLora UCmk4z-mPiqceXVDwbSdlrWQ). title = episode title (add `#Shorts`), description = YouTube text below, privacy_status public, made_for_kids false, tags quiz,trivia,shorts,general knowledge,qwizlora, default_language en.
- **Facebook** `facebook_pages_create_page_video`, page `1494209243780841` (QwizLora), source = URL, title, description = Facebook text.
- **Instagram** `instagram_for_business_publish_video`, connection_id `0299424e-8a10-897d-9e0f-dea40c2be76c`, instagramPageId `17841441042641536` (@qwizlora), video = URL, caption = Instagram text.
- Before each write, confirm the account ID matches the table above; if it doesn't, stop and do not post.

Caption templates (replace THEME / HOOK):
- YouTube: `8 levels. Each one harder. HOOK Keep score and tell us your level in the comments! New QWIZLORA challenge 3x a day. THINK. PLAY. PROVE IT. #quiz #trivia #shorts #THEMEtag`
- Facebook: `How far can you get? 🧠 8 levels of THEME, each harder than the last. Share your score in the comments and tag the smartest person you know! #quiz #trivia #brainteaser #qwizlora`
- Instagram: `8 questions. One champion. 🏆 THEME edition. Keep score and comment your level 👇 Save this to challenge a friend. THINK. PLAY. PROVE IT. #quiz #trivia #triviatime #quiztime #funfacts #qwizlora`

## 5. Log & report
Append `id,slot_utc,youtube_id,facebook_id,instagram_id,status` to `publish_log.csv`, commit, push. If any platform failed, log `failed:<platform>:<short reason>` and do not retry more than once.
