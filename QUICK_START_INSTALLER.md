# Quick Start: Building the Calendar Manager Installer

## ⚡ Quick Installation (5 minutes)

### Step 1: Install Required Tools

Open PowerShell or Command Prompt and run:

```bash
# Install PyInstaller (converts Python to standalone .exe)
pip install pyinstaller
```

Then download and install **Inno Setup 6**:
- Download: https://jrsoftware.org/isdl.php
- Run the installer with default settings

### Step 2: Build the Installer

#### Option A: Automated Build (Recommended)

```bash
cd e:\calendar_manager
build_installer.bat
```

This will:
1. Check for PyInstaller and Inno Setup
2. Create standalone Calendar Manager.exe
3. Build the Windows installer
4. Save installer to: `installer\CalendarManagerSetup.exe`

#### Option B: Manual Build

```bash
# Step 1: Build executable
pyinstaller CalendarManager.spec

# Step 2: Open Inno Setup
# File → Open → CalendarManager.iss
# Build → Compile
```

### Step 3: Done! 🎉

Your installer is ready:
- **Location**: `e:\calendar_manager\installer\CalendarManagerSetup.exe`
- **Size**: ~50-100 MB (includes Python runtime)
- **Share with others**: Just send them the .exe file!

## 📋 What's Included

The installer includes:
- ✓ Calendar Manager executable
- ✓ All Python dependencies (tkinter, flask, openpyxl, etc.)
- ✓ Application files (templates, data folders)
- ✓ Desktop shortcut
- ✓ Start Menu entry
- ✓ Uninstall support

## 👥 Installation on Other Computers

Users simply:
1. Download `CalendarManagerSetup.exe`
2. Double-click it
3. Follow the wizard
4. Done! App is installed and ready to use

**No Python installation needed!**

## ❓ Troubleshooting

### "build_installer.bat not found"
```bash
# Make sure you're in the right directory
cd e:\calendar_manager
dir build_installer.bat
```

### "Inno Setup not found"
- Download from: https://jrsoftware.org/isdl.php
- Install to default location: `C:\Program Files (x86)\Inno Setup 6\`

### "PyInstaller not found"
```bash
pip install pyinstaller
```

### Build is too slow
- First build takes 2-5 minutes (normal)
- Subsequent builds are faster
- Close other programs to speed up

## 📝 Customization

Edit `CalendarManager.iss` to customize:

```ini
; Change app name
#define MyAppName "My Calendar App"

; Change version
#define MyAppVersion "2.0.0"

; Change company name
#define MyAppPublisher "My Company"
```

## 🔐 Advanced: Code Signing

For production release, sign your installer:

```bash
signtool.exe sign /f certificate.pfx /p password /t http://timestamp.server CalendarManagerSetup.exe
```

This removes security warnings for end users.

## 📚 Full Documentation

See `INSTALLER_GUIDE.md` for detailed information on:
- System requirements
- Advanced customization
- Distribution strategies
- Code signing
- Troubleshooting

---

**Happy distributing! 🚀**
