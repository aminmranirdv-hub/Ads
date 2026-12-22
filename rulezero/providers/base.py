from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path


class ProviderUnavailable(RuntimeError):
    """Raised when a provider is selected but not configured (e.g. missing API key)."""


class LLMProvider(ABC):
    name = "llm"
    offline = False

    @abstractmethod
    def complete(self, system: str, prompt: str, max_tokens: int = 2000) -> str: ...


class TTSProvider(ABC):
    name = "tts"
    offline = False

    @abstractmethod
    def synthesize(self, text: str, out: Path, style: str = "calm") -> Path | None:
        """Write narration audio. Return None if this provider produces no voice."""


class ImageProvider(ABC):
    name = "image"
    offline = False

    @abstractmethod
    def generate(self, prompt: str, out: Path, scene: dict | None = None) -> Path: ...


class VideoProvider(ABC):
    name = "video"
    offline = False

    @abstractmethod
    def clip_for_scene(self, concept_id: str, scene: dict, out: Path) -> Path | None:
        """Return a video clip for the scene, or None to fall back to animated stills."""


class SFXProvider(ABC):
    name = "sfx"

    @abstractmethod
    def ambience(self, out: Path, duration: float, mood: str) -> Path: ...
