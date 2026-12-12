#### Python > Django > Signals
# Seeding: how to create an instance automatically and protect the data for now on

---

If you want to automatically populate ([seeding](/concepts-dev/seeding.md)) your database with pre-defined data and protect it against changes and deletion, use [signals](/python/web-development/django/7-middlewares-and-signals/signals/_basic-signals.md). 

---
## Signals' seeding approaches:
For repeatable seeding, development fixtures, or data maintenance, create an initial data and a re-check after each new `makemigrations` command:
- Auto seeding (create) a singleton and re-check: [/python/web-development/django/7-middlewares-and-signals/signals/seeding-singleton](/python/web-development/django/7-middlewares-and-signals/signals/seeding-singleton.md)
- Auto seeding (create) multiple instances and re-check: [/python/web-development/django/7-middlewares-and-signals/signals/seeding-multi-instances](/python/web-development/django/7-middlewares-and-signals/signals/seeding-multi-instances.md)

---
## For initial data only, without protection against changes and deletion:
[/python/web-development/django/5-data-migration-and-uploads/data-migration/seeding-initial-data-migration](/python/web-development/django/5-data-migration-and-uploads/data-migration/seeding-initial-data-migration.md)



