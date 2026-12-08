@echo off
title Build pyHogwarts Executable
echo ==========================================
echo   Setting up and building pyHogwarts...
echo ==========================================

:: 1. Check if Python is installed; if not, install via winget
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python not found. Attempting to install Python via winget...
    winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
    if %errorlevel% neq 0 (
        echo Automatic installation failed. Please install Python manually from https://python.org
        pause
        exit /b 1
    )
    echo Python installed! Please close this window and run build.bat again so PATH updates.
    pause
    exit /b 0
)

:: 2. Upgrade pip and install PyInstaller (csv, time, queue, and os are built into Python)
echo Installing PyInstaller...
python -m pip install --upgrade pip
python -m pip install pyinstaller

:: 3. Build the standalone .exe with custom icon
echo Building pyHogwarts.exe...
python -m PyInstaller --onefile --windowed --icon=app_icon.ico --name="pyHogwarts" main.py

echo.
echo ==========================================
echo   Done! Your app is in the "dist" folder.
echo ==========================================
pause
