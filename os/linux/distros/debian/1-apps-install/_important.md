#### OS > Linux
# `.deb` files versus Snap versus Flatpak

---
### Snap Disadvantages
- Slower startup - First launch is significantly slower due to snap confinement
- File system access issues - Can't easily access files outside home directory
- Theme integration problems - May not match your system theme perfectly
- Larger disk space - Each snap includes its own dependencies
- Updates can't be delayed - Updates automatically when available
### DEB Advantages
- Better performance - Faster startup, native integration
- Full system integration - Proper theme support, easier file access
- Smaller footprint - Shares system libraries
- Controllable updates - Updates when YOU run sudo apt upgrade
- Better for development - Easier to work with local files
### [Flatpak](os/linux/distros/debian/1-apps-install/basic-apps/using-flatpak/_flatpak.md) Advantages
- Newer app versions
- Get latest releases without waiting for Ubuntu's repository freeze
- Cross-distro compatibility
- Same package runs across Ubuntu, Fedora, Arch, etc.
- Controllable updates
- Updates only when YOU run flatpak update (no forced auto-updates)
- Better runtime sharing
- Deduplicates shared runtimes across Flatpak apps to save some space
- Granular permissions
- Easy to adjust filesystem and device access via CLI or Flatseal Flatpak
### Flatpak Disadvantages
- Larger disk space, runtimes and bundled libraries take significantly more storage than DEB packages
- Needs extra permission overrides to access files outside your home directory
- GTK/Qt themes may not always match your desktop theme out of the box
- Not ideal for CLI/system tools

---

That said:

==IMPORTANT==
When you run `sudo apt install <package>`, APT searches through its package index, a db of all available packages from repositories you've already added to your system. This index is created and updated when you run `sudo apt update`.

Prepare the system & install the basic apps: [/os/linux/distros/debian/1-apps-install/0-preparing-the-system](/os/linux/distros/debian/1-apps-install/0-preparing-the-system.md)

Install other apps: [/os/linux/distros/debian/1-apps-install/1-installing-apps](/os/linux/distros/debian/1-apps-install/1-installing-apps.md)

To see current repositories stored: [/os/linux/distros/debian/1-apps-install/checking-app-is-in-repo-list](/os/linux/distros/debian/1-apps-install/checking-app-is-in-repo-list.md)

---
