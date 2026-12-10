"""Offline script analysis; replaceable by an AI provider later."""
from __future__ import annotations
import re
from typing import Any

def analyze_script(script: str) -> dict[str, Any]:
    text = re.sub(r"\\s+", " ", script).strip()
    if not text:
        raise ValueError("Script cannot be empty.")
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\\s+", text) if s.strip()]
    words = re.findall(r"\\b[\\w'-]+\\b", text)
    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "estimated_narration_seconds": round(len(words) / 2.4, 1),
        "sentences": sentences,
        "method": "offline_heuristic_v1",
        "note": "A first-pass analysis, not an AI-generated creative interpretation."
    }
