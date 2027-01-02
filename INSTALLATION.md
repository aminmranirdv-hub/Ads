# Installation

**Requirements:** Python 3.10+, FFmpeg built with libass and freetype (`ffmpeg -filters | grep subtitles`), and the Inter font (falls back to DejaVu Sans; override with `RZ_FONT_DISPLAY`, `RZ_FONT_BOLD`, `RZ_FONT_REGULAR`).

```bash
git clone <repo> && cd Ads
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"         # or: pip install -r requirements.txt
# Debian/Ubuntu: sudo apt install ffmpeg fonts-inter     macOS: brew install ffmpeg
cp .env.example .env             # optional: add API keys
python -m rulezero init
python -m pytest -q
```
After `pip install -e .` the `rz` command is available (`rz status`, `rz produce RZ001`).
Rendering a 35-second episode takes about 10–20 seconds of CPU.
