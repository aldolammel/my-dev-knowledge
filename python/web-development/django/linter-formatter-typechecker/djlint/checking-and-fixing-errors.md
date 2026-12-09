#### Python > Django > Formatter & Type checkers > Djlint
# Checking and fixing errors

---
## Checking code errors (lint):
Using [UV](/python/package-manager/uv/_about-install-and-update.md):
```bash
# General scan:
uv run djlint . --check
# Or only in a specific folder:
uv run djlint apps/ --check
# Or only in a specific file:
uv run djlint apps/procedures/templates/procedures/detail.html --check
```
## Automatic fixing (lint):
Just include these flags: `--lint --reformat`
Using [UV](/python/package-manager/uv/_about-install-and-update.md):
```bash
# General fix:
uv run djlint . --lint --reformat
# Or only in a specific folder:
uv run djlint apps/ --lint --reformat
# Or only in a specific file:
uv run djlint apps/procedures/templates/procedures/detail.html --lint --reformat
```

---
