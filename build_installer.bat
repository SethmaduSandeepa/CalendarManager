@echo off
REM Build script for Calendar Manager Windows Installer
REM This script automates the entire build process

setlocal enabledelayedexpansion

echo.
echo ================================================================================
echo   Calendar Manager - Windows Installer Build Script
echo ================================================================================
echo.

REM Set directory
cd /d "%~dp0"
set APP_DIR=%cd%

REM Check if PyInstaller is installed
echo [1/4] Checking PyInstaller installation...
python -c "import PyInstaller" >nul 2>&1
if errorlevel 1 (
    echo ERROR: PyInstaller is not installed.
    echo Please install it with: pip install pyinstaller
    echo.
    pause
    exit /b 1
)
echo [✓] PyInstaller is installed

REM Check if Inno Setup is installed
echo.
echo [2/4] Checking Inno Setup installation...
if not exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
    if not exist "C:\Program Files\Inno Setup 6\ISCC.exe" (
        echo ERROR: Inno Setup 6 is not installed.
        echo Please download and install from: https://jrsoftware.org/isdl.php
        echo.
        pause
        exit /b 1
    ) else (
        set INNO_PATH=C:\Program Files\Inno Setup 6\ISCC.exe
    )
) else (
    set INNO_PATH=C:\Program Files (x86)\Inno Setup 6\ISCC.exe
)
echo [✓] Inno Setup is installed

REM Build standalone executable
echo.
echo [3/4] Building standalone executable with PyInstaller...
echo This may take a few minutes...
pyinstaller CalendarManager.spec --distpath dist --buildpath build

if errorlevel 1 (
    echo ERROR: PyInstaller build failed
    pause
    exit /b 1
)
echo [✓] Executable created successfully

REM Create installer directory if it doesn't exist
if not exist "installer" mkdir installer

REM Build installer
echo.
echo [4/4] Creating Windows installer with Inno Setup...
"!INNO_PATH!" CalendarManager.iss

if errorlevel 1 (
    echo ERROR: Inno Setup build failed
    pause
    exit /b 1
)

echo.
echo ================================================================================
echo   BUILD COMPLETE!
echo ================================================================================
echo.
echo Installer created at: %APP_DIR%\installer\CalendarManagerSetup.exe
echo.
echo Next steps:
echo  1. Test the installer on your system
echo  2. Distribute CalendarManagerSetup.exe to other computers
echo  3. Users can run the .exe to install Calendar Manager
echo.
echo ================================================================================
echo.
pause
