"""Real API integrations. Endpoints follow each vendor's public REST documentation.
These are only constructed when the corresponding key is present in the environment."""
from __future__ import annotations

import base64
import json
from pathlib import Path

import requests

from ..config import settings
from .base import ImageProvider, LLMProvider, ProviderUnavailable, TTSProvider

TIMEOUT = 120


def _need(name: str) -> str:
    v = settings.key(name)
    if not v:
        raise ProviderUnavailable(f"{name} is not set — see CONFIGURATION.md")
    return v


class AnthropicLLM(LLMProvider):
    name = "anthropic"

    def __init__(self):
        self.api_key = _need("ANTHROPIC_API_KEY")

    def complete(self, system, prompt, max_tokens=2000):
        r = requests.post("https://api.anthropic.com/v1/messages", timeout=TIMEOUT, headers={
            "x-api-key": self.api_key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
            json={"model": settings.anthropic_model, "max_tokens": max_tokens, "system": system,
                  "messages": [{"role": "user", "content": prompt}]})
        r.raise_for_status()
        return "".join(b.get("text", "") for b in r.json()["content"])


class OpenAILLM(LLMProvider):
    name = "openai"

    def __init__(self):
        self.api_key = _need("OPENAI_API_KEY")

    def complete(self, system, prompt, max_tokens=2000):
        r = requests.post("https://api.openai.com/v1/chat/completions", timeout=TIMEOUT,
                          headers={"Authorization": f"Bearer {self.api_key}"},
                          json={"model": settings.openai_model, "max_tokens": max_tokens,
                                "messages": [{"role": "system", "content": system},
                                             {"role": "user", "content": prompt}]})
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]


# Voice-direction presets: calm (mystery), urgent (survival), emotional, playful (dark comedy)
EL_STYLE = {"calm": (0.55, 0.75, 0.15), "urgent": (0.35, 0.8, 0.45),
            "emotional": (0.4, 0.8, 0.35), "playful": (0.45, 0.75, 0.5)}


class ElevenLabsTTS(TTSProvider):
    name = "elevenlabs"

    def __init__(self):
        self.api_key = _need("ELEVENLABS_API_KEY")
        if not settings.elevenlabs_voice_id:
            raise ProviderUnavailable("ELEVENLABS_VOICE_ID is not set — pick a neutral international English voice")

    def synthesize(self, text, out, style="calm"):
        stab, sim, sty = EL_STYLE.get(style, EL_STYLE["calm"])
        r = requests.post(
            f"https://api.elevenlabs.io/v1/text-to-speech/{settings.elevenlabs_voice_id}",
            timeout=TIMEOUT, headers={"xi-api-key": self.api_key, "accept": "audio/mpeg"},
            json={"text": text, "model_id": "eleven_multilingual_v2",
                  "voice_settings": {"stability": stab, "similarity_boost": sim, "style": sty}})
        r.raise_for_status()
        out = Path(out).with_suffix(".mp3")
        out.write_bytes(r.content)
        return out


class OpenAITTS(TTSProvider):
    name = "openai-tts"

    def __init__(self):
        self.api_key = _need("OPENAI_API_KEY")

    def synthesize(self, text, out, style="calm"):
        r = requests.post("https://api.openai.com/v1/audio/speech", timeout=TIMEOUT,
                          headers={"Authorization": f"Bearer {self.api_key}"},
                          json={"model": "gpt-4o-mini-tts", "voice": settings.openai_tts_voice, "input": text,
                                "instructions": f"Neutral international English accent, cinematic, {style} delivery."})
        r.raise_for_status()
        out = Path(out).with_suffix(".mp3")
        out.write_bytes(r.content)
        return out


class OpenAIImage(ImageProvider):
    name = "openai-image"

    def __init__(self):
        self.api_key = _need("OPENAI_API_KEY")

    def generate(self, prompt, out, scene=None):
        r = requests.post("https://api.openai.com/v1/images/generations", timeout=TIMEOUT * 2,
                          headers={"Authorization": f"Bearer {self.api_key}"},
                          json={"model": "gpt-image-1", "prompt": prompt, "size": "1024x1536", "n": 1})
        r.raise_for_status()
        out = Path(out).with_suffix(".png")
        out.write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
        return out


def parse_json(text: str):
    """Extract the first JSON object/array from an LLM response."""
    start = min([i for i in (text.find("{"), text.find("[")) if i >= 0], default=-1)
    if start < 0:
        raise ValueError("no JSON in response")
    end = max(text.rfind("}"), text.rfind("]"))
    return json.loads(text[start:end + 1])
