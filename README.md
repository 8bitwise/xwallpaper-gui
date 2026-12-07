# XWallpaper GUI

A lightweight Python/GTK wallpaper browser for Linux. Choose a folder, browse
its images in a thumbnail gallery, and apply one using `xwallpaper`.

[Source on GitHub](https://github.com/8bitwise/xwallpaper-gui)

## Features

- Remembers the chosen wallpaper folder.
- Shows PNG and JPEG files supported by `xwallpaper` in a responsive grid.
- Can include subfolders.
- Applies the selected thumbnail with a button or double-click.
- Supports all displays or one display detected through `xrandr`.
- Offers zoom, maximize, stretch, centre, and tile layouts.
- Saves the last wallpaper, layout, display, and folder.
- Restores the last wallpaper at login with one line, `xwallpaper-gui --restore`,
  that works with any window manager or login method.

The app does not copy, move, or modify wallpaper files.

## Install

In an **X11 session**, open a terminal and run:

```sh
git clone https://github.com/8bitwise/xwallpaper-gui.git
cd xwallpaper-gui
./install.sh
```

Run `./install.sh` as your normal user, **without `sudo`**. It checks the
requirements and installs the app for your account. If dependencies are
missing, it offers to install them on Debian, Ubuntu, Linux Mint, and Arch-based
systems; this step may ask for your administrator password.

When you see **Ready!**, open **XWallpaper GUI** from your application menu,
or use the launch command printed by the installer.

If you don't have Git, [download the source ZIP](https://github.com/8bitwise/xwallpaper-gui/archive/HEAD.zip),
extract it, and run `./install.sh` from the extracted folder.

### Troubleshooting

- Run `./install.sh check` to see missing requirements and installation guidance.
- On other distributions, install the listed dependencies using your package manager.
- If the app hasn't appeared in your menu yet, use the printed launch command.
- XWallpaper GUI requires X11; it cannot set a Wayland desktop's wallpaper.

The app itself is installed from this repository, not a distribution package.
The executable is stored in `~/.local/bin`, and the modules and menu entry are
stored under `~/.local/share` (or your configured XDG locations).

### Update

From the cloned `xwallpaper-gui` folder, update the source and installed app
with one command:

```sh
./install.sh update
```

The updater fast-forwards the Git checkout and installs the refreshed files.
It stops without changing anything if the checkout contains uncommitted work.
If you downloaded a ZIP, download a fresh copy and run its `./install.sh` again.

### Requirements

- An X11 session (`xwallpaper` is an X11 application)
- Python 3, GTK 3, and PyGObject
- `xwallpaper`
- `xrandr`

To remove the executable and menu entry:

```sh
./install.sh uninstall
```

Uninstalling keeps saved wallpaper preferences.

## Keeping the wallpaper after a restart

Add this line once to whatever your session runs at login. The app shows the
exact line, with the full path for your install, under **Restore at login** in
its sidebar:

```sh
/home/you/.local/bin/xwallpaper-gui --restore
```

| Setup | Where the line goes |
| --- | --- |
| `startx` | `~/.xinitrc`, before the final `exec` line |
| DWM with the autostart patch | `~/.local/share/dwm/autostart.sh` |
| i3 | `exec --no-startup-id /home/you/.local/bin/xwallpaper-gui --restore` in `~/.config/i3/config` |
| Display manager (LightDM, SDDM, …) | `~/.xprofile`, or `~/.xsessionrc` on Debian and Devuan |

Use **Copy** to put the line on the clipboard. After your next login, the app
shows under the line when the restore last ran, or that it has not run since
the computer started, which means the line is in a file your session doesn't
run.

`--restore` applies the last wallpaper you applied, with its layout and display,
so the line never needs changing when you pick a new wallpaper. Use the full
path: `~/.local/bin` is often not on `PATH` while startup scripts run.

In `~/.xsessionrc` or `~/.xprofile`, end the line with `|| true`:

```sh
/home/you/.local/bin/xwallpaper-gui --restore || true
```

These files are sourced by the login script rather than run on their own, and
Debian's `/etc/X11/Xsession` stops at the first failing command (`set -e`). If
the saved wallpaper has been deleted or its display unplugged, `--restore`
exits with an error, and without `|| true` that ends the login before the
desktop starts.

The app never edits startup files itself. Earlier versions added a block marked
`# BEGIN xwallpaper-gui wallpaper` to `~/.xinitrc` and DWM's `autostart.sh`.
Delete those blocks when you add the restore line: each holds a fixed command
for an old wallpaper, and DWM runs `autostart.sh` after `~/.xinitrc`, so a
leftover block there brings the old wallpaper back at every login.

Settings are stored in
`$XDG_CONFIG_HOME/xwallpaper-gui/settings.json`, or
`~/.config/xwallpaper-gui/settings.json` when that variable is unset.

## Limitations

- X11 only.
- Different images can be applied to displays one at a time; there is no
  multi-display arrangement editor yet.
- Very large or remote wallpaper collections may take time to scan, but scanning
  and thumbnail decoding run in the background so the interface stays usable.

## AI Notice

AI-assisted tools were used during the development of this project.
