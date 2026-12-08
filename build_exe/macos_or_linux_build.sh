#!/usr/bin/env bash
set -e

echo "=========================================="
echo "  Setting up and building pyHogwarts..."
echo "=========================================="

# 1. Check for Python 3 (and attempt installation if missing)
if ! command -v python3 &> /dev/null; then
    echo "Python 3 not found. Attempting to install..."
    if command -v apt-get &> /dev/null; then
        sudo apt-get update && sudo apt-get install -y python3 python3-pip
    elif command -v brew &> /dev/null; then
        brew install python
    else
        echo "Please install Python 3 manually from https://python.org"
        exit 1
    fi
fi

# 2. Install PyInstaller (csv, time, queue, and os are built into Python)
echo "Installing PyInstaller..."
python3 -m pip install --upgrade pip
python3 -m pip install pyinstaller

# 3. Build the standalone executable with custom icon
echo "Building pyHogwarts..."
python3 -m PyInstaller --onefile --windowed --icon=app_icon.ico --name="pyHogwarts" main.py

echo ""
echo "=========================================="
echo "  Done! Your app is in the 'dist' folder."
echo "=========================================="
