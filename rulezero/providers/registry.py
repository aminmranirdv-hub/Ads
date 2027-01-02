from __future__ import annotations

from ..config import settings
from .base import ProviderUnavailable
from . import http_providers as hp
from . import offline as off


def _first(options):
    errors = []
    for cls in options:
        try:
            return cls()
        except ProviderUnavailable as e:
            errors.append(str(e))
    return None


def get_llm():
    """Returns an LLM provider or None (offline: generator uses its built-in combinatorial engine)."""
    choice = settings.llm_provider
    table = {"anthropic": [hp.AnthropicLLM], "openai": [hp.OpenAILLM], "none": []}
    return _first(table.get(choice, [hp.AnthropicLLM, hp.OpenAILLM]))


def get_tts():
    table = {"elevenlabs": [hp.ElevenLabsTTS], "openai": [hp.OpenAITTS], "none": []}
    return _first(table.get(settings.tts_provider, [hp.ElevenLabsTTS, hp.OpenAITTS])) or off.SilentTTS()


def get_image():
    table = {"openai": [hp.OpenAIImage], "procedural": []}
    return _first(table.get(settings.image_provider, [hp.OpenAIImage])) or off.ProceduralStoryboard()


def get_video():
    return off.LocalClips()


def get_sfx():
    return off.SynthAmbience()


def status() -> dict:
    llm = get_llm()
    return {"llm": llm.name if llm else "offline (built-in combinatorial generator)",
            "tts": get_tts().name, "image": get_image().name, "video": get_video().name,
            "sfx": get_sfx().name}
