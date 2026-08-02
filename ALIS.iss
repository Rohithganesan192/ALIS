#define MyAppName "Assembly Line Information System"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Rohithganesan Gopalakrishnan"
#define MyAppURL "https://github.com/"
#define MyAppExeName "ALIS.exe"

[Setup]
AppId={{6A1B9B41-6D0A-4C85-9A2C-5A4F3A6C4E11}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}
SetupIconFile=assets\icons\ALIS.ico

ArchitecturesInstallIn64BitMode=x64
DefaultDirName={autopf64}\ALIS
DefaultGroupName=ALIS

DisableProgramGroupPage=yes

OutputDir=Installer
OutputBaseFilename=ALIS_Setup

Compression=lzma2
SolidCompression=yes
WizardStyle=modern

PrivilegesRequired=admin

UninstallDisplayIcon={app}\ALIS.exe

SetupLogging=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a Desktop Shortcut"; Flags:

[Files]
Source: "dist\ALIS\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Assembly Line Information System"; Filename: "{app}\ALIS.exe"

Name: "{autodesktop}\Assembly Line Information System"; Filename: "{app}\ALIS.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\ALIS.exe"; Description: "Launch Assembly Line Information System"; Flags: nowait postinstall skipifsilent