#### Python > Django > Authenticated Users
# Importing Django Users

---
## Before:
Both methods access Django's user model, but there's an important architectural difference:

When you `import User`, you're importing the Django default model that has no potential project customizations within.
```python
from django.contrib.auth.models import User  # NOT recommended!
```

When you `import get_user_model`, you dynamically retrieve whatever user model is configured in the Core Settings, much more future-proof:
```python
from django.contrib.auth import get_user_model  # RECOMMEDED!
from . import models

User = get_user_model()  # This is looking for the User class through the /core/settings.py ;)

# E.g. creating a var with the User model:
model = models.User  # BAD!
model = User         # RIGHT!
```

---

In case you want to connect all authenticated users to another model: 

---
## 1) Define the `AUTH_USER_MODEL` var in Django core:
Explicit define who is the `AUTH_USER_MODEL` for the app through the  `/core/settings.py` file.

For projects that's not using `accounts` or other user management customization:
```python
# Authentication
AUTH_USER_MODEL = 'auth.User'  # Addressing the Django default solution.
```
If you will implement the `accounts` sub-app later, don't worry, later you can easily come here again and point the `AUTH_USER_MODEL` to the right model.

For projects that is using `accounts` sub-app (or similar) to manage its users:
```python
# Authentication
AUTH_USER_MODEL = 'accounts.User'  # '<subapp_name>.<user_model_class>'
```

---
## Basic about users:
[/python/web-development/django/3-1-models-database/3-users/_users-auth-setup](/python/web-development/django/3-1-models-database/3-users/_users-auth-setup.md)







        