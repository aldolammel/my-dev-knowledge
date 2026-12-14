#### Python > Django > Models
# Deleting all `migrations` files

---
## Before:
- Assuming you built the Django placing its sub-apps in `/apps/` folder.

---
## Deleting all migration files:
```bash
find apps -path "*/migrations/*.py" ! -name "__init__.py" -delete
```

---
## Do you need restore your seeding data-migration?
[/python/web-development/django/5-data-migration-and-uploads/data-migration/restoring-seed](/python/web-development/django/5-data-migration-and-uploads/data-migration/restoring-seed.md)







