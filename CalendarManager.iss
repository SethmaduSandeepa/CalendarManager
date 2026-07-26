; Inno Setup Script for Calendar Manager
; This script creates a Windows installer for the Calendar Manager application

#define MyAppName "Calendar Manager"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Calendar Manager"
#define MyAppURL "https://example.com"
#define MyAppExeName "CalendarManager.exe"
#define SourceDir "E:\calendar_manager"

[Setup]
; NOTE: The value of AppId uniquely identifies this application. Do not use the same AppId value in installers for other applications.
; (To generate a new GUID, click Tools | Generate GUID inside the IDE.)
AppId={{3F8E5F9A-2B1C-4D7A-9E2F-1A3B5C7D9E1F}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
;AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
AllowNoIcons=yes
LicenseFile={#SourceDir}\LICENSE
; Uncomment the following line if you want your installation to run on Windows 64-bit only:
; ArchitecturesAllowed=x64
; Uncomment the following line to run your installation in 64-bit mode on Windows 64-bit:
ArchitecturesInstallIn64BitMode=x64
Compression=lzma
SolidCompression=yes
WizardStyle=modern
SetupIconFile={#SourceDir}\src\icon.ico
OutputDir={#SourceDir}\installer
OutputBaseFilename=CalendarManagerSetup

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; Main application executable from PyInstaller build
Source: "{#SourceDir}\dist\CalendarManager\CalendarManager.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourceDir}\dist\CalendarManager\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

; Application icon for shortcuts
Source: "{#SourceDir}\src\icon.ico"; DestDir: "{app}"; Flags: ignoreversion

; Data directory
Source: "{#SourceDir}\data\*"; DestDir: "{app}\data"; Flags: ignoreversion recursesubdirs createallsubdirs

; Meetings directory (optional - for users with existing meetings)
Source: "{#SourceDir}\meetings\*"; DestDir: "{app}\meetings"; Flags: ignoreversion recursesubdirs createallsubdirs onlyifdoesntexist

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\CalendarManager.exe"; IconFilename: "{app}\icon.ico"; WorkingDir: "{app}"; Comment: "Calendar Manager - Professional Meeting & Task Tracker"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\CalendarManager.exe"; IconFilename: "{app}\icon.ico"; WorkingDir: "{app}"; Tasks: desktopicon; Comment: "Calendar Manager - Professional Meeting & Task Tracker"

[Run]
Filename: "{app}\CalendarManager.exe"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: dirifempty; Name: "{app}\logs"
Type: dirifempty; Name: "{app}\meetings"
Type: dirifempty; Name: "{app}"

; No additional code needed - Python is bundled into the standalone executable
