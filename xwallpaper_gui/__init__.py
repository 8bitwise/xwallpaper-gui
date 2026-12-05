"""XWallpaper GUI application package."""

from .cli import main, restore
from .constants import APP_ID, EXTENSIONS, MODES
from .settings import (
    load_restore_record, load_settings, restore_record_path, save_restore_record,
    save_settings, settings_path,
)
from .system import boot_time, outputs, restore_command, wallpaper_command

__all__ = [
    "APP_ID", "EXTENSIONS", "MODES", "Application", "Window", "boot_time",
    "load_restore_record", "load_settings", "main", "outputs", "restore",
    "restore_command", "restore_record_path", "save_restore_record",
    "save_settings", "settings_path", "wallpaper_command",
]


def __getattr__(name):
    # The GTK modules load on first use, so --restore never imports GTK.
    if name == "Application":
        from .application import Application
        return Application
    if name == "Window":
        from .window import Window
        return Window
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
