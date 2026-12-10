"""Main Thinkora AI workspace."""
from __future__ import annotations
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFileDialog, QHBoxLayout, QLabel, QMainWindow, QMessageBox,
    QPushButton, QSplitter, QTabWidget, QTextEdit, QVBoxLayout, QWidget,
    QListWidget, QListWidgetItem, QLineEdit, QComboBox, QStatusBar
)
from app.project_manager import ProjectManager
from app.script_engine.analyzer import analyze_script
from app.storyboard.generator import generate_storyboard

class MainWindow(QMainWindow):
    """First-release script-to-storyboard desktop workspace."""
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Thinkora AI — Animated Video Studio")
        self.resize(1180, 760)
        self.setMinimumSize(900, 620)
        self.manager = ProjectManager()
        self.current_project = None
        self._build_ui()

    def _build_ui(self) -> None:
        root = QWidget()
        outer = QVBoxLayout(root)
        header = QHBoxLayout()
        brand = QLabel("THINKORA AI")
        brand.setStyleSheet("font-size:22px;font-weight:800;letter-spacing:2px;color:#65d6c4")
        sub = QLabel("3D ANIMATED VIDEO STUDIO")
        sub.setStyleSheet("color:#9ba8b7;font-size:10px;letter-spacing:2px")
        header.addWidget(brand); header.addWidget(sub); header.addStretch()
        for label, callback in [("＋ New project", self.new_project), ("Open project", self.open_project), ("Save project", self.save_project)]:
            button = QPushButton(label)
            button.clicked.connect(callback)
            header.addWidget(button)
        outer.addLayout(header)
        self.tabs = QTabWidget()
        self._build_script_tab()
        self._build_storyboard_tab()
        self._build_pipeline_tab()
        outer.addWidget(self.tabs)
        self.setCentralWidget(root)
        self.setStatusBar(QStatusBar())
        self.setStyleSheet("""
            QMainWindow, QWidget { background:#101720; color:#edf3f7; }
            QTabWidget::pane { border:1px solid #2b3948; border-radius:8px; }
            QTabBar::tab { background:#1a2632; padding:10px 18px; margin-right:3px; }
            QTabBar::tab:selected { background:#25423f; color:#8de8d7; }
            QTextEdit, QLineEdit, QListWidget, QComboBox { background:#17232e; border:1px solid #354657; border-radius:6px; padding:8px; color:#edf3f7; }
            QPushButton { background:#246e67; border:0; border-radius:6px; padding:9px 14px; color:white; font-weight:600; }
            QPushButton:hover { background:#2e8c80; }
            QLabel#muted { color:#a8b6c3; }
        """)

    def _build_script_tab(self) -> None:
        tab = QWidget(); layout = QVBoxLayout(tab)
        heading = QLabel("Start with a story"); heading.setStyleSheet("font-size:24px;font-weight:700")
        hint = QLabel("Paste a script or write a concept. Thinkora will create a first-pass scene plan.")
        hint.setObjectName("muted")
        self.project_name = QLineEdit(); self.project_name.setPlaceholderText("Project name")
        self.format_box = QComboBox(); self.format_box.addItems(["Vertical · 9:16 (Shorts / Reels)", "Horizontal · 16:9 (YouTube)"])
        self.script_editor = QTextEdit()
        self.script_editor.setPlaceholderText("Write or paste your narration / story here…\n\nExample: A tiny robot discovers a mysterious door beneath an abandoned city.")
        self.analyze_button = QPushButton("Generate scene breakdown  →")
        self.analyze_button.clicked.connect(self.create_storyboard)
        row = QHBoxLayout(); row.addWidget(self.project_name, 2); row.addWidget(self.format_box, 1)
        layout.addWidget(heading); layout.addWidget(hint); layout.addLayout(row); layout.addWidget(self.script_editor, 1); layout.addWidget(self.analyze_button)
        self.tabs.addTab(tab, "01  Script")

    def _build_storyboard_tab(self) -> None:
        tab = QWidget(); layout = QVBoxLayout(tab)
        heading = QLabel("Storyboard"); heading.setStyleSheet("font-size:24px;font-weight:700")
        hint = QLabel("Review the generated scenes before connecting the 3D animation engine."); hint.setObjectName("muted")
        splitter = QSplitter(Qt.Orientation.Horizontal)
        self.scene_list = QListWidget(); self.scene_detail = QTextEdit(); self.scene_detail.setReadOnly(True)
        self.scene_list.currentRowChanged.connect(self.show_scene)
        splitter.addWidget(self.scene_list); splitter.addWidget(self.scene_detail); splitter.setSizes([300, 700])
        layout.addWidget(heading); layout.addWidget(hint); layout.addWidget(splitter, 1)
        self.tabs.addTab(tab, "02  Storyboard")

    def _build_pipeline_tab(self) -> None:
        tab = QWidget(); layout = QVBoxLayout(tab)
        heading = QLabel("Production pipeline"); heading.setStyleSheet("font-size:24px;font-weight:700")
        hint = QLabel("Independent engines let each production stage improve without rebuilding the app."); hint.setObjectName("muted")
        layout.addWidget(heading); layout.addWidget(hint)
        stages = [
            ("01", "Script intelligence", "Available · offline scene segmentation"),
            ("02", "Storyboard", "Available · first-pass scene plan"),
            ("03", "3D scene generation", "Next · Blender automation and reusable assets"),
            ("04", "Character animation", "Planned · rigs, motion library and camera blocking"),
            ("05", "Voice and sound", "Planned · local TTS, authorized voice cloning and SFX"),
            ("06", "Edit and export", "Planned · FFmpeg assembly, subtitles and MP4 export"),
        ]
        for number, name, state in stages:
            row = QHBoxLayout()
            n = QLabel(number); n.setStyleSheet("color:#71d8c7;font-size:18px;font-weight:700")
            title = QLabel(name); title.setStyleSheet("font-size:15px;font-weight:700")
            status = QLabel(state); status.setObjectName("muted")
            row.addWidget(n); row.addWidget(title); row.addStretch(); row.addWidget(status)
            layout.addLayout(row)
        layout.addStretch()
        export = QPushButton("Export video (render engine not connected yet)"); export.setEnabled(False)
        layout.addWidget(export)
        self.tabs.addTab(tab, "03  Production")

    def new_project(self) -> None:
        self.project_name.clear(); self.script_editor.clear()
        self.scene_list.clear(); self.scene_detail.clear()
        self.current_project = None; self.tabs.setCurrentIndex(0)
        self.statusBar().showMessage("New project")

    def create_storyboard(self) -> None:
        script = self.script_editor.toPlainText().strip()
        if not script:
            QMessageBox.information(self, "Add a script", "Write or paste a story before generating scenes.")
            return
        analysis = analyze_script(script)
        scenes = generate_storyboard(script, analysis)
        self.current_project = {
            "name": self.project_name.text().strip() or "Untitled Thinkora Project",
            "format": "9:16" if self.format_box.currentIndex() == 0 else "16:9",
            "script": script, "analysis": analysis, "scenes": scenes,
        }
        self.scene_list.clear()
        for scene in scenes:
            QListWidgetItem(f"Scene {scene['scene_number']:02d} · {scene['title']}", self.scene_list)
        if scenes: self.scene_list.setCurrentRow(0)
        self.tabs.setCurrentIndex(1)
        self.statusBar().showMessage(f"Created {len(scenes)} storyboard scenes")

    def show_scene(self, row: int) -> None:
        if not self.current_project or row < 0: return
        scenes = self.current_project.get("scenes", [])
        if row >= len(scenes): return
        scene = scenes[row]
        self.scene_detail.setPlainText(
            f"SCENE {scene['scene_number']:02d}\n\nTITLE\n{scene['title']}\n\n"
            f"NARRATION\n{scene['narration']}\n\nVISUAL DIRECTION\n{scene['visual_direction']}\n\n"
            f"CAMERA\n{scene['camera']}\n\nESTIMATED DURATION\n{scene['duration_seconds']} seconds"
        )

    def save_project(self) -> None:
        if not self.current_project:
            script = self.script_editor.toPlainText().strip()
            if not script:
                QMessageBox.information(self, "Nothing to save", "Enter a script or generate a storyboard first.")
                return
            analysis = analyze_script(script)
            self.current_project = {
                "name": self.project_name.text().strip() or "Untitled Thinkora Project",
                "format": "9:16" if self.format_box.currentIndex() == 0 else "16:9",
                "script": script, "analysis": analysis, "scenes": generate_storyboard(script, analysis),
            }
        path, _ = QFileDialog.getSaveFileName(self, "Save Thinkora project", "project.thinkora.json", "Thinkora Project (*.thinkora.json)")
        if not path: return
        try:
            saved = self.manager.save(self.current_project, Path(path))
            self.statusBar().showMessage(f"Saved project: {saved}")
        except Exception as exc:
            QMessageBox.critical(self, "Save failed", str(exc))

    def open_project(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, "Open Thinkora project", "", "Thinkora Project (*.thinkora.json *.json)")
        if not path: return
        try:
            self.current_project = self.manager.load(Path(path))
            self.project_name.setText(self.current_project.get("name", ""))
            self.script_editor.setPlainText(self.current_project.get("script", ""))
            self.scene_list.clear()
            for scene in self.current_project.get("scenes", []):
                QListWidgetItem(f"Scene {scene['scene_number']:02d} · {scene['title']}", self.scene_list)
            if self.scene_list.count(): self.scene_list.setCurrentRow(0)
            self.tabs.setCurrentIndex(1)
            self.statusBar().showMessage(f"Opened {path}")
        except Exception as exc:
            QMessageBox.critical(self, "Open failed", str(exc))
