#### Python > Django
# User authentication setup

---
## Before:
- If your project doesn't need any kind of user validation, even audit of instances' creation/modification on CMS, just skip this roadmap.

---
## 1) Define `AUTH_USER_MODEL` in Django core:
- [x] Implementing the `settings.AUTH_USER_MODEL` solution: [/python/web-development/django/3-1-models-database/3-users/importing-users](/python/web-development/django/3-1-models-database/3-users/importing-users.md)

---
## 2) (Optional) Auditing for creation and modification:
All dynamic projects that have users creating content on the CMS, for security and management reasons, demand at least a minimal level of auditing.

- [x] 2.1) In a `models.py` file, import the Django Core model, and in a model class create a new attribute, choose an appropriated [field class](/python/web-development/django/3-1-models-database/field-classes.md) and, then, connect the model with the Django users. E.g.: `/apps/your_subapp/models.py`:
```python
from django.conf import settings

class SomethingModel(models.Model):
	# ...
	updated_by = models.ForeignKey(  # ForeignKey is a great field-class choice for most cases to create a relationship with User class!
		settings.AUTH_USER_MODEL,
		# ...
	)
```
A complete mixin model class example you take here: [/python/web-development/django/3-1-models-database/\_model-class-model.py](/python/web-development/django/3-1-models-database/_model-class-model.py)

- [x] 2.2) Update the database schema, running the commands `makemigrations` and `makemigration`!

- [x] 2.3) Making CMS to record who has created and/or updated something, so in the same model in `models.py`, tell to the db who is creating/editing a model instance:
```python
class SomethingModel(models.Model):
	#...

	def save(self, *args, **kwargs):
		'''Built-in method that's executed when the entry saving runs.'''
		# Runs full validation before saving:
		self.full_clean()
		# Retrieve the user from kwargs, default to None if not passed:
		user = kwargs.pop("user", None)
		# Set created_by if this is a new object:
		if not self.pk and user:
			self.created_by = user
		# Otherwise, set updated_by:
		elif user and user.is_authenticated and user != self.updated_by:
			self.updated_by = user
		# Saving:
		super().save(*args, **kwargs)
```

- [x] 2.4) In the `admin.py`, ask for the CMS form notifies the model-class who is the user creating/editing things:
```python
@admin.register(models.SomethingModel)
SomethingModelAdmin(admin.ModelAdmin):
	#...

	def save_model(self, request, obj, form, change):
		"""Built-in admin method that allows you to customize what happens when a model is saved through the Django CMS interface."""
		# Sending to models.py the current user in CMS:
		obj.save(user=request.user)
```

---

==Attention:== 
If you are in the very beginning of the back-end development, where it hasn't all its critical model classes developed, finish this roadmap in here because the user authentication for front-end, case you need it, it should be done later in the project!

---
## 3) (If applicable) Extending user authentication to the [front-end](/concepts-dev/end-frontend.md):

- [ ] If the app's front-end needs to show user data, *User Profile* page , even a simple user registration form, regardless what front-end solution the project requires, Django demands these settings: [/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth](/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth.md)

---

Done.

---
## How should I import a user:
[/python/web-development/django/3-1-models-database/3-users/importing-users](/python/web-development/django/3-1-models-database/3-users/importing-users.md)
## For your information, creating user registration support for front-end:
- For built-in Django solution (*Django Templates*): [/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-django-template](/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-django-template.md)
- Or for external front-end solution: [/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-external](/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-external.md)
