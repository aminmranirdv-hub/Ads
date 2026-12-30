# ZOOM OUT: 30-day operating plan

## Brand
- **Name:** ZOOM OUT. **Tagline:** "The world, to scale." **Proposed handle:** @zoomout.toscale (or the closest available on each platform)
- **Look:** deep-space navy background, drifting starfield, cyan headline number, yellow karaoke captions, procedural circles/bars. Every video opens on a familiar thing and ends on a mind-bending number.
- **Voice:** calm male narrator (Piper "ryan", offline), short sentences, and the twist line always last.
- **Series:** To Scale #N · Number Shock · Deep Ocean · Time Machine

## Audience
English-speaking, ages 14–35, curious scrollers (fans of space/ocean/science-fact content), mainly in the US, UK, CA, AU and IN. They watch for a "whoa" moment and share to say "you have to see this."

## Monetization requirements (as known end of 2026; re-verify in each dashboard)
| Platform | Program | Requirement | Time from zero |
|---|---|---|---|
| YouTube | YPP lower tier (memberships, Super Thanks) | 500 subs + 3 uploads/90d + 3M Shorts views/90d | 45–90 days |
| YouTube | YPP ads | 1k subs + 10M Shorts views/90d OR 4k long-form watch hours | 60–120 days |
| Facebook | Content Monetization | invite/eligibility via Professional Mode | unpredictable |
| TikTok | Creator Rewards | 10k followers, 100k views/30d, videos over 1 min, age 18+ | 60+ days |
| Instagram | gifts/bonuses | limited and invite-based | n/a |
**Primary target:** YouTube (Shorts for reach + weekly long-form compilations for watch hours). Facebook is secondary.

## Production system (built, in repo)
`tools/render_short.py`: JSON script → narrated, captioned 1080x1920 MP4 in about 1 min of compute.
Pipeline: idea → fact-check (sources noted in the script) → JSON → render → QA frames → publish → log metrics.

## Cadence
- **Days 1–3:** 3 videos/day
- **Days 4–10:** 4 videos/day (test hook style, 15s vs 30s vs 55s, with or without "???" fake-out)
- **Day 11+:** 5 videos/day of the winners + 1 long-form per week

## Hard limitation: publishing
I cannot create accounts myself. Sign-up needs a phone/email that you own plus CAPTCHA, and the platforms forbid automated account creation. Once you create the 4 accounts and give API access, publishing and analytics run autonomously from here (see `03-first-7-days.md` → permissions).
