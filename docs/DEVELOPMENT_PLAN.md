# Development Plan

## Milestone 0 — foundation
- Python desktop entry point and minimal PySide6 shell
- Keep dependencies small so the app can be installed on an 8 GB RAM Windows laptop
- Exclude private recordings, generated media, secrets, and model weights from Git

## Milestone 1 — project management
- Create, name, save, reopen, and close video projects
- Store project metadata in a versioned JSON format
- Keep each project's source script, scene plan, and export settings together

## Milestone 2 — script and storyboard
- Parse a script into scenes and shots
- Let the user review and edit every scene before generation
- Store character and environment references for continuity

## Milestone 3 — Blender integration
- Detect a locally installed Blender executable
- Generate a tiny procedural scene through Blender's Python interface
- Start with low-poly objects, simple lighting, and preview renders
- Do not require a dedicated GPU for the first smoke test

## Milestone 4 — audio and final assembly
- Add narration provider interface; local TTS and authorized voice cloning are optional modules
- Add sound cue and subtitle timelines
- Use FFmpeg for final assembly and MP4 export

## Milestone 5 — advanced generation
- Add reusable character rigs, environments, camera presets, and animation templates
- Evaluate local AI models against the user's hardware limits
- Add optional external provider adapters with explicit user consent and cost visibility

## Engineering constraints
- Keep the core workflow deterministic and debuggable.
- Do not upload voice recordings or project media without clear user action.
- Never store API keys in source control.
- Track model licenses and asset provenance before bundling anything.
- Make vertical 9:16 and horizontal 16:9 export profiles first-class settings.
