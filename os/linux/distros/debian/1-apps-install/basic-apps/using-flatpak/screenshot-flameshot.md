#### OS > Linux > Debian > apt
# Office tool > Flameshot (screenshots)

---

Tool that provides smart screenshots.

---
## Before:
- Assuming you have installed the Flatpak and the Flathub: [/os/linux/distros/debian/1-apps-install/basic-apps/using-flatpak/\_flatpak](/os/linux/distros/debian/1-apps-install/basic-apps/using-flatpak/_flatpak.md)
- Currently (2027-01), the APT version has issues regarding 3 monitors once you cannot screenshot 2 of 3 monitors without moving window to the "right" monitor.

---
## Install:
```bash
flatpak install flathub org.flameshot.Flameshot
```

---
## Integration:
1. In Ubuntu Shortcuts (Ubuntu settings > Keyboard).
2. Disable the Debian/Ubuntu original "screenshot" shortcut.
3. Add a "Custom Shortcut" called "Flameshot".
4. In "Shortcut", set "Print".
5. In "Command", set the bash line below: 

```bash
flatpak run org.flameshot.Flameshot gui
```

6. Test it.
7. To configure which buttons you need, open the Flameshot manually and than Settings. (==Personal note==: settings exported in `Drive/softwares/office-tools/flameshot`)

---

Done.

---



