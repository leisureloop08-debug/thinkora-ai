# Getting Started on Windows 11

## Requirements
- Python 3.10 or newer
- Windows 11
- 8 GB RAM is sufficient for the desktop and storyboard stages
- Blender and FFmpeg are optional for this starter build

## Run
1. Install Python from python.org and enable Add Python to PATH.
2. Install Git for Windows.
3. Clone the repository: git clone https://github.com/leisureloop08-debug/thinkora-ai.git
4. Open the repository folder in Terminal.
5. Run run_windows.bat, or create a virtual environment, install requirements.txt and run python main.py.
6. In Script, enter a project name and narration, then choose Generate scene breakdown.
7. Review the scenes in Storyboard and use Save project.

If PowerShell blocks environment activation, run Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass in that terminal.

## Hardware note
Do not download large AI models yet. First verify the application and storyboard workflow. An 8 GB RAM laptop with integrated graphics is not a realistic target for heavy local video diffusion or high-sample cinematic rendering.
