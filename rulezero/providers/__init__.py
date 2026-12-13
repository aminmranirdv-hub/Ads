"""Provider interfaces. Each capability has an abstract base, real HTTP implementations that are
only used when their API key is configured, and a clearly-labelled offline fallback."""
from .registry import get_llm, get_tts, get_image, get_video, status  # noqa: F401
