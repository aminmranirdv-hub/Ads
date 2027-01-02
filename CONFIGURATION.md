# Configuration

All settings come from environment variables or a git-ignored `.env`. **Keys are never written to code, logs, the database or videos.** `python -m rulezero status` shows which provider each capability uses.

## External services
| Capability | Service | Variables | Endpoint used | Without it |
|---|---|---|---|---|
| Language model (concepts, scripts) | Anthropic | `ANTHROPIC_API_KEY`, `RZ_ANTHROPIC_MODEL` (default `claude-sonnet-5-5`) | `POST api.anthropic.com/v1/messages` | Offline combinatorial engine writes **draft** concepts and script skeletons, tagged `offline-draft` / `offline-skeleton` for human writing |
| Language model (alt.) | OpenAI | `OPENAI_API_KEY`, `RZ_OPENAI_MODEL` | `POST api.openai.com/v1/chat/completions` | as above |
| Narration (TTS) | ElevenLabs | `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID` (choose a neutral international English voice) | `POST api.elevenlabs.io/v1/text-to-speech/{voice}` | Silent: no voice, subtitles carry the story |
| Narration (alt.) | OpenAI TTS | `OPENAI_API_KEY`, `RZ_OPENAI_TTS_VOICE` | `POST api.openai.com/v1/audio/speech` | as above |
| Images | OpenAI Images (`gpt-image-1`) | `OPENAI_API_KEY` | `POST api.openai.com/v1/images/generations` | Procedural storyboard frames (labelled) |
| Video clips | Any tool (Veo, Kling, Runway, Seedance…) | none: manual import | — | Animated stills (Ken Burns) |
| Sound design | Built-in FFmpeg synthesis | none | — | always available |

Selectors: `RZ_LLM_PROVIDER` (`auto|anthropic|openai|none`), `RZ_TTS_PROVIDER` (`auto|elevenlabs|openai|none`), `RZ_IMAGE_PROVIDER` (`auto|openai|procedural`). `auto` uses the first configured provider.

Paths: `RZ_OUTPUT_DIR` (default `output/`), `RZ_DB_PATH` (default `output/rulezero.db`).

## Importing assets from other tools
- **Narration:** `assets/voice/<concept_id>.mp3` (or `.wav`/`.m4a`). It is used ahead of any TTS provider, and scenes are **retimed to the narrator's real pauses** so cuts, captions and voice stay in sync. Narrator: American male voice **"Ra McQueen – Cinematic Narrator"** (`ELEVENLABS_VOICE_ID=BC4NS8v47Nx7XkOSLEK7`, model `eleven_multilingual_v2`). Earlier takes in the owner's own voice are archived in `assets/voice/amine_moroccan/`. Write numbers in words in the TTS text (e.g. "twenty-five").
- Video: `assets/clips/<concept_id>/<NN>.mp4` (scene number, 2 digits). It is cropped to 9:16 and trimmed or looped to scene length.
- Stills: `assets/images/<concept_id>/<NN>.png`.
Use `python -m rulezero prompts <id>` to get the exact image and video prompts, with character locks, for each scene.

## Adding a provider
Subclass the relevant base in `rulezero/providers/base.py` (`LLMProvider.complete`, `TTSProvider.synthesize`, `ImageProvider.generate`, `VideoProvider.clip_for_scene`) and register it in `providers/registry.py`. Raise `ProviderUnavailable` when credentials are missing so the fallback chain works.

## Publishing
No TikTok publishing integration is included. TikTok's Content Posting API requires an approved developer app and the account owner's OAuth consent. Until that exists, post manually from `output/episodes/<id>/metadata.json` and turn on TikTok's AI-generated content label.
