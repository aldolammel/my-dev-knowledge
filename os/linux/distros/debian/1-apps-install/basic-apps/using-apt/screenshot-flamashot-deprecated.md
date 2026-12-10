#### OS > Linux > Debian > apt
# Office tool > Flameshot (screenshots) - BUGGED

---

==Use the FLATPAK version here:== [/os/linux/distros/debian/1-apps-install/basic-apps/using-flatpak/screenshot-flameshot](/os/linux/distros/debian/1-apps-install/basic-apps/using-flatpak/screenshot-flameshot.md)

Tool that provides smart screenshots.

---
## Before:
- Assuming you have installed the Flatpak and the Flathub: [/os/linux/distros/debian/1-apps-install/basic-apps/using-flatpak/\_flatpak](/os/linux/distros/debian/1-apps-install/basic-apps/using-flatpak/_flatpak.md)
- Currently (2027-01), the APT version has issues regarding 3 monitors once you cannot screenshot 2 of 3 monitors without moving window to the "right" monitor.

---
## Install:
Best/fastest version: `Flameshot v12.1.0`. I tried the v13.3.0 and that was absolute chaos!
By terminal (may not the latest version):
```bash
sudo apt install -y flameshot
```

Or by .deb file (latest version): https://github.com/flameshot-org/flameshot

---

Integration (CRITICAL):

Problematic versions in Ubuntu using GUI wayland and multi-monitors. Best/fastest version: `Flameshot v12.1.0`. I tried the v13.3.0 and that was absolute chaos!

        1) DON'T set to start with system;

        2) In Ubuntu Shortcuts (Ubuntu settings > Keyboard):

            2.1) Disable the ubuntu original "screenshot" shortcut;

            2.2) Add a "Custom Shortcut" called "Flameshot";

                command: /bin/sh -c 'flameshot gui'
                shortcut: Print

        3) Test it. If okay, restart the system and try again (without opening Flameshot).

---
## Removing:
```bash
sudo apt remove flameshot
```
Check it:
```
flameshot --version
```

---
