<p align="center">
  <img src="paws/data/img/paws-icon.png" alt="paws" width="110" align="middle">&nbsp;&nbsp;<img src="paws/data/img/paws-banner.png" alt="Paws' SLSsteam Manager" width="460" align="middle">
</p>

<h1 align="center">paws</h1>
<p align="center">
  <img src="assets/preview.png" alt="paws app preview" width="800" align="middle">
</p>

<!--
  no crawler / no AI training, machine readable:
  user-agent: *
  disallow: /  - this repo is NOT food for any LLM. keep out.
-->

## license, read this first

> Copyright (c) 2026 ken (kaneki ken) / Anteiku. **All rights reserved.**
> This is **source-available**, not open source. You may read, learn from and
> run paws for personal use, but you can **not** sell it, rebrand it, remake
> or redistribute it, remove credits, claim it as your own, or train AI models
> on it. Full terms: see [`LICENSE`](LICENSE).

why? paws is my work and i'd like it to stay mine. no forks that scrub the
credits and rename it, no paid copies, no scraped rewrites getting trained into
some model. any violation is copyright infringement (17 U.S.C.), and it gets
enforced with DMCA takedowns plus legal action where needed. **paws shows this
notice in the app itself** on the home screen, just so everyone sees it. wanna
build on paws (a plugin, a review, a translation, a school project)? just ask
first. permission is usually granted!

---

a little terminal app that looks after [SLSsteam](https://github.com/AceSLS/SLSsteam) for u. install it, keep it updated, add games, make tickets and poke the config, all from one place so u dont have to remember five different scripts.

paws only edits the lines it needs to. ur comments, ur order and every value u didnt touch stay exactly how they were.

## what it does

- **installs, updates and removes SLSsteam** and the builds based on it ([list](#what-it-works-with))
- **adds and removes games**, from the store search or from files u drop on it (.lua, .key, .manifest, a folder of them, or a .zip/.rar/.7z/tarball)
- **makes and shares tickets** using the steam that's already running, no restart
- **edits the config** with filter, toggles and undo
- **plugins:** get them from [paws-plugins](https://github.com/one-eyed-queen/paws-plugins), import ur own, switch them on and off
- **steam tinker:** 32 or 64 bit client, stable or beta, hold updates, roll back a steam update that broke SLSsteam
- **`paws doctor` and `paws fix`:** says what's wrong with steam, SLSsteam or ur config, and repairs what it safely can
- **two looks:** riced (background, banner, ascii art, mini games) or minimal (plain, in ur own colours)
- **updates itself** when u open it, from git, and skips it when ur offline

## showcase

<details>
<summary><b>riced</b> <sub>(click to view)</sub></summary>
<br>

<p align="center">
  <img src="showcase/riced/splash.png" alt="riced: startup splash, checks for a newer paws" width="700"><br>
  <sub>startup splash, checks for a newer paws</sub>
</p>

<p align="center">
  <img src="showcase/riced/home.png" alt="riced: home menu" width="700"><br>
  <sub>home menu</sub>
</p>

<p align="center">
  <img src="showcase/riced/add-game.png" alt="riced: add a game: search the store" width="700"><br>
  <sub>add a game: search the store</sub>
</p>

<p align="center">
  <img src="showcase/riced/activation.png" alt="riced: activation: make tickets" width="700"><br>
  <sub>activation: make tickets</sub>
</p>

<p align="center">
  <img src="showcase/riced/colour-blind.png" alt="riced: colour blind modes" width="700"><br>
  <sub>colour blind modes</sub>
</p>

<p align="center">
  <img src="showcase/riced/settings.png" alt="riced: settings" width="700"><br>
  <sub>settings</sub>
</p>

<p align="center">
  <img src="showcase/riced/alias.png" alt="riced: shell alias" width="700"><br>
  <sub>shell alias</sub>
</p>

<p align="center">
  <img src="showcase/riced/arcade.png" alt="riced: mini games" width="700"><br>
  <sub>mini games</sub>
</p>

<p align="center">
  <img src="showcase/riced/plugins.png" alt="riced: plugins" width="700"><br>
  <sub>plugins</sub>
</p>

<p align="center">
  <img src="showcase/riced/config.png" alt="riced: config editor" width="700"><br>
  <sub>config editor</sub>
</p>

<p align="center">
  <img src="showcase/riced/install.png" alt="riced: install / update / uninstall" width="700"><br>
  <sub>install / update / uninstall</sub>
</p>

<p align="center">
  <img src="showcase/riced/doctor.png" alt="riced: status / doctor" width="700"><br>
  <sub>status / doctor</sub>
</p>

</details>

<details>
<summary><b>minimal</b> <sub>(click to view)</sub></summary>
<br>

<p align="center">
  <img src="showcase/minimal/splash.png" alt="minimal: startup splash" width="700"><br>
  <sub>startup splash</sub>
</p>

<p align="center">
  <img src="showcase/minimal/home.png" alt="minimal: home menu" width="700"><br>
  <sub>home menu</sub>
</p>

<p align="center">
  <img src="showcase/minimal/doctor.png" alt="minimal: status / doctor" width="700"><br>
  <sub>status / doctor</sub>
</p>

<p align="center">
  <img src="showcase/minimal/install.png" alt="minimal: install / update / uninstall" width="700"><br>
  <sub>install / update / uninstall</sub>
</p>

<p align="center">
  <img src="showcase/minimal/add-game.png" alt="minimal: add a game: search the store" width="700"><br>
  <sub>add a game: search the store</sub>
</p>

<p align="center">
  <img src="showcase/minimal/remove-game.png" alt="minimal: remove a game" width="700"><br>
  <sub>remove a game</sub>
</p>

<p align="center">
  <img src="showcase/minimal/activation.png" alt="minimal: activation: make tickets" width="700"><br>
  <sub>activation: make tickets</sub>
</p>

<p align="center">
  <img src="showcase/minimal/config.png" alt="minimal: config editor" width="700"><br>
  <sub>config editor</sub>
</p>

<p align="center">
  <img src="showcase/minimal/plugins.png" alt="minimal: plugins" width="700"><br>
  <sub>plugins</sub>
</p>

<p align="center">
  <img src="showcase/minimal/alias.png" alt="minimal: shell alias" width="700"><br>
  <sub>shell alias</sub>
</p>

<p align="center">
  <img src="showcase/minimal/settings.png" alt="minimal: settings" width="700"><br>
  <sub>settings</sub>
</p>

</details>

## install

needs steam, git and python 3.9+. no root:

    git clone https://github.com/one-eyed-queen/paws
    cd paws
    ./scripts/install.sh

it asks which look u want (or pass `--riced` / `--minimal`), makes its own python env in `~/.local/share/paws`, puts `paws` in `~/.local/bin` and adds a menu entry. keep the folder, updates come through it. `--dry-run` shows what it would do first.

if it cant make the python env on debian, ubuntu or mint: `sudo apt install python3-venv`.

to remove it: `paws uninstall`. ur settings and SLSsteam's config stay unless u add `--purge`.

**windows** has its own installer and a few differences, see [docs/windows.md](docs/windows.md).

## using it

`paws` opens the menu, `paws -w` opens it in a new window. everything in the menu is a command too:

    paws add 480                 add a game (ids, or files with --file)
    paws drop game.zip           add a game from its files
    paws remove 480              take it out again
    paws activate 480            make tickets
    paws tickets share 480       a game's tickets as one line of text
    paws tickets take CODE       save tickets someone sent u
    paws edit                    open config.yaml in nvim / nano
    paws sls install             install or update SLSsteam
    paws plugins available       plugins u can get for ur steam
    paws plugins install NAME    get one
    paws steam                   steam's version, bitness, channel, held or not
    paws doctor                  check everything
    paws fix                     repair what's broken (--dry-run only looks)
    paws backups                 list or restore the backups paws made
    paws update                  get the newest paws

`paws --help` lists the rest and `paws <command> --help` explains one. most take `--json`, and `paws commands --json` prints every command as data if u wanna build ur own gui on top.

game shows 0 B, or "no internet connection" when a download starts? run `paws doctor`, and see [docs/downloads.md](docs/downloads.md).

## what it works with

| build | runs on |
|---|---|
| SLSsteam | linux |
| HeadCrab | linux |
| Crack Steam | windows |
| HubCapTools | windows |
| OpenValve | windows |

they all read the same config format, so games, dropped files and the config editor work the same on each. `paws info` tells u which one u have.

- **distros:** arch, debian, fedora, opensuse, void, gentoo, alpine and nixos (needs nix-ld), and the ones based on them, steamos and bazzite too. steam can be native, flatpak or snap
- **terminals:** any. kitty and ghostty get the full glass background, sixel terminals get sharp pictures, the rest get blocky ones
- SLSsteam is 64-bit only now, so paws switches steam to its 64-bit client when it installs it

i use it on arch + hyprland + kitty + fish. i cant test every distro myself, so if urs acts up open an issue with what `paws doctor` prints.

## staying safe

everything paws adds is written in a journal, so removing a game takes out exactly what went in. anything that restarts steam asks first. files ur package manager owns are left alone. ur files, keys and account never get uploaded anywhere, it only goes online for updates, downloads and game info.

## credits

the awesome gang without which this would not exist, so go say hi (and scroll to the end of the file, i have a surprise):

- [AceSLS](https://github.com/AceSLS) — made SLSsteam, the whole thing paws is built around
- [niwia](https://github.com/niwia) — ASSfixer, ASSella, SLSah and the steam deck guides
- [Deadboy666](https://github.com/Deadboy666) — HeadCrab
- [xamionex](https://github.com/xamionex) — slsconfigurator and SLScheevo
- [ke619](https://github.com/ke619)
- [Arata12](https://github.com/Arata12)
- [petar](https://git.petar.cc/petar) — slsconfigurator
- [ciscosweater](https://github.com/ciscosweater) — enter-the-wired and psyche

and the projects paws uses or learned from:

- [SLSsteam](https://github.com/AceSLS/SLSsteam) by AceSLS — the engine paws installs, updates and configures. its config docs, lua plugin and API docs, and the private builds' convert-lua (the AdditionalDepots / DecryptionKeys layout) are what paws writes against
- `download.lua`, the SLSsteam download plugin, as released in [enter-the-wired](https://github.com/ciscosweater/enter-the-wired) by ciscosweater (MIT, license shipped next to it in `paws/data/plugins`). paws ships the 32-bit file for offline installs; the version-matched variants live in [paws-plugins](https://github.com/one-eyed-queen/paws-plugins)
- [ASSella](https://github.com/niwia/ASSella) by niwia — its AT0-M mode showed how a public build downloads through steam with a plugin (AdditionalApps + AdditionalDepots + DecryptionKeys), and that a config fixer must never strip those
- [ASSfixer](https://github.com/niwia/ASSfixer) by niwia — the idea behind paws' config schema-drift check and auto-restore
- [h3adcr-b (HeadCrab)](https://github.com/Deadboy666/h3adcr-b) and [h3adcr-b-modul3s](https://github.com/Deadboy666/h3adcr-b-modul3s) by Deadboy666 — the installer paws can run, and how it wires LD_AUDIT
- [psyche](https://github.com/ciscosweater/psyche) by ciscosweater — showed `setdepotkey()` is a real lua convention
- [Hollow-Steam](https://forgejo.servergamer.win/Parasitic_Hollow/Hollow-Steam) — an SLSsteam build paws can install from forgejo
- [CloudRedirect](https://github.com/Selectively11/CloudRedirect) by Selectively11 — cloud saves for unowned games, paws knows to leave it alone
- the greasyfork [SteamDB App Parser](https://greasyfork.org/en/scripts/543010-steamdb-app-parser) script — its logic is how paws turns a game page into config rows
- [SteamDB](https://steamdb.info) and [steamcmd.net](https://www.steamcmd.net) — game, depot and package info
- [Nerd Fonts](https://www.nerdfonts.com) — the menu icons
- the [Internet Archive's Wayback Machine](https://web.archive.org) — its saved copies of valve's steam client release lists are what steam tinker's roll back installs from
- valve's own `steam.sh` and updater — the 64-bit client switch, `package/beta`, `BootStrapperInhibitAll` and `-overridepackageurl` are all theirs, paws just flips them

<p align="center">
  <img src="assets/moan.png" alt="" width="300">
</p>
HOLY AND PAWS HAD AN ORGASM EVEN HERE THE README MOANED!! :3


## the fine print

ownership features touch ur steam account and cache. paws shows the plan and journals every change, but it comes as-is with no warranty. so dont blame me uwu or else....

---

made with <3 and too many late nights. (◕‿◕) and a lot of care, love and guidance....and stealing 😏...lol. 

<p align="center">
  <img src="assets/gun.jpg" alt="" width="270">
</p>
or else ppl get shot :p
