#### Python > Django > Database
# Dropping and creating the database

---
## Before:
- Assuming you are using any database compatible with Django: [/python/web-development/django/3-1-models-database/0-installing-and-adminUser/\_define-the-database](/python/web-development/django/3-1-models-database/0-installing-and-adminUser/_define-the-database.md)
- Assuming you deleted all migration files: [/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations](/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations.md)
- Assuming you are active in the project's environment.

---

==Attention for multilingual projects:==
If your app is multilingual and are using `prefix_language` mandatory, your new db must be created and, right after, you must include on language table at least one language for you be able to use the CMS! So be aware of this!

---
## Approach: reset dropping and recreating the *public schema*:
To preserve the db itself and its connection to the project, drop and re-create the db *public schema*. It would be enough as db reset:

Using UV:
```bash
uv run manage.py dbshell <<'EOF'
DROP SCHEMA public CASCADE;
CREATE SCHEMA public;
EOF
```
So:
```bash
uv run manage.py makemigrations
```
And then:
```bash
uv run manage.py migrate
```

---
## Approach: total reset, dropping and recreating the entire db:
```bash
dropdb <your_db_name> && createdb <your_db_name>
```
And then (using UV):
```bash
uv run python manage.py migrate
```

---
## Approach: manually deleting and recreating the database:
        
**1)** Delete the current database:
- PostgreSQL: [/database/PostgreSQL/deleting-db](/database/PostgreSQL/deleting-db.md)
- MySQL: soon...
- MariaDB: soon...
- SQLite: soon...

**2)** Create the new database:
- PostgreSQL: [/database/PostgreSQL/creating-db-locally](/database/PostgreSQL/creating-db-locally.md)
- MySQL: soon...
- MariaDB: soon...
- SQLite: soon...

**3)** (If applicable) Make sure you are in the right versioning branch: [/versioning/git/command-checkout](/versioning/git/command-checkout.md)
            
**4)** Delete all migration-folder content (except the dunder init):
- Delete all migrations files: [/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations](/python/web-development/django/3-1-models-database/1-recreate-database/deleting-all-migrations.md)
- Check if you are visualizing the `__pycache__` folder. It should be deleted too, but the project settings could be hidden them!

**5) And keep going:**
1. Edit your `.env` file as needed (the new db name, for example);
2. BE AWARE: close all Terminals/Prompts you ran with the old `.env` before (it avoids issues with old environment variables)
3. Run `makemigrations` for every sub-apps, and then run `migrate` for them;
4. (If applicable) If you'll use the CMS, run `createsuperuser` command;
5. (If applicable) For multilingual apps, and have `prefix_language` mandatory, add manually at least one language in the language table for you are allowed to use the CMS;
6. Test Django: [/python/web-development/django/1-install-and-first-steps/2.1-installed-project-testing](/python/web-development/django/1-install-and-first-steps/2.1-installed-project-testing.md)

---
