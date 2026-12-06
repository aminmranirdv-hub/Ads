# First 10 content ideas
1. ✅ If Earth were a grain of sand, the nearest star would be 3,140 km away (rendered)
2. ✅ Drop Everest into the Mariana Trench (rendered)
3. ✅ How long is a trillion seconds? (rendered)
4. If the Sun were a front door, how big is the biggest star? (UY Scuti / Stephenson 2-18 class)
5. Spend $1M a day since Jesus was born, and you still haven't spent Elon-scale money (use the current published net worth on render day)
6. All humans fit inside a 1 km cube (8.2B people, ~0.07 m³ each, roughly 0.6 km³)
7. A blue whale's heart vs a car
8. If Earth's history were one day, humans show up at 11:58:43 PM
9. Light from the Sun is 8 minutes old; light from Andromeda left before Homo sapiens existed
10. How deep humans have ever dug (Kola borehole, 12.26 km) vs Earth's radius (0.2%)

# 7-day plan
| Day | Posts | Test |
|---|---|---|
| 1 | #1, #2, #3 | baseline |
| 2 | #4, #5, #6 | money vs space topics |
| 3 | #7, #8, #9 | 15s vs 30s |
| 4 | #10 + 3 new | "???" fake-out vs none |
| 5 | 4 | hook as a question vs a statement |
| 6 | 4, incl. sequels to the top performer | sequel lift |
| 7 | 4 + first long-form "Everything to scale" (8 min, built from week's renders) | long-form watch hours |

Per-platform adaptation: YouTube title ends in a curiosity gap, plus #shorts. TikTok gets an on-screen question as the cover. IG: carousel-style cover and 5 hashtags. FB: share prompt ("tag someone who thinks space is small").

# Monetization timeline (honest)
- First 10k-view video: day 5–14
- 1k followers on the best platform: day 20–40
- YPP lower tier: day 45–90
- First revenue: realistically day 45–90; within 30 days only if a video breaks out to millions of views

# Required tools and permissions
✅ Built myself: script → TTS (Piper, offline, free) → procedural visuals → captions → MP4, all in `tools/`.
❗ Needed from you (one-time, about 30 min):
1. Create the 4 new accounts (YouTube channel, TikTok, Instagram Professional, Facebook Page) named "ZOOM OUT".
2. Give API access so I can post: YouTube Data API OAuth client + refresh token (scope youtube.upload, yt-analytics.readonly); Meta app with instagram_content_publish + pages_manage_posts tokens; TikTok Content Posting API app (needs TikTok's audit before public posting; until then posts are private-only).
   Alternative: connect the new accounts to a posting tool already in this session.
3. Store the tokens as environment secrets, never in chat or the repo.
Until then, every video is rendered daily and queued in `content/` with titles and captions ready.
