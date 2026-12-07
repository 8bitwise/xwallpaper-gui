"""Load and persist user preferences."""

import json
import os
from pathlib import Path
import time

from .constants import MODES


def settings_path():
    configured = os.environ.get("XDG_CONFIG_HOME")
    base = Path(configured) if configured else Path.home() / ".config"
    return base / "xwallpaper-gui" / "settings.json"


def load_settings():
    try:
        value = json.loads(settings_path().read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            return {}
        clean = {}
        for key in (
            "folder", "last_wallpaper", "output", "last_output",
        ):
            if isinstance(value.get(key), str):
                clean[key] = value[key]
        valid_modes = {item[0] for item in MODES}
        for key in ("mode", "last_mode"):
            mode = value.get(key)
            if isinstance(mode, str) and mode in valid_modes:
                clean[key] = mode
        if isinstance(value.get("recursive"), bool):
            clean["recursive"] = value["recursive"]
        return clean
    except (OSError, ValueError):
        return {}


def restore_record_path():
    configured = os.environ.get("XDG_STATE_HOME")
    base = Path(configured) if configured else Path.home() / ".local" / "state"
    return base / "xwallpaper-gui" / "last-restore.json"


def save_restore_record(error):
    """Note when --restore ran, and why it failed if it did."""
    _write_json(restore_record_path(), {"time": time.time(), "error": error})


def load_restore_record():
    """Return (time, error) for the last --restore, or None if it never ran."""
    try:
        value = json.loads(restore_record_path().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(value, dict):
        return None
    ran = value.get("time")
    if isinstance(ran, bool) or not isinstance(ran, (int, float)):
        return None
    error = value.get("error")
    return ran, error if isinstance(error, str) else None


def save_settings(value):
    _write_json(settings_path(), value)


def _write_json(target, value):
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    temporary.replace(target)
