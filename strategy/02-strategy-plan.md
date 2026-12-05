# The Punchline Lab: 30-day plan

## 1. Niche
Original 25–45s **twist-ending micro-stories, punchline facts and 1-line riddles**. Language: English (global; core audience US/UK/CA/IN/PH).

## 2. Target audience
Ages 16–34, on their phones and scrolling. They like dark-ish humor, "wait for it" content and short fiction (fans of Twilight Zone, two-sentence horror, Black Mirror).
Watch motive: "I need to see how it ends." Share motive: "tag someone who'd fall for this."

## 3. Brand identity
- **Name:** The Punchline Lab. **Tagline:** "Every story has a punchline."
- **Visual:** black background, one bold yellow (#FFD400) highlight word per line, white sans-serif text, a lab-flask emoji ⚗️ as the logo mark. The last frame always shows "⚗️ TWIST #N".
- **Voice:** deadpan narrator with calm delivery. The twist lands in the last 3 seconds, followed by a silent 1s loop point.
- **Series:** `Twist #N` (stories), `Punchline Facts` (true facts), `Lab Riddle` (answer pinned in comments; drives engagement).

## 4. Strategic reasoning
- **Closest to monetization:** YouTube. The YPP lower tier needs 500 subs + 3 public uploads in 90 days + 3M Shorts views in 90 days. The full tier needs 1,000 subs + 10M Shorts views in 90 days, or 4,000 watch hours. *(Thresholds as I know them as of late 2026; re-verify in YouTube Studio → Earn.)*
- **Facebook Content Monetization** is invite/eligibility based and Reels from a Page can qualify. I'll check the Page's Monetization tab once data exists (I can't read it through the current API scopes).
- **TikTok Creator Rewards** needs 10k followers + 100k views/30 days + videos over 1 min. Unlikely in 30 days, so TikTok is used for reach.
- **Instagram:** no native ad payout. It's for audience and brand building, with gifts/subscriptions later.
- Honest view: starting from 4 subscribers, **full monetization within 30 days is unlikely.** Realistic goal: a breakout Short or two, 500+ subs, and the YPP lower tier within 60–90 days if one format catches on.

## 5. Production pipeline (repeatable, about $0 per video)
1. Write the script (hook in under 2s, twist in the last 3s) → `content/batch-NN/scripts.md`
2. Render locally: `tools/render_short.py` (ffmpeg + PIL kinetic text, 1080x1920, burned-in captions)
3. Optional narration: ElevenLabs TTS (low credits, one take) or text-only with a music bed
4. Publish: YouTube Short + FB Reel + IG Reel + TikTok (caption and hashtags adapted per platform)
5. Daily: pull analytics → `reports/daily/YYYY-MM-DD.md`

## 6. Cadence
Days 1–3: 3/day · Days 4–10: 4/day (test hooks/lengths) · Day 11+: scale the winners to 5/day and kill the bottom 50%.

## 7. KPIs (not just views)
Average % viewed (target above 85%), swipe-away rate, subs per 1k views (target above 2), shares per 1k views, comments on riddles.
