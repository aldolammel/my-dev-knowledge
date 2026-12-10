[seeding-singleton](/python/web-development/django/7-middlewares-and-signals/signals/seeding-singleton.md)
#### Python > Django > Signals > Seeding
# Creating multiple instances automatically after a migration command

---
## Before:
1. You must have your model classes done: [/python/web-development/django/3-1-models-database/\_model-class-model.py](/python/web-development/django/3-1-models-database/_model-class-model.py)

---
## 1) Create the function where you are creating those instances you need:
In `/apps/subapp/consts.py`:
```python
#...

# OTHERS
DIC_INITIAL_SEED_DATA = {
	"fruits": (
		{
			"name": "Orange",
			"domain": "https://www.orange.com/",
			"is_active": True,
		},
		{
			"name": "Bannana",
			"domain": "https://www.banana.com/",
			"is_active": False,
		},
		{
			"name": "Limon",
			"domain": "https://limon.com/",
			"is_active": True,
		},
	),
	"languages": (
		{"name": "English", "code": "en", "supported_ui": True},
		{"name": "Portuguese", "code": "pt", "supported_ui": False},
		{"name": "French", "code": "fr", "supported_ui": False},
		{"name": "German", "code": "de", "supported_ui": False},
		{"name": "Italian", "code": "it", "supported_ui": False},
		{"name": "Spanish", "code": "es", "supported_ui": False},
	),
}
```
Tip: don't include auto-created fields like automatic-slug creation based on a title, for example. 

In `/apps/subapp/signals.py` (if it doesn't exist yet, create it):
```python
from typing import cast
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from . import consts, models

@receiver(post_migrate)
def seed_initial_subapp_data(sender, **kwargs):
	"""Create baseline fruits and language records for new installations post-first-migration."""
	if sender.name != "apps.fruits":
		return
	
	for fruits_data in consts.DIC_INITIAL_SEED_DATA["fruits"]:
		models.Fruits.objects.get_or_create(
			# Lookup fields only (unique=True):
			name=fruits_data["name"],
			# Those fields that are not lookup fields (unique=False):
			defaults={
				"domain": cast(str, fruits_data["domain"]),
				"is_active": cast(bool, fruits_data["is_active"]),
			},
		)
	
	for language_data in consts.DIC_INITIAL_SEED_DATA["languages"]:
		models.Language.objects.get_or_create(
			# Lookup fields only (unique=True):
			code=language_data["code"],
			name=language_data["name"],
			# Those fields that are not lookup fields (unique=False):
			defaults={
				"supported_ui": cast(bool, language_data["supported_ui"]),
			},
		)
```
More about *lookups*: [/python/web-development/django/3-1-models-database/field-lookups](/python/web-development/django/3-1-models-database/field-lookups.md)

---
## 2) Connect signals to the `apps.py`:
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
## 3) (Optional) Flag models that are seeding:
In `/models.py`:
```python
class Something(...):
	"""ATTENTION: this model's seeding in consts.DIC_INITIAL_SEED_DATA."""

```

---
## 4) (Optional) Blocking the deletion of seed instances:
[/python/web-development/django/4-cms-admin/1-customizing/removing-cms-permission-to-delete](/python/web-development/django/4-cms-admin/1-customizing/removing-cms-permission-to-delete.py)

---
## 5) (Optional) Blocking the addition of new instances:
[/python/web-development/django/4-cms-admin/1-customizing/removing-cms-permission-to-add](/python/web-development/django/4-cms-admin/1-customizing/removing-cms-permission-to-add.py)

---
## 6) Done!
Now, every time the `migrate` command is run, Django will execute that function, making sure those instances exist!

---
## Auto seeding for a Singleton too?
[/python/web-development/django/7-middlewares-and-signals/signals/seeding-singleton](/python/web-development/django/7-middlewares-and-signals/signals/seeding-singleton.md)
