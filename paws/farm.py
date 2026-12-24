"""card farming, the SLSsteam way.

the idling is SLSsteam's: its `IdleStatus` config key is injected as the played game, which is
what makes steam hand out card drops. the cardfarm.lua plugin applies it (writes IdleStatus, asks
SLSsteam to reload), and paws only says which game and for how long, then reads back what the
plugin reports. the plugin also drops the idle when paws stops heartbeating the request, so
closing paws ends the farm even without a stop.

files in SLSsteam's cache, shared with the plugin:
    farm-now.txt     appid<TAB>minutes<TAB>heartbeat<TAB>name   paws writes, empty = stop
    farm-status.txt  appid / applied / updated                  the plugin writes
    farm-cards.txt   appid<TAB>name                             paws writes, the games that have cards
    farm-games.txt   appid<TAB>name                             the plugin writes, the ones of those you own
"""

from __future__ import annotations

import json
import threading
import time
from pathlib import Path

from .paths import paws_home

STATE = paws_home() / "farm.json"
STOP = paws_home() / "farm.stop"
UNLOCKED = ("AdditionalApps", "AdditionalPackageApps")
HEARTBEAT = 15.0  # seconds between request refreshes. the plugin drops it after two minutes without one
_STOP = threading.Event()


def cache_dir() -> Path | None:
    from .sls.tickets import cache_dir as sls_cache

    found = sls_cache()
    return Path(found) if found else None


def owned_from_plugin(cards: dict[str, str]) -> set[str] | None:
    """the card games this account owns, or None while cardfarm.lua hasn't answered.

    steam is the only one that knows for sure, so paws writes down which games it's about and the
    plugin, inside steam, answers within a few seconds of steam being signed in"""
    directory = cache_dir()
    if directory is None:
        return None
    asked, answer = directory / "farm-cards.txt", directory / "farm-games.txt"
    text = "".join(f"{appid}\t{_one_line(name)}\n" for appid, name in sorted(cards.items(), key=lambda c: int(c[0])))
    try:
        if not asked.exists() or asked.read_text(errors="replace") != text:
            asked.write_text(text)
        if answer.stat().st_mtime < asked.stat().st_mtime:
            return None
        found = answer.read_text(errors="replace")
    except OSError:
        return None
    if found.startswith("#"):  # written by the first cardfarm.lua, which only looked at installed games
        return None
    return {line.partition("\t")[0] for line in found.splitlines()}


def games() -> tuple[list[dict], bool]:
    """the games you own that have trading cards, and whether steam itself confirmed the list.

    without the plugin's answer it's a guess: what steam has settings for on this pc, minus what
    SLSsteam unlocks. how many drops a game has left isn't in here, steam only tells the account's
    owner that, on the signed-in badge page"""
    from .config import get_list
    from .steam.appinfo import card_games
    from .steam.library import owned_appids

    cards = card_games()
    owned = owned_from_plugin(cards) if cards else None
    confirmed = owned is not None
    if owned is None:
        owned = owned_appids() - {appid for section in UNLOCKED for appid in get_list(section)}
    rows = [{"appid": appid, "name": name} for appid, name in cards.items() if appid in owned]
    return sorted(rows, key=lambda row: row["name"].lower()), confirmed


def _one_line(text: str) -> str:
    return " ".join(text.split())


def request(appid: str | int | None = None, minutes: float = 30.0, name: str = "") -> Path:
    """ask cardfarm.lua to idle this game (None = stop). it writes IdleStatus and reloads SLSsteam"""
    directory = cache_dir()
    if directory is None:
        raise ValueError("no SLSsteam cache folder to talk to the plugin through - is SLSsteam set up?")
    target = directory / "farm-now.txt"
    if appid in (None, "", 0, "0"):
        target.write_text("")
    else:
        target.write_text(f"{appid}\t{minutes:g}\t{int(time.time())}\t{_one_line(name)}\n")
    return target


def plugin_status() -> dict:
    """what the plugin last reported: {"appid", "applied", "updated"}"""
    out = {"appid": None, "applied": None, "updated": None}
    directory = cache_dir()
    if directory is None:
        return out
    try:
        text = (directory / "farm-status.txt").read_text(errors="replace")
    except OSError:
        return out
    for line in text.splitlines():
        key, _, value = line.partition("\t")
        if key in out and value.strip().isdigit():
            out[key] = int(value.strip())
    return out


def load_state() -> dict:
    try:
        data = json.loads(STATE.read_text())
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_state(state: dict) -> dict:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=1))
    return state


def start(queue: list[dict], minutes: float = 30) -> dict:
    """remember what's going to be farmed. the caller runs it (run / the tui worker)"""
    _STOP.clear()
    STOP.unlink(missing_ok=True)
    state = {
        "running": True,
        "queue": [{"appid": str(game["appid"]), "name": game.get("name", "")} for game in queue],
        "index": 0,
        "minutes": float(minutes),
        "started": time.time(),
        "current": None,
    }
    return save_state(state)


def stop() -> dict:
    """ask a running farm to stop, and stop the idle right away when the plugin can be reached"""
    _STOP.set()
    STOP.parent.mkdir(parents=True, exist_ok=True)
    STOP.write_text(str(time.time()))
    try:
        request(None)
    except (OSError, ValueError):
        pass
    state = load_state()
    state["running"] = False
    return save_state(state)


def stopped() -> bool:
    return _STOP.is_set() or STOP.exists()


def run(queue: list[dict], minutes: float = 30, cycles: int = 1, say=print) -> dict:
    """ask the plugin to idle each game in turn. blocks until done or stopped."""
    state = start(queue, minutes)
    try:
        for cycle in range(max(1, cycles)):
            for index, game in enumerate(state["queue"]):
                if stopped():
                    break
                state.update(index=index, current=game, since=time.time())
                save_state(state)
                say(f"[{index + 1}/{len(state['queue'])}] idling {game['appid']} {game['name']} for {minutes:g} min")
                end = time.time() + minutes * 60
                while time.time() < end and not stopped():
                    request(game["appid"], minutes, game["name"])  # the heartbeat: no paws, no idle
                    time.sleep(HEARTBEAT)
                request(None)
            if stopped() or cycles <= 1:
                break
            say(f"cycle {cycle + 1}/{cycles} done")
    finally:
        try:
            request(None)
        except (OSError, ValueError):
            pass
        state["running"] = False
        state["current"] = None
        save_state(state)
        STOP.unlink(missing_ok=True)
        _STOP.clear()
    return state
