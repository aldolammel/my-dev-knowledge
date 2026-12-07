#### OS > Linux > Debian
# Checking the current apt-update repo list

---

Checking all repos (using old deb formats and new "URIs" ones):
```bash
grep -r -E "^(deb|Types:|URIs:)" /etc/apt/sources.list.d/
```

Only for a specific app:
```bash
grep -r "<app_name>" /etc/apt/sources.list.d/
```

If it's there, check if the apt-update is considering that:
```bash
sudo apt update | grep -i <app-name>
```

More details about a repos (which priority, etc):
```bash
apt-cache policy
```
Or:
```bash
apt-cache policy <app_name>
```

==IMPORTANT:==
500 = It's just a how high that version of the app will be considered by apt-update when you upgrade the system.

---
## Renaming a repo (to disable or enable):
If you wanna disable a repo, just include a `.disabled` as its suffix. To enable the repo, remove that suffix.
[/os/linux/terminal-basic-commands](/os/linux/terminal-basic-commands.md)
## Removing a repo:
/xxxxxxxxxxxxxxxxxxx
