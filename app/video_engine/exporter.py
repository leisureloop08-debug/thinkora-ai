"""FFmpeg export boundary for rendered scene clips."""
from __future__ import annotations
from pathlib import Path
import shutil

class FFmpegExporter:
    def __init__(self, executable: str | None = None) -> None:
        self.executable = executable or shutil.which("ffmpeg")

    def is_available(self) -> bool:
        return bool(self.executable)

    def assemble(self, clips: list[Path], output_path: Path) -> Path:
        if not self.is_available():
            raise RuntimeError("FFmpeg was not found. Install FFmpeg and add it to PATH.")
        if not clips:
            raise ValueError("At least one rendered clip is required.")
        raise NotImplementedError("Clip assembly follows implementation of the Blender render pipeline.")
