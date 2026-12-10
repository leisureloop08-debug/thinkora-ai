# Thinkora AI Architecture

## Product goal
A creator-facing studio for original cinematic 3D animated storytelling. The core workflow is script → storyboard → 3D scenes → animation → narration and sound → edit → export. This is not a generic prompt-to-video wrapper.

## Current implementation
- PySide6 desktop shell with Script, Storyboard and Production tabs.
- Offline heuristic script segmentation and first-pass storyboard generation.
- Versioned JSON project save/open.
- Adapter boundaries for Blender, speech providers and FFmpeg.

## Planned modular layers
1. Experience: desktop first; web product after the generation pipeline stabilizes.
2. Project domain: portable project JSON, scene metadata, asset references and export settings.
3. Creative intelligence: script parsing, pacing, shot suggestions and character/environment breakdown.
4. 3D engine: Blender automation, reusable rigs, procedural environments, camera and lighting presets.
5. Audio: local TTS, consent-based voice cloning, sound effects and music.
6. Post-production: FFmpeg assembly, transitions, audio mix and subtitles.
7. Provider adapters: optional external model services.

## Hardware-aware development
The initial target is a Windows 11 laptop with 8 GB RAM and integrated AMD graphics. Keep planning lightweight. Begin Blender tests with simple low-poly scenes and low render samples. Large model weights and generated media stay outside Git. High-quality rendering and neural inference may require stronger GPU hardware or remote workers.

## Privacy
Voice cloning only for voices the user owns or has explicit permission to use. API credentials belong in ignored local environment files. Local scripts and recordings remain local unless a remote provider is explicitly configured.
