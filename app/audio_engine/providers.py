"""Provider interfaces for narration and sound generation."""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path

@dataclass
class AudioResult:
    path: Path
    provider: str
    duration_seconds: float | None = None

class SpeechProvider:
    provider_name = "abstract"
    def synthesize(self, text: str, output_path: Path, voice_id: str | None = None) -> AudioResult:
        raise NotImplementedError

class VoiceCloneProvider(SpeechProvider):
    """Voice cloning must only be used with the speaker's informed permission."""
    def synthesize(self, text: str, output_path: Path, voice_id: str | None = None) -> AudioResult:
        raise NotImplementedError("Connect an authorized voice model provider.")
