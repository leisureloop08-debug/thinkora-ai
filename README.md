# Thinkora AI — 3D Animated Video Studio

Thinkora AI is a local-first studio for creating original cinematic 3D animated storytelling videos. The intended workflow is script → storyboard → 3D scenes → character animation → narration and sound → editing → MP4 export.

This project aims to be a real production tool, not a generic prompt-to-video wrapper. Its visual direction is original cinematic 3D storytelling; it must not copy another creator's characters, branding, or specific videos.

## Current working foundation

- Windows desktop application built with PySide6.
- Script input and offline sentence-level scene breakdown.
- First-pass storyboard with narration, visual direction, camera suggestion and duration.
- Save and reopen portable Thinkora project JSON files.
- Modular integration boundaries for Blender, speech providers and FFmpeg.
- Starter automated tests.

The current storyboard generator is deliberately a lightweight heuristic. It is not yet a trained or connected AI model, and the app does not yet render complete videos.

## Quick start — Windows 11

1. Install Python 3.10+ and Git for Windows.
2. Clone this repository.
3. Open the repository folder in Terminal.
4. Run the included run_windows.bat file.
5. In the app, enter a project name and script, then select Generate scene breakdown.
6. Review the storyboard and save the project.

Detailed steps: docs/GETTING_STARTED_WINDOWS.md.

## Product architecture

- Desktop experience: PySide6.
- Project files: versioned JSON.
- Script intelligence: replaceable local or remote model adapter.
- 3D production: Blender automation and reusable original assets.
- Audio: pluggable local TTS and consent-based voice cloning.
- Editing: FFmpeg assembly, subtitles, sound design and export.
- Future hosted product: accounts, project sync and GPU render workers.

See docs/ARCHITECTURE.md and docs/ROADMAP.md.

## Hardware expectations

The first milestone is designed to run on a Windows laptop with 8 GB RAM and integrated graphics. This is enough for the UI and storyboard stage. Heavy local video models and high-quality 3D rendering will require substantially stronger hardware or a remote GPU worker. Do not download large model weights until the lightweight application is verified.

## Privacy and licensing

User scripts, voice recordings, generated media, model weights and secrets must not be committed. Voice cloning must only be used with the speaker's informed permission. Review model, asset, music and sound-effect licenses before commercial integration. No open-source license has been selected yet; see LICENSE-DECISION.md.

## Development

Install dependencies with pip install -r requirements.txt. Run tests with pytest. Keep tests independent of Blender, GPU hardware and network services wherever possible.
