"""Command-line entry point and non-interactive wallpaper restoration."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

from .settings import load_settings, save_restore_record
from .system import outputs, wallpaper_command


def restore():
    code, error = _restore()
    if error:
        print(error, file=sys.stderr)
    # The GUI reads this record to tell the user whether the restore line
    # actually ran at login, which nothing else can confirm.
    try:
        save_restore_record(error)
    except OSError as caught:
        print(f"could not record the restore: {caught}", file=sys.stderr)
    return code


def _restore():
    """Apply the saved wallpaper; return the exit status and any error."""
    settings = load_settings()
    if not settings.get("last_wallpaper"):
        return 1, "no wallpaper has been applied yet"
    image = Path(settings["last_wallpaper"])
    if not shutil.which("xwallpaper"):
        return 1, "xwallpaper is not installed"
    if not os.environ.get("DISPLAY"):
        return 1, "no X11 display was detected"
    if not image.is_file():
        return 1, "the saved wallpaper no longer exists"
    # Browsing controls are saved immediately, but restoration must reproduce
    # the last command that actually succeeded.
    output = settings.get("last_output", settings.get("output", "All displays"))
    if output != "All displays" and output not in outputs():
        return 1, f"the saved display is no longer connected: {output}"
    try:
        code = subprocess.run(
            wallpaper_command(
                image, settings.get("last_mode", settings.get("mode", "zoom")),
                output,
            ),
            timeout=10,
        ).returncode
    except (ValueError, OSError, subprocess.TimeoutExpired) as error:
        return 1, str(error)
    return code, f"xwallpaper exited with status {code}" if code else None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Browse a folder of images and apply one using xwallpaper."
    )
    parser.add_argument(
        "--restore", action="store_true",
        help="apply the last wallpaper without opening the GUI",
    )
    args = parser.parse_args(argv)
    if args.restore:
        return restore()
    # Imported here so --restore at login never loads or initializes GTK.
    from .application import Application
    return Application().run([])
