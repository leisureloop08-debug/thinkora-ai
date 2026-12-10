"""Blender integration boundary. Rendering is enabled in a later milestone."""
from __future__ import annotations
from pathlib import Path
import shutil

class BlenderNotConfiguredError(RuntimeError):
    pass

class BlenderAdapter:
    def __init__(self, executable: str | None = None) -> None:
        self.executable = executable or shutil.which("blender")

    def is_available(self) -> bool:
        return bool(self.executable)

    def render_scene(self, scene_file: Path, output_file: Path) -> Path:
        if not self.is_available():
            raise BlenderNotConfiguredError("Blender was not found. Install Blender and add it to PATH.")
        raise NotImplementedError("Blender scene automation is the next implementation milestone.")
