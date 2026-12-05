"""Integration with xrandr and xwallpaper."""

import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

from .constants import MODES


def outputs():
    if not shutil.which("xrandr") or not os.environ.get("DISPLAY"):
        return []
    try:
        result = subprocess.run(
            ["xrandr", "--query"], capture_output=True, text=True, timeout=5
        )
    except (OSError, subprocess.TimeoutExpired):
        return []
    if result.returncode:
        return []
    return [
        line.split()[0]
        for line in result.stdout.splitlines()
        if len(line.split()) > 1 and line.split()[1] == "connected"
    ]


def wallpaper_command(image, mode, output):
    if mode not in {item[0] for item in MODES}:
        raise ValueError("Invalid wallpaper layout")
    command = ["xwallpaper"]
    if output != "All displays":
        command += ["--output", output]
    return command + [f"--{mode}", str(image)]


def boot_time(path="/proc/stat"):
    """When the computer started, as a Unix time, or None if unknown."""
    try:
        with open(path, encoding="ascii") as stat:
            for line in stat:
                if line.startswith("btime "):
                    return int(line.split()[1])
    except (OSError, ValueError):
        pass
    return None


def restore_command():
    """The line a user adds to their session startup to restore the wallpaper.

    The launcher path is absolute because ~/.local/bin is often missing from
    PATH while ~/.xinitrc or a window manager's autostart runs.
    """
    launcher = shutil.which("xwallpaper-gui") or sys.argv[0]
    return shlex.join([str(Path(launcher).resolve()), "--restore"])
