"""steam's app info cache: appcache/appinfo/*.vdf, 256 files with a handful of apps in each.

a file is a header, an index with one row per app, the table of key names, then for every app a
hash and a binary vdf whose keys are numbers into that table"""

from __future__ import annotations

import struct
from pathlib import Path

from .find import find_steam

MAGIC = 0x0756442A
HEADER = struct.Struct("<9I8x")  # magic, universe, file number, file count, apps, index/key count/keys/data size
ROW = struct.Struct("<3I68x")  # appid, offset, size
HASH = 20
TRADING_CARDS = "category_29"


def _read_block(data: bytes, at: int, keys: list[str]) -> tuple[dict, int]:
    out = {}
    while data[at] != 8:
        kind = data[at]
        key = keys[struct.unpack_from("<I", data, at + 1)[0]]
        at += 5
        if kind == 0:
            out[key], at = _read_block(data, at, keys)
        elif kind == 1:
            end = data.index(b"\0", at)
            out[key], at = data[at:end].decode(errors="replace"), end + 1
        elif kind == 2:
            out[key], at = struct.unpack_from("<I", data, at)[0], at + 4
        elif kind == 7:
            out[key], at = struct.unpack_from("<Q", data, at)[0], at + 8
        else:
            raise ValueError(f"unknown value type {kind}")
    return out, at + 1


def read_apps(path: Path) -> dict[str, dict]:
    """appid -> its app info, for one file of the cache. an app that can't be read is left out"""
    data = path.read_bytes()
    if len(data) < HEADER.size:
        return {}
    magic, _, _, _, count, index_size, _, keys_size, _ = HEADER.unpack_from(data)
    if magic != MAGIC:
        return {}
    keys_at = HEADER.size + index_size
    body = keys_at + keys_size
    keys = [key.decode(errors="replace") for key in data[keys_at:body].split(b"\0")]
    out = {}
    for row in range(count):
        try:
            appid, offset, _ = ROW.unpack_from(data, HEADER.size + row * ROW.size)
            info, _ = _read_block(data, body + offset + HASH, keys)
        except (struct.error, IndexError, ValueError):
            continue
        out[str(appid)] = info.get("appinfo", {})
    return out


def card_games() -> dict[str, str]:
    """appid -> name of every game steam has info on that comes with trading cards, owned or not"""
    steam = find_steam()
    if not steam or not steam.root:
        return {}
    out = {}
    for path in sorted((Path(steam.root) / "appcache/appinfo").glob("*.vdf")):
        try:
            apps = read_apps(path)
        except OSError:
            continue
        for appid, info in apps.items():
            common = info.get("common", {})
            if TRADING_CARDS in common.get("category", {}) and common.get("type", "").lower() == "game":
                out[appid] = common.get("name", appid)
    return out
