# Calendar Manager - Windows Installer Setup Guide

This guide explains how to create a standalone Windows installer for the Calendar Manager application using Inno Setup.

## Prerequisites

Before creating the installer, you need to install the following tools:

### 1. **PyInstaller** (to create standalone .exe)
```bash
pip install pyinstaller
```

### 2. **Inno Setup** (to create the installer)
- Download from: https://jrsoftware.org/isdl.php
- Install with default settings
- Choose "Inno Setup Compiler" during installation

## Step 1: Create Standalone Executable

This step converts your Python application into a standalone Windows .exe file:

```bash
cd e:\calendar_manager
pyinstaller CalendarManager.spec
```

This will create:
- `dist\CalendarManager\CalendarManager.exe` - The main executable
- Supporting files and dependencies in the `dist\CalendarManager` folder

## Step 2: Create the Installer

### Option A: Using Inno Setup GUI (Recommended)

1. Open **Inno Setup Compiler**
2. Go to: **File → Open**
3. Select: `e:\calendar_manager\CalendarManager.iss`
4. Click: **Build → Compile**
5. The installer will be created at: `e:\calendar_manager\installer\CalendarManagerSetup.exe`

### Option B: Using Command Line

```bash
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" "e:\calendar_manager\CalendarManager.iss"
```

## Step 3: Distribution

Once the installer is created, you can:

1. **Share the .exe file** - Just send `CalendarManagerSetup.exe` to users
2. **Users can run it** - Double-click to install
3. **Desktop shortcut** - Created automatically during installation
4. **Start Menu entry** - Added automatically

## Installation Process for End Users

Users can follow these simple steps:

1. Download `CalendarManagerSetup.exe`
2. Double-click to run the installer
3. Follow the installation wizard
4. Choose installation location (default: `C:\Program Files\Calendar Manager`)
5. Select desktop shortcut option (optional)
6. Complete installation

The installer will:
- Copy all files to the installation directory
- Create desktop and Start Menu shortcuts
- Ask about installing Python dependencies
- Create an uninstaller entry in Control Panel

## Important Notes

### Python Requirement
- **If using .exe build**: No Python installation needed (PyInstaller bundles everything)
- **If using batch file**: Python 3.8+ must be installed on target computer

### System Requirements
- Windows 7 or later (32-bit or 64-bit)
- 50 MB free disk space (for PyInstaller build)
- 30 MB free disk space (minimal Python installation)

### Customization

To customize the installer, edit `CalendarManager.iss`:

```ini
; Change application name
#define MyAppName "Your App Name"

; Change version
#define MyAppVersion "1.1.0"

; Change publisher
#define MyAppPublisher "Your Company"

; Change icon (if you have one)
SetupIconFile={#SourceDir}\your_icon.ico
```

## Troubleshooting

### "CalendarManager.exe not found" error

**Solution:** Run PyInstaller first:
```bash
pyinstaller CalendarManager.spec
```

### "Python not found" error (if using batch file)

**Solution:** 
- Ensure Python is installed on target computer
- Check "Add Python to PATH" during Python installation
- Or use PyInstaller to create standalone .exe

### "Icon file not found"

**Solution:** 
- Either create an icon file at `src/icon.ico`
- Or remove the icon line from the .iss file

## Building for Distribution

### Complete Build Process:

```bash
# Step 1: Build standalone executable
pyinstaller CalendarManager.spec

# Step 2: Build installer
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" "CalendarManager.iss"

# Step 3: Locate installer
# Installer file: e:\calendar_manager\installer\CalendarManagerSetup.exe
```

## Optional: Code Signing

For production releases, consider code signing the executable:

1. Obtain a code signing certificate
2. Use signtool.exe to sign CalendarManager.exe
3. Users won't see security warnings

Example:
```bash
signtool.exe sign /f certificate.pfx /p password /t http://timestamp.server CalendarManager.exe
```

## Support

For issues with:
- **Inno Setup**: https://jrsoftware.org
- **PyInstaller**: https://pyinstaller.org
- **Calendar Manager**: Check the main README.md

---

**Version**: 1.0  
**Last Updated**: 2026-07-25
