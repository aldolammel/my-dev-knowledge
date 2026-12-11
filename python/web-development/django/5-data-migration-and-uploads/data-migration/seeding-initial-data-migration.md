#### Python > Django > Migrations > Seeding
# Seeding: adding an initial app's data automatically (*Data migration*)

---

==WARNING:== this is NOT to maintain/force a content in a system, protecting them against changes and deletion. If you need this kind of approach, you're looking for [signals' seeding](/xxxxxxxxxxxxxxxxxxxxxxxxxx.md).

---
## Before
- Assuming you have a brand [new database](/python/web-development/django/3-1-models-database/1-recreate-database/drop-and-recreate-db.md) and a absolutely [clean migrations folders](/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations.md) in your Django app.
- Assuming you are using UV.

---
## 1) Run the very first `makemigrations` and `migrate` commands:
- [x] It must create the `/apps/subapp/migrations/0001_initial.py` what is the dependency for the next migration file you will generate.
```bash
uv run manage.py makemigrations
uv run manage.py migrate
```

---
## 2) Generate an empty migration file:

- [x] 2.1) Generate the empty file:
```bash
uv run manage.py makemigrations <subapp_name_here> --empty --name seed_initial_data
```
The result should be a `/apps/subapp/migrations/0002_seed_initial_data` file, for example.

- [x] 2.2) Create a separated file in `/apps/subapp/_seed_initial_data.py` that will be used as backup out of `migrations` folder. Create it and place this header in there:
```python
# THIS FILE is to be used as backup of this sub-app seeding. Don't place it directly in migrations folder without manually generate an empty migration file, nor delete this file!
# More about: https://github.com/aldolammel/my-dev-knowledge/tree/main/python/web-development/django/5-data-migration-and-uploads/data-migration/seeding-initial-data-migration.md

# <here you will develop the data>
```

---
## 3) Which approach to create the `_seed_initial_data`:
- [x] Make a decision:
	- 3A) Models here are using `TranslatableModel` ([parler](/python/web-development/django/component-libraries/django-parler/install.md)) or polymorphic.
	- 3B) Models here has no these things mentioned above.

...................
### Approach 3A

Soon...

...................
### Approach 3B

**Create the content:**
==Critical:== don't import anything here once migration's files don't work like this.
```python
MODEL_CLASS_NAME_A = (
    {
        "code": "aircraft-spitfire",
        "name": "Spirtfire Mk IX",
        "origin": "uk",
        "desc": "Lorem ipsum...",
        # ...
    },
    {
        "code": "aircraft-mosquito",
        "name": "Mosquito Mk VI",
        "origin": "uk",
        "desc": "Lorem ipsum...",
        # ...
    },
    # ...
)
MODEL_CLASS_NAME_B = (
    {
        "code": "uk",
        "name": "United Kingdom",
        "desc": "Lorem ipsum...",
        # ...
    },
    # ...
)
# ...


def _seed(model, rows, lookup):
    """Function that repeat the populate action for all model classes involved."""
    for row in rows:
        model.objects.get_or_create(
	        # Only lookup fields (primarily those declared in model `unique`/`Meta.constraints`):
            **{field: row[field] for field in lookup},
            # All other fields:
            defaults={key: value for key, value in row.items() if key not in lookup},
        )


def seed_initial_data(apps, schema_editor):
	"""Primary seed function."""
	
    def get_model(name):
	    """Taking the current (empty) model to be used by _seed()."""
        return apps.get_model("subapp_name_here_as_snake_case", name)  # <--------- HERE, RENAME ONLY THE SUBAPP!

    # Independent tables:
    _seed(get_model("ModelClassNameA"), MODEL_CLASS_NAME_A, lookup=("code",))
    _seed(get_model("ModelClassNameB"), MODEL_CLASS_NAME_B, lookup=("code",))

    # Parent first, then the tables that point to it:
    ModelClassNameB = get_model("ModelClassNameB")
    _seed(ModelClassNameB, MODEL_CLASS_NAME_B, lookup=("code",))

    # Resolve the parent by its code, never by an auto-increment id:
    qs_model_class_name_b = {obj.code: obj for obj in ModelClassNameB.objects.all()}

    _seed(
        get_model("ModelClassNameA"),
        [{**row, "model_class_name_b": qs_model_class_name_b[row["model_class_name_b"]]} for row in MODEL_CLASS_NAME_A],
        lookup=("model_class_name_b", "name"),
    )
    _seed(
        #...
    )
    _seed(
        #...
    )
```
More about *lookup* fields: [/python/web-development/django/3-1-models-database/field-lookups](/python/web-development/django/3-1-models-database/field-lookups.md)

---
## 4) Bringing your seeding file to the migration file:
- [x] Open the previously generated `/apps/subapp/migrations/0002_seed_initial_data.py` and place the content of the `_seed_initial_data.py` in the right place:
```python
from django.db import migrations

# PLACE THAT HERE WITHOUT THAT INTRUCTION-HEADER, OF COURSE! <--------------------

class Migration(migrations.Migration):
    # this is auto-created:
    dependencies = [
	    # ...
    ]

    # Be aware here:
    operations = [
        migrations.RunPython(seed_initial_data, migrations.RunPython.noop), # <------- DONT FORGET THIS!
    ]
```

---
## 5) Test it migrating:
- [x] 5.1) Make the migration.
```bash
uv run manage.py migrate
```

- [x] 5.2) Create the superuser for the CMS: [/python/web-development/django/3-1-models-database/0-installing-and-adminUser/creating-admin-user](/python/web-development/django/3-1-models-database/0-installing-and-adminUser/creating-admin-user.md)
      
- [ ] 5.3) Run the app and check if all data make sense: [/python/web-development/django/\_running-app](/python/web-development/django/_running-app.md)

---
## 6) Flag and backup:
- [ ] 6.1) Don't delete the `_seed_initial_data.py`. Keep that file in the project. It should be seeding backup once you could clean the `migrations` folder for any reason and lose seeding.
- [ ] 6.2) Flag all sub-app model classes that are covered by seeding. It helps your future self to remember to update seeding data for next initial migration when needed.
```python
# models.py:

class Something(...):
	"""ATTENTION: this model's seeding in _seed_initial_data.py."""
```

---

Done.

---





