# XWallpaper GUI

A Python/GTK wallpaper browser for X11 that applies wallpapers with `xwallpaper`.

## Requirements

- An X11 session
- Python 3, GTK 3, and PyGObject
- `xwallpaper`
- `xrandr`

## Install

Open a terminal and run:

```sh
git clone https://github.com/8bitwise/xwallpaper-gui.git
cd xwallpaper-gui
./install.sh
```

Run `./install.sh` as your normal user, **without `sudo`**. If requirements are
missing, it offers to install them on Debian, Ubuntu, Linux Mint, and Arch-based
systems, which may ask for your password. Run `./install.sh check` to only check
the requirements.

If you restore the wallpaper at login from `~/.xsessionrc` or `~/.xprofile`,
end the line with `|| true`:

```sh
/home/you/.local/bin/xwallpaper-gui --restore || true
```

Debian's `/etc/X11/Xsession` stops at the first failing command, so if the saved
wallpaper is gone, a failing `--restore` would end the login before the desktop
starts.
