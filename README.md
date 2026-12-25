# IOSoccer Troubleshooter

Windows desktop utility for fixing common IOSoccer startup, crash, config, and launch issues.

The app gathers practical repair actions that players usually do manually in Steam, Windows settings, and local game files.

## Features

- Auto-detects Steam path, IOSoccer App ID, and install directory
- Verifies IOSoccer files through Steam
- Launches IOSoccer in:
  - Safe mode (`-h 768 -w 1024 -windowed`)
  - Borderless mode (`-noborder -window`)
- Opens useful Windows settings directly:
  - Sound
  - Focus Assist
  - Windows Update
- Opens Steam uninstall/reinstall actions
- Resets IOSoccer registry settings with two-step confirmation
- Edits `mat_queue_mode` in `config.cfg` (with automatic backup)
- Resets `config.cfg` from the game default or an embedded template (with automatic backup)
- Optional install folder deletion with a strict path safety check and confirmation

## Why this exists

IOSoccer runs on an older Source-engine stack where issues can come from config state, registry state, launch parameters, audio devices, or local file corruption.

This tool gathers those fixes into one interface so players can apply them quickly and consistently.

## Requirements

- Windows 10 or Windows 11
- Python 3.10+ recommended
- Steam, with IOSoccer installed for most repair actions

## Install

```powershell
git clone https://github.com/SyroxXploits/iosoccer-troubleshooter.git
cd iosoccer-troubleshooter
python -m pip install -r requirements.txt
```

## Run from source

```powershell
python .\iosoccer_troubleshooter_ttk.py
```

## Build EXE

```powershell
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean --onefile --windowed --name "IOSoccer Troubleshooter" .\iosoccer_troubleshooter_ttk.py
```

Build output:

- `dist/IOSoccer Troubleshooter.exe`

The packaged executable is a local build artifact and is not stored in this repository.

## Development

```powershell
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m pytest -q
```

## Project structure

- `iosoccer_troubleshooter_ttk.py`: Main application (single-file GUI app)
- `requirements.txt`: Runtime and packaging dependencies
- `requirements-dev.txt`: Lint and test dependencies
- `tests/`: Unit tests for path safety, Steam VDF parsing, and config helpers
- `LICENSE`: MIT license

## Action reference

### Verify Files
Opens Steam validation for IOSoccer files.

### Launch Safe Mode Now
Launches with lower, windowed-safe startup parameters:

- `-h 768 -w 1024 -windowed`

### Launch Borderless Now
Launches with:

- `-noborder -window`

### Copy Launch Params
Copies the safe-mode and borderless launch parameters as separate lines.

### Set mat_queue_mode = 2 / -1
Updates `config.cfg` and writes a timestamped backup before changes.

### Reset CFG
Replaces the user `config.cfg` with `config_default.cfg` from the install folder when that file exists, otherwise with the embedded template. A timestamped backup of the previous config is created first.

### Reset Registry Key
Deletes:

- `HKEY_CURRENT_USER\Software\Valve\Source\iosoccer`

Requires two explicit confirmations.

### Delete Game Folder
Deletes the install folder only when it passes a strict path safety check (`...\steamapps\common\IOSoccer`) and after typed confirmation.

## Safety

- Destructive actions require confirmation.
- `config.cfg` writes are backup-first.
- Registry delete is scoped to the IOSoccer key only.
- Folder delete is blocked unless the path ends with `steamapps\common\IOSoccer`.

## Troubleshooting

### Steam or App ID is not detected

- Click `Scan Steam`
- If still missing, enter App ID manually when prompted
- Or choose the IOSoccer install folder manually for config/folder actions

### Default config template is unavailable

If `iosoccer\cfg\config_default.cfg` is missing, the app falls back to an embedded template so the reset action still works.

## License

MIT. See [LICENSE](LICENSE).
