# QWIZLORA Autopilot — runbook for each publishing slot

Slots (US Eastern): **8:00 AM · 12:30 PM · 7:30 PM**. A scheduled task fires ~15 min before each slot and follows this file.

## 1. Pick the episode
- `publish_log.csv` lists what has been published (id, slot time UTC, platform post IDs).
- If a rendered episode in `out/` is not in the log yet, publish it (oldest id first).
- Otherwise create the next one (step 2).

## 2. Create a new episode (`episodes/epNNN.json`, next number)
- Same JSON shape as `episodes/ep001.json`: **5 levels (fast format, since EP009: no intro, question on screen from frame 1, 3 s countdown, ~35 s; titles must make no unverifiable claims like "only 3% get this")**; options 3 (or exactly ["TRUE","FALSE"] for a true/false level); `answer` = index; `explain` ≤ 70 chars; question ≤ 60 chars.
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
- **Facebook** `facebook_pages_create_page_video`, connection_id `022a1139-b5c7-82c8-b104-2dae1e2a6de9`, page `1494209243780841` (QwizLora), source = URL, title, description = Facebook text.
- **Instagram** `instagram_for_business_publish_video`, connection_id `0200aceb-6f8c-8e08-a12c-3eeecb5145d9`, instagramPageId `17841441042641536` (@qwizlora), video = URL, caption = Instagram text.
  - If it errors with "Video is still processing", do NOT call it again. Instead: POST `https://graph.facebook.com/v19.0/17841441042641536/media` (query media_type=REELS, video_url, caption) via `instagram_for_business_make_api_mutating_request`, poll GET `/<container_id>?fields=status_code` every ~60 s (up to 10 min) until FINISHED, then POST `/17841441042641536/media_publish?creation_id=<container_id>`. Then GET `/17841441042641536/media` to confirm exactly one new post.
- Before each write, confirm the account ID matches the table above; if it doesn't, stop and do not post.

Caption templates (replace THEME / HOOK):
- YouTube: `5 questions, 3 seconds each. HOOK Comment your score! New QWIZLORA challenge every day. THINK. PLAY. PROVE IT. #quiz #trivia #shorts #THEMEtag`
- Facebook: `How far can you get? 🧠 5 quick questions of THEME, each harder than the last. Share your score in the comments and tag the smartest person you know! #quiz #trivia #brainteaser #qwizlora`
- Instagram: `5 questions. 3 seconds each. 🏆 THEME edition. Keep score and comment your level 👇 Save this to challenge a friend. THINK. PLAY. PROVE IT. #quiz #trivia #triviatime #quiztime #funfacts #qwizlora`

## 5. Log & report
Append `id,slot_utc,youtube_id,facebook_id,instagram_id,status` to `publish_log.csv`, commit, push. If any platform failed, log `failed:<platform>:<short reason>` and do not retry more than once.

---
# Long-form YouTube episodes (2 per week: Wednesday 6:00 PM ET, Saturday 1:00 PM ET)

1. Next id = highest `episodes/long_LNNN.json` + 1. Same JSON shape as `episodes/long_L001.json`: 4 rounds × 10 questions (exactly one TRUE/FALSE per round, at position 6), difficulty rising inside each round, last question of each round a surprising "discussion" fact.
2. Rotate the format by id (mod 4): 0 General Knowledge (4 mixed rounds) · 1 Geography & Countries (Capitals, Flags-described-in-words, Landmarks, Wonders) · 2 Science & Nature · 3 USA vs UK vs Canada vs Australia (one round per country, culture/history/geography; respectful, no stereotypes).
3. Same fact-check and no-repeat rules as Shorts (grep all `episodes/`). Questions ≤ 60 chars, explanations ≤ 70 chars.
4. Title ≤ 70 chars, curiosity-driven, no false claims (e.g. "50-Question Geography Quiz 🌍 Can You Beat 40? | QWIZLORA"). Set `thumb_text`, `thumb_sub`, `thumb_badge` (≤ 20 chars).
5. Render: `qwizlora/render/produce_long.sh qwizlora/episodes/long_LNNN.json`. Inspect frames at t=15, 100, 400 and the thumbnail.
6. Commit + push; verify raw URLs for the mp4 and `_thumb.jpg` return 200.
7. Publish **YouTube only** (`youtube_upload_video`, connection `0268214b-c72e-80b7-afca-f2bd6aaa64f2`): title, thumbnail = thumb URL, privacy public, made_for_kids false, default_language en, category Entertainment if available, description below with chapters (compute each round's start: intro 10 s, round card 4 s, 14.5 s per question):
```
40 questions, 4 rounds, one final score. Keep count and tell us your result in the comments! 🧠

0:00 Intro
<m:ss> Round 1 – <name>
<m:ss> Round 2 – <name>
<m:ss> Round 3 – <name>
<m:ss> Round 4 – <name>
<m:ss> Final score

New QWIZLORA Shorts 3x a day and full quizzes every Wednesday & Saturday.
THINK. PLAY. PROVE IT.
#quiz #trivia #generalknowledge #qwizlora
```
8. Log a row `LNNN,slot_utc,youtube_id,,,long` in `publish_log.csv`, push.

---
# Picture posts (4 per day, ~8:50 AM, 1:50 PM, 4:50 PM, 8:50 PM ET) — Facebook + Instagram only

1. Next card = first `cards/CNNN.json` whose id is not in `publish_log.csv`. If none is left, write 4 new cards (next ids): rotate kind QUIZ / TRUE OR FALSE / QUIZ / QUIZ and category Geography, Science, History, Animals, Food, Language, Space, Sports-rules (no logos, no living people's private info). Same fact-check and no-repeat rules as videos (grep `episodes/` and `cards/`). Question ≤ 55 chars, explain ≤ 60 chars.
2. Render: `python3 qwizlora/render/render_card.py qwizlora/cards/CNNN.json qwizlora/out/cards/CNNN` → post ONLY `_q.jpg` (the question). **Never post the answer image or reveal the answer** in the picture or caption — viewers answer in the comments. Delete `_a.jpg`. View the image, commit, push, check the raw URL returns 200.
3. **Instagram** single photo: use the raw Graph container route (POST /17841441042641536/media with image_url + caption, then media_publish) — `instagram_for_business_publish_photo_s` keeps failing with "Media Not Found" (connection `0200aceb-6f8c-8e08-a12c-3eeecb5145d9`, account `17841441042641536`) with only the `_q.jpg` URL. Caption: `<QUESTION> 🤔 Comment A, B or C (or TRUE/FALSE) in the comments 👇 Follow @qwizlora for daily quizzes. THINK. PLAY. PROVE IT. #quiz #trivia #quiztime #<category> #qwizlora`
4. **Facebook**: `facebook_pages_create_page_photo` (connection `022a1139-b5c7-82c8-b104-2dae1e2a6de9`, page `1494209243780841`) with only the `_q.jpg` URL, description: `<QUESTION> 🤔 Comment your answer below 👇 #quiz #trivia #qwizlora`
5. Log `CNNN,slot_utc,,facebook_id,instagram_id,picture` and push.


## Schedule change (2026-12-24, user approved)
- YouTube: 2 Shorts a day only, at 12:30 PM and 7:30 PM ET. The 8:00 AM ET slot posts the Short to Facebook + Instagram only (not YouTube).
- New channel hits daily upload limits (429/throttled): if refused, schedule one retry next morning and log it.
