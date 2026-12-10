#### Python > Django > Signals > Seeding
# Creating a singleton instance automatically after a migration command

---

## Before:

1. What is singleton: [/concepts-dev/singleton](/concepts-dev/singleton.md)
2. You already created your model class singleton: [/python/web-development/django/3-1-models-database/singleton.py](/python/web-development/django/3-1-models-database/singleton.py)
3. You already create your admin model class for this singleton: [/python/web-development/django/4-cms-admin/singleton.py](/python/web-development/django/4-cms-admin/singleton.py)

---
## 3) In `signals.py`:
In `/apps/subapp/signals.py` (if it doesn't exist yet, create it):
```python
from django.db.models.signals import post_migrate
from django.dispatch import receiver


@receiver(post_migrate)
def create_subappname_singleton(sender, **kwargs):
	"""Auto-seed to ensure the PagexSettings singleton exists right after migrate."""
	singleton = sender.get_model("ModelClassNameHere")
	singleton.get_settings()
```

---
## 4) Connect signals to the `apps.py`:
In `/apps/subapp/apps.py`:
```python
from django.apps import AppConfig


class YourSubappConfig(AppConfig):
    #...
    name = "apps.your_subapp"

    def ready(self):
        from . import signals
```

---
## 5) Done!
Now, every time the `migrate` command is run, Django will execute that function, making sure those instances exist!

---
## Auto seeding for model instances that should be available since the beginning?
[/python/web-development/django/7-middlewares-and-signals/signals/seeding-multi-instances](/python/web-development/django/7-middlewares-and-signals/signals/seeding-multi-instances.md)
