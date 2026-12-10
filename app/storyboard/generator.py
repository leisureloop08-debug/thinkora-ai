"""Deterministic first-pass storyboard generator."""
from __future__ import annotations
from typing import Any

def generate_storyboard(script: str, analysis: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    analysis = analysis or {}
    sentences = analysis.get("sentences") or [s.strip() for s in script.split(".") if s.strip()]
    scenes = []
    for index, sentence in enumerate(sentences, start=1):
        title = sentence[:48].strip()
        if len(sentence) > 48:
            title = title.rsplit(" ", 1)[0] + "…"
        scenes.append({
            "scene_number": index,
            "title": title or f"Scene {index}",
            "narration": sentence,
            "visual_direction": f"Create an original 3D visual that communicates: {sentence}",
            "camera": "Wide establishing shot; gentle cinematic push-in",
            "duration_seconds": max(3, round(len(sentence.split()) / 2.4, 1) + 1),
            "status": "draft"
        })
    return scenes
