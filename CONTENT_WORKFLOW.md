# Content Workflow

```
ideate → score → script → prompts → assets → narration → subtitles → assemble → QA → publish (manual) → measure → recommend
```

1. **Ideate:** `rz generate -n 10 [--steer "more survival, dark comedy"]`. Uses the LLM if configured, otherwise labelled offline drafts that a writer must finish.
2. **Score:** each concept gets 0–100 (hook 20, curiosity 15, emotion 15, originality 15, visual 10, shareability 10, clarity 10, follow 5) with an explanation. Below 70 is rejected unless marked `experimental`. `rz concepts --min 70`. Approve or reject in the dashboard's Concepts tab.
3. **Script:** `rz script RZ0xx` (generate if missing). Every script follows **Hook 0–2s → Conflict 2–8s → Escalation 8–20s → Twist 20–35s → Question**. Rules: state the rule in the first sentence, no greetings or logos, at most 3 spoken words per second, and the story must pay off without needing another episode.
4. **Prompts:** `rz prompts RZ0xx`. Image and video prompts with the brand style prefix, a mood accent colour, the camera move and character lock strings.
5. **Assets:** generate clips or stills in your tool of choice from those prompts, and drop them in `assets/`. Build character reference sheets first.
6. **Produce:** `rz produce RZ0xx`. Writes `output/episodes/RZ0xx/`: `visual_prompts.json`, `subtitles.srt/.ass`, `edl.json`, `narration.txt`, `metadata.json`, `script.json`, `render_log.json` and `RZ0xx_final.mp4`. Use `--pack-only` to skip rendering.
7. **QA checklist:** the rule is readable in under 2 seconds with sound off · captions stay clear of TikTok UI · characters look identical across scenes · narration fits the picture (the render log warns if not) · the AI label is planned · nothing implies the story is real.
8. **Publish (manual):** use `metadata.json` (caption, hashtags, pinned comment, Shorts/Reels variants) at the calendar slot time. Never repost identical videos. No bought engagement, bots or fake comments.
9. **Measure → Recommend:** see ANALYTICS_GUIDE.md.

## Originality rules
Study structure (pacing, hooks), never content. No existing film or TV scenes, franchise characters, other creators' scripts or remakes of viral videos. Every concept must have a distinct rule **and** a distinct twist mechanic. The generator receives the full title list to avoid near-duplicates.

## Mini-series (days 7–8)
Recurring cast: **Mara Voss** and **The Clerk**. Arc: The Clerk: File a Rule (vote) → The Other Door → Choose Who to Forget → Mara's Door: You Decide (vote) → Who Keeps Their Shadow? (vote) → day 10 finale **Rule Zero**. Vote results decide which branch gets scripted. Each episode opens with a one-line recap so new viewers can follow.
