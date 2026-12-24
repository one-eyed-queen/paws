# windows

SLSsteam itself is linux only. on windows paws drives one of the builds based on it, and `paws info` says which one it found:

- **Crack Steam:** `paws sls install` runs its own launcher
- **HubCapTools:** paws downloads the installer, checks its sha256 and runs it. close steam completely first
- **OpenValve:** nothing to install, paws just edits the config it keeps

**making tickets doesn't work on windows yet.** the rest does.

## install

needs python 3.10+ (python.org or `winget install Python.Python.3.12`) and git. no admin:

    git clone https://github.com/one-eyed-queen/paws
    cd paws
    powershell -ExecutionPolicy Bypass -File scripts\install.ps1

`-DryRun` shows what it would do, `-Riced` / `-Minimal` pick the look. open a new terminal afterwards so it finds `paws`.

if `paws` isn't found in some shell, run `paws alias --install`. as administrator it covers admin shells too.

## where things live

| what | where |
|---|---|
| Crack Steam / OpenValve config | `%AppData%\SLSsteam\config.yaml` (Crack Steam: `%AppData%\SLSCrackSteam` first) |
| HubCapTools config | `<steam>\config\hubcaptools` |
| paws settings, backups, undo | `%AppData%\paws` |

uninstalling a build never deletes its config. `--purge` sets it aside instead.

## pictures and icons

- windows terminal 1.22+ gets sharp pictures. cmd and the old powershell window get blocky ones
- `PAWS_GRAPHICS` forces a kind: `kitty`, `iterm2`, `sixel`, `block`, `0` for off
- see-through windows are windows terminal's own setting: Settings > Appearance > Acrylic
- icons need a nerd font. `paws desktop` installs one, without it u get plain symbols. `PAWS_ICONS` or Settings > Menu icons picks by hand
