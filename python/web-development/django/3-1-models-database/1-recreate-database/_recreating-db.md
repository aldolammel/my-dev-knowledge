#### Python > Django > Database
# Re-creating the database

---
## If the db structure is good, and you just wanna erase its stored data:
Do a `flush` to delete all rows: [/python/web-development/django/3-1-models-database/1-recreate-database/clean-database](/python/web-development/django/3-1-models-database/1-recreate-database/clean-database.md)

---
## Re-creating just a sub-app table:

Before:
- Delete all migrations files: [/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations](/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations.md)

==NEVER TESTED!==
```bash
# recreate the database (adjust name/user to yours)
dropdb <subapp_name> && createdb <subapp_name_again>
```
And then run `makemigrations` and `migrate` commands.

---
## Delete and re-create the database


---
## How to re-install only Django:
[/python/web-development/django/1-install-and-first-steps/1-reinstall-new-copy](/python/web-development/django/1-install-and-first-steps/1-reinstall-new-copy.md)

