#### Python > Django > Migrations > Seeding
# Seeding: adding an initial app's data automatically (*Data migration*)

---

==Important:==
If you just wanna restore a seeding data-migration backup file (`_seed_initial_data.py`), forget this and use this checklist: [/python/web-development/django/5-data-migration-and-uploads/data-migration/restoring-seed](/python/web-development/django/5-data-migration-and-uploads/data-migration/restoring-seed.md)

---
## Before
- Assuming you are using UV.

---
## 1) Create in the sub-app root folder:
- [x] Create `/apps/subapp/_seed_initial_data.py` file to be used as backup. Place the instruction-header below in there:
```python
# THIS FILE is to be used as backup of a sub-app seeding data-migration.
# In any circunstance, never delete this file, and don't place it directly in migrations folder!
# WARNING PROD ENV: once it's applied as a migrations file, never do it again!
# More about: https://github.com/aldolammel/my-dev-knowledge/tree/main/python/web-development/django/5-data-migration-and-uploads/data-migration/seeding-initial-data-migration.md

# <here you will develop the data>
```

---
## 2) Which approach to create the seeding data:
- [ ] Make a decision:
	- 2A) The models I wanna make seed are using `TranslatableModel` ([parler](/python/web-development/django/component-libraries/django-parler/install.md)) or polymorphic.
	- 2B) The models I wanna make seed are not using anything mentioned above.

......................................

### Approach 2A
In `_seed_initial_data.py` create the data like this:
==Critical:== don't import anything here once migration's don't work like this.
```python
# Critical: don't import anything here, migrations don't work like this.

MODEL_CLASS_NAME_A = (
    {
        "code": "pioneer",  # shared (non-translated) fields stay at the top level
        # "origin": "uk",   # e.g. FK resolved by code, same as in 3B
        "translations": {
            "en": {"name": "Pioneer", "desc": "Lorem ipsum..."},
            "pt-br": {"name": "Pioneiro", "desc": "Lorem ipsum..."},
        },
    },
    # ...
)


def _seed_translated(model, translation_model, rows, lookup):
    """Seed master rows (shared fields) and their translation rows (one per language)."""
    for row in rows:
        master, _ = model.objects.get_or_create(
            **{field: row[field] for field in lookup},
            defaults={
                key: value
                for key, value in row.items()
                if key not in lookup and key != "translations"
            },
        )
        for language_code, fields in row["translations"].items():
            translation_model.objects.get_or_create(
                master=master,
                language_code=language_code,
                defaults=fields,
            )


def seed_initial_data(apps, schema_editor):
    def get_model(name):
        return apps.get_model("subapp_name_here_as_snake_case", name)

    _seed_translated(
        get_model("ModelClassNameA"),
        get_model("ModelClassNameATranslation"),  # parler's default translation model name
        MODEL_CLASS_NAME_A,
        lookup=("code",),
    )
```

......................................

### Approach 2B
In `_seed_initial_data.py` create the data like this:
==Critical:== don't import anything here once migration's don't work like this.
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
    """Func that repeat the populate action for all models involved. Try do not touch it!"""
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

    # Independent tables (those with no mention to other table here):
    _seed(get_model("ModelClassNameA"), MODEL_CLASS_NAME_A, lookup=("code",))
    _seed(get_model("ModelClassNameC"), MODEL_CLASS_NAME_C, lookup=("name",))
    _seed(get_model("ModelClassNameD"), MODEL_CLASS_NAME_D, lookup=("slug",))
    #...
	
	# Related tables:
	# DEV INFO: In case the seeding doesn't need this, delete this entire block!
    ModelClassNameB = get_model("ModelClassNameB")  # Parent always first!
    _seed(ModelClassNameB, MODEL_CLASS_NAME_B, lookup=("code",))
    qs_model_class_name_b = {obj.code: obj for obj in ModelClassNameB.objects.all()}  # Never resolve parent using auto-increment id!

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
## 3) ==(WARNING)== Clean the db and migrations folders:
- [ ] Assuming you have [a brand new database](/python/web-development/django/3-1-models-database/1-recreate-database/drop-and-recreate-db.md) ready for seeding test, and [all migrations folders in the sub-apps clean](/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations.md), only with their `__init__.py` file.

---
## 4) Run the very first `makemigrations` and `migrate` commands:
- [ ] It must create the `/apps/subapp/migrations/0001_initial.py` what is the dependency for the next migration file you will generate.
```bash
uv run manage.py makemigrations
uv run manage.py migrate
```

---
## 5) Generate an empty migration file:
- [ ] Generate the empty file:
```bash
uv run manage.py makemigrations <subapp_name_here> --empty --name seed_initial_data
```
The result should be a `/apps/subapp/migrations/0002_seed_initial_data` file, for example.

---
## 6) Bringing your seeding file to the migration file:
- [ ] Open the previously generated `/apps/subapp/migrations/0002_seed_initial_data.py` and place the content of the `_seed_initial_data.py` in the right place:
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
## 7) Test it migrating:
- [ ] 7.1) Make the migration.
```bash
uv run manage.py migrate
```

- [ ] 7.2) Create the superuser for the CMS: [/python/web-development/django/3-1-models-database/0-installing-and-adminUser/creating-admin-user](/python/web-development/django/3-1-models-database/0-installing-and-adminUser/creating-admin-user.md)
      
- [ ] 7.3) Run the app and check if all data make sense: [/python/web-development/django/\_running-app](/python/web-development/django/_running-app.md)

---
## 8) Flag and backup:
- [ ] 8.1) Don't delete the `_seed_initial_data.py`. Keep that file in the project. It should be seeding backup once you could clean the `migrations` folder for any reason and lose seeding.
- [ ] 8.2) Flag all sub-app model classes that are covered by seeding. It helps your future self to remember to update seeding data for next initial migration when needed.
```python
# models.py:

class Something(...):
	"""ATTENTION: this model's seeding in _seed_initial_data.py."""
```

---

Done.

---





