"""Configuration. All secrets come from environment variables (or a local, git-ignored .env)."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
BRAND_DIR = ROOT / "brand"
OUTPUT_DIR = Path(os.environ.get("RZ_OUTPUT_DIR", ROOT / "output"))
DB_PATH = Path(os.environ.get("RZ_DB_PATH", OUTPUT_DIR / "rulezero.db"))

FONT_CANDIDATES = {
    "display": ["/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
                "/usr/share/fonts/opentype/inter/Inter-Black.otf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    "bold": ["/usr/share/fonts/opentype/inter/Inter-Bold.otf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    "regular": ["/usr/share/fonts/opentype/inter/Inter-Regular.otf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
}


def _load_dotenv() -> None:
    env = ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_dotenv()


def font(kind: str = "bold") -> str | None:
    override = os.environ.get(f"RZ_FONT_{kind.upper()}")
    if override and Path(override).exists():
        return override
    for p in FONT_CANDIDATES.get(kind, []):
        if Path(p).exists():
            return p
    return None


@dataclass
class Settings:
    llm_provider: str = field(default_factory=lambda: os.environ.get("RZ_LLM_PROVIDER", "auto"))
    anthropic_model: str = field(default_factory=lambda: os.environ.get("RZ_ANTHROPIC_MODEL", "claude-sonnet-5-5"))
    openai_model: str = field(default_factory=lambda: os.environ.get("RZ_OPENAI_MODEL", "gpt-4o-mini"))
    tts_provider: str = field(default_factory=lambda: os.environ.get("RZ_TTS_PROVIDER", "auto"))
    elevenlabs_voice_id: str = field(default_factory=lambda: os.environ.get("ELEVENLABS_VOICE_ID", ""))
    openai_tts_voice: str = field(default_factory=lambda: os.environ.get("RZ_OPENAI_TTS_VOICE", "onyx"))
    image_provider: str = field(default_factory=lambda: os.environ.get("RZ_IMAGE_PROVIDER", "auto"))
    video_provider: str = field(default_factory=lambda: os.environ.get("RZ_VIDEO_PROVIDER", "local"))
    width: int = 1080
    height: int = 1920
    fps: int = 30

    @staticmethod
    def key(name: str) -> str | None:
        v = os.environ.get(name)
        return v or None


settings = Settings()
