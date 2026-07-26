#!/bin/bash
# Build script for Calendar Manager Windows Installer (PowerShell version)

Write-Host "`n================================================================================`n" -ForegroundColor Cyan
Write-Host "  Calendar Manager - Windows Installer Build Script`n" -ForegroundColor Cyan
Write-Host "================================================================================`n" -ForegroundColor Cyan

# Set working directory
$APP_DIR = Get-Location

# Step 1: Check PyInstaller
Write-Host "[1/4] Checking PyInstaller installation..." -ForegroundColor Yellow
$PyInstallerCheck = python -c "import PyInstaller" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "[X] ERROR: PyInstaller is not installed." -ForegroundColor Red
    Write-Host "    Please install it with: pip install pyinstaller`n" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "[✓] PyInstaller is installed" -ForegroundColor Green

# Step 2: Check Inno Setup
Write-Host "`n[2/4] Checking Inno Setup installation..." -ForegroundColor Yellow
$InnoPath = $null
if (Test-Path "C:\Program Files (x86)\Inno Setup 6\ISCC.exe") {
    $InnoPath = "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
} elseif (Test-Path "C:\Program Files\Inno Setup 6\ISCC.exe") {
    $InnoPath = "C:\Program Files\Inno Setup 6\ISCC.exe"
} else {
    Write-Host "[X] ERROR: Inno Setup 6 is not installed." -ForegroundColor Red
    Write-Host "    Please download from: https://jrsoftware.org/isdl.php`n" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "[✓] Inno Setup is installed at: $InnoPath" -ForegroundColor Green

# Step 3: Build executable
Write-Host "`n[3/4] Building standalone executable with PyInstaller..." -ForegroundColor Yellow
Write-Host "      This may take a few minutes...`n" -ForegroundColor Yellow

pyinstaller CalendarManager.spec --distpath dist --buildpath build

if ($LASTEXITCODE -ne 0) {
    Write-Host "[X] ERROR: PyInstaller build failed" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "[✓] Executable created successfully" -ForegroundColor Green

# Step 4: Create installer directory
if (!(Test-Path "installer")) {
    New-Item -ItemType Directory -Path "installer" | Out-Null
}

# Step 5: Build installer
Write-Host "`n[4/4] Creating Windows installer with Inno Setup..." -ForegroundColor Yellow

& $InnoPath CalendarManager.iss

if ($LASTEXITCODE -ne 0) {
    Write-Host "[X] ERROR: Inno Setup build failed" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "`n================================================================================`n" -ForegroundColor Cyan
Write-Host "  BUILD COMPLETE!`n" -ForegroundColor Green
Write-Host "================================================================================`n" -ForegroundColor Cyan

Write-Host "Installer created at: $APP_DIR\installer\CalendarManagerSetup.exe`n" -ForegroundColor Green

Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Test the installer on your system"
Write-Host "  2. Distribute CalendarManagerSetup.exe to other computers"
Write-Host "  3. Users can run the .exe to install Calendar Manager"
Write-Host "`n================================================================================`n" -ForegroundColor Cyan

Read-Host "Press Enter to exit"
