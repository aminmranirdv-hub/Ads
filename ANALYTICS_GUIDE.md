# Analytics Guide

## Getting real data in
TikTok Studio → Analytics → per-video view. Record each video **24h and 72h** after posting (the latest snapshot per `video_id` is used):
- CSV: fill `data/analytics/template.csv`, then run `rz analytics import file.csv`
- one row: `rz analytics add --video_id 7312… --concept_id RZ001 --views 12000 --likes 900 --comments 80 --shares 120 --avg_watch_time 17.5 --duration 35 --completion_rate 0.31 --profile_visits 210 --new_followers 64 --category A --hook_type curiosity`
- dashboard → Performance → *Record real performance*

Development only: `rz analytics mock` inserts **fake** rows marked `is_mock=1`. Reports, recommendations and the dashboard ignore them unless explicitly included, and the dashboard shows a warning banner when they are.

## Formulas
- Follower conversion % = new followers ÷ views × 100
- Followers per 1,000 views = new followers ÷ views × 1,000
- Share rate % = shares ÷ views × 100
- Engagement rate % = (likes + comments + shares) ÷ views × 100
- Watch ratio = average watch time ÷ duration

## Daily report
`rz analytics report` gives: best and weakest video, best hook type, best category, best duration range, best follower conversion, breakdowns, and the **recommended next 4**.
- Videos under 300 views aren't judged; their rates are noise.
- Weak videos are compared only with videos in the **same duration bucket**. Causes are phrased as *possible* (for example, "watch ratio well below comparable videos → possible weak hook"), never as proven.

## Acting on results
- **Outlier** (≥2× median views): `rz variations RZ0xx` gives 3 new original concepts reusing its *structure* (LLM required for finished concepts).
- **Recommender** (`rz recommend`): starts from the concept score, adds weight for the proven category and hook type and for shared elements with outliers, and applies a diversity penalty so the 4 picks don't all feel the same.
- Flexible calendar slots (days 3–6 and 9) should be swapped for recommender picks once real data exists.

## Interpreting carefully
Posting time, the For You page's test batches and audience overlap all vary. Compare similar formats and lengths over several videos before changing strategy. Day-by-day decisions are hypotheses to test, not conclusions.
