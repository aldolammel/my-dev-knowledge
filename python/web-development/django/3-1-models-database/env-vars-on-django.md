#### Python > Django > Models
# Calling back-end environment variables

---
## Using django-environ lib:
PRE) Lib installation: [/python/web-development/django/Env-Var-Managers/django-environ/installation-and-integration](/python/web-development/django/Env-Var-Managers/django-environ/installation-and-integration.md)

E.g. in `/core/settings.py`:
```python
from pathlib import Path
import environ

# Environment Variables, basic:
BASE_DIR = Path(__file__).resolve().parent.parent
environ.Env.read_env(BASE_DIR / ".env")  # Take environment variables from .env file.
env = environ.Env(DEBUG=(bool, False))  # Initialize environment variables.
# Environment Variables, callers:
DEBUG = env("DEBUG")
SECRET_KEY = env("SECRET_KEY")

```

---
## SETTINGS.PY MODEL WITH REAL ENV VARS BEEN CALLED:
[/python/web-development/django/z-project-examples/proj-aldolammel-style/core/settings.py](/python/web-development/django/z-project-examples/proj-aldolammel-style/core/settings.py)





