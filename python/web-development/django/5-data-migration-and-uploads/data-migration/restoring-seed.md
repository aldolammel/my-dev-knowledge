#### Python > Django > Migrations > Seeding
# Restoring a existing seed data-migration file (`_seed_initial_data.py`)

---
## Before:
- Assuming you have built the project data-migration file for every sub-app that demand it: [/python/web-development/django/5-data-migration-and-uploads/data-migration/seeding-initial-data-migration](/python/web-development/django/5-data-migration-and-uploads/data-migration/seeding-initial-data-migration.md)
- (Only for [dev env](/concepts-dev/environment-development-dev.md)) It's not mandatory to clean your current database, nor the migrations folders involved (but if you need help for this, [cleaning db](/python/web-development/django/3-1-models-database/1-recreate-database/drop-and-recreate-db.md) and [deleting migrations folders content](/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations.md).
---
## 1) Generate an empty migration file:
Generate the empty migration file for every sub-app that you have a seed file to use:
```bash
uv run manage.py makemigrations <subapp_name_here> --empty --name seed_initial_data
```
The result should be a `/apps/subapp/migrations/00XX_seed_initial_data` file, for example.

---
## 2) Bringing your seeding file to the migration file:
- [ ] Open the previously generated `/apps/subapp/migrations/00XX_seed_initial_data.py` and place the content of the `_seed_initial_data.py` in the right place:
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

Repeat this for every sub-app you have an `_seed_initial_data.py` to use for populate a migrations file.

---
## 3) Once you set all migrations files:
Run `migrate` and `createsuperuser` commands, and, finally, test it! 

---

Done.

---



