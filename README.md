# RULE ZERO Studio

An AI-assisted production studio for **RULE ZERO**, an original English-language fiction series for TikTok (with secondary distribution to YouTube Shorts, Instagram Reels and Facebook Reels).
*Every world has one impossible rule. Would you survive?*

It takes a concept through a script, visual prompts, narration, subtitles and FFmpeg assembly to a 1080×1920 MP4 with publishing metadata. It then records performance and ranks what to make next.

## What's in the box
| Area | Where |
|---|---|
| 40 original concepts, scored (A 20 / B 10 / C 6 / D 4) | `data/concepts.json` |
| First 10 full scripts (scene-by-scene, timed) | `data/scripts/*.json` |
| Reusable characters with consistency locks | `data/characters.json` |
| 10-day calendar, 4 videos a day | `rulezero/calendar.py` → `docs/CALENDAR.md` |
| Brand assets (official logo and banner) and style guide | `brand/` |
| Scoring engine (0–100, 8 criteria) | `rulezero/scoring.py` |
| Generation (LLM, or labelled offline drafts) | `rulezero/generator.py` |
| Prompts, subtitles (SRT/ASS), EDL, metadata | `rulezero/production.py` |
| FFmpeg assembly | `rulezero/assembly.py` |
| Provider interfaces (LLM / TTS / image / video / SFX) | `rulezero/providers/` |
| Analytics and daily report | `rulezero/analytics.py` |
| Recommendation engine | `rulezero/recommend.py` |
| Dashboard (local web UI) | `rulezero/dashboard.py` |
| SQLite content database | `rulezero/db.py` → `output/rulezero.db` |

## Quick start
```bash
pip install -r requirements.txt          # Pillow, requests, pytest; FFmpeg must be on PATH
python -m rulezero init                  # load concepts, scripts, characters, calendar
python -m rulezero status                # which providers are active
python -m rulezero produce RZ001         # → output/episodes/RZ001/RZ001_final.mp4 + production pack
python -m rulezero dashboard             # → http://127.0.0.1:8787
python -m pytest -q                      # tests
```

## Honest status
- **With no API keys**, videos render with **procedural storyboard frames** (labelled on screen), no narration, burned-in subtitles and generated ambience. That's an animatic for checking timing and structure, not finished content. To produce publishable episodes, configure TTS plus image generation, or drop AI-generated clips into `assets/clips/<id>/<scene>.mp4`. See [CONFIGURATION.md](CONFIGURATION.md).
- **Nothing is published automatically.** The studio prepares videos, captions, hashtags and a schedule for the account owner to post by hand (or through an authorised official integration).
- **No performance data exists yet.** `analytics mock` inserts fake rows flagged `is_mock=1`, for development only, and reports exclude them unless `--include-mock` is passed.
- The 10k followers / 1M views targets are goals. The scoring engine is a prioritisation framework, not a virality predictor.

Docs: [INSTALLATION](INSTALLATION.md) · [CONFIGURATION](CONFIGURATION.md) · [CONTENT_WORKFLOW](CONTENT_WORKFLOW.md) · [ANALYTICS_GUIDE](ANALYTICS_GUIDE.md) · [Style guide](brand/STYLE_GUIDE.md) · [Calendar](docs/CALENDAR.md)
