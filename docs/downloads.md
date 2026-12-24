# downloads and the config

when u add a game paws checks which SLSsteam u have and only writes settings that build reads. this is what goes where.

## public build

the github release. it shows games in ur library but cant download them, so they show 0 B. paws writes:

- the game's AppId in `AdditionalApps` and `AppIds`
- depot keys into steam's own `config.vdf`, with a copy paws keeps
- `.manifest` files into steam's depotcache
- `ManifestIds`, `AppTokens` and `DlcData` when they're needed

sections only private builds read are left out. if ur config has some, the fixer moves their keys out first and then removes them.

## public build + the download plugin

the [download plugin](https://github.com/one-eyed-queen/paws-plugins) does what private builds do natively. paws installs the one matching ur steam client and SLSsteam, and checks its sha256 first. `paws plugins download` puts it back if it's missing.

- on top of the public layout, depots go in `AdditionalDepots` and their keys in `DecryptionKeys`
- `DisableUpdates` gets turned off, because with it on steam never learns the download's size and shows 0 B
- it loads when steam starts, so close steam before installing it
- only one downloader can be live. an older one is moved to `plugins-disabled`
- it finds steam's functions by byte patterns, so a steam update can break it. `paws doctor` checks that
- offline u only get the bundled 32-bit copy

`PAWS_PLUGIN_MANIFEST_URL` points paws at ur own plugin collection, it takes the same `manifest.json`.

## private builds

- depot keys go in `DecryptionKeys`
- the game goes in `AdditionalPackageApps` (builds from 2026-11 on), or its package in `AdditionalPackages` and its depots in `AdditionalDepots` on older ones
- the base AppId goes in `AppIds`, with `UseWhitelist: yes`
- there's no `AdditionalApps` row, it overwrites the owner id and breaks the download

github only has the public build, so **Update** leaves a private one alone and **Install** asks before replacing it. drop the newer .7z on paws to update it.

## "no internet connection"

it isn't ur internet. steam asks valve for a code for each depot's manifest, valve says no for a game u dont own, and steam shows that as no connection. `paws doctor` reads steam's download log and tells u which depot it was.

## downloaded files disappear

on the plain public build steam deletes games u put there by hand at its next start, because nothing gives it a license for the depots.
