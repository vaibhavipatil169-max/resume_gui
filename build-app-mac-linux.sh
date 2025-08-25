#!/usr/bin/env bash
set -e
python3 -m venv .venv || true
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt pyinstaller
pyinstaller --windowed --onefile --name ResumeGUI resume_gui.py
echo "Build complete. Find the app in dist/ResumeGUI (or ResumeGUI.app on macOS)."
