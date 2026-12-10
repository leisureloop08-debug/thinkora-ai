# Thinkora AI — 3D Animated Video Studio

Thinkora AI is a local-first creative studio for producing cinematic, 3D animated storytelling videos from scripts. Its planned workflow combines script analysis, storyboards, reusable 3D assets, Blender-based scene generation, narration, sound design, subtitles, and final video assembly.

> The first release is a lightweight desktop foundation. Advanced generation features will be added in small, testable stages. This project does not promise high-end local rendering on low-memory hardware.

## Product principles

- **3D scenes first:** build scenes, characters, cameras, lighting, and animation rather than relying on generic prompt-to-video clips.
- **Local-first:** keep project files and voice recordings on the user's device by default.
- **Modular:** make external AI services optional adapters, not mandatory dependencies.
- **Progressive hardware support:** begin with simple scenes and preview-quality renders, then support stronger GPUs and render servers later.
- **Original creative identity:** use broad genre inspiration, not copied videos, characters, branding, or signature elements.

## Planned pipeline

1. Script input and analysis
2. Storyboard and shot planning
3. Character, prop, and environment selection
4. Procedural 3D scene construction in Blender
5. Camera, lighting, and animation
6. Narration, sound effects, and music
7. Subtitle generation and timing
8. FFmpeg-based editing and MP4 export

Both vertical (9:16) and horizontal (16:9) output are planned.

## Current status

**Milestone 0 — repository foundation.** The current code is only a desktop application shell. The generation pipeline is not implemented yet.

## Requirements

- Windows 11, macOS, or Linux
- Python 3.11+
- 8 GB RAM can run the starter UI; complex 3D work will need simplified assets and low preview settings
- Blender and FFmpeg will be optional external tools in later milestones

## Setup

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

## Project layout

```text
app/
  core/       application services and project models
  ui/         desktop interface
  engines/    future script, storyboard, 3D, voice, audio, and video engines
tests/
assets/        small, licensed source assets only
docs/          architecture and development notes
main.py
```

## Privacy and repository hygiene

Do not commit voice recordings, generated media, API keys, local project files, downloaded model weights, or large binary assets. These are excluded in `.gitignore`. Only use voice cloning with the speaker's explicit permission.

## Roadmap

- [x] Create the initial Python project foundation
- [ ] Build and test the desktop shell
- [ ] Add local project save/load
- [ ] Add script-to-scene breakdown
- [ ] Add Blender discovery and a tiny procedural test scene
- [ ] Add narration and audio timeline
- [ ] Add subtitle and FFmpeg export pipeline
- [ ] Add reusable character and environment libraries
- [ ] Evaluate optional local AI models and external provider adapters

## License

No open-source license has been selected yet. All rights reserved by default until a license is added.
