#### Python > Django > Authenticated Users
# Front-end doesn't need user authentication

---

If you need user registration through [CMS](/concepts-dev/cms.md) only, without the necessity of creating or updating users from app's [front-end](/concepts-dev/end-frontend.md), so this roadmap is the simplest solution.

---
## Before:
- [ ] Check the project's documentation to make sure it doesn't need a front-end user authentication too. If you need, check the best solution here: [/python/web-development/django/3-1-models-database/3-users/\_users-auth-setup](/python/web-development/django/3-1-models-database/3-users/_users-auth-setup.md)

---       
## 1) Define `AUTH_USER_MODEL` in Django core:
- [ ] Implementing the `settings.AUTH_USER_MODEL` solution: [/python/web-development/django/3-1-models-database/3-users/importing-users](/python/web-development/django/3-1-models-database/3-users/importing-users.md)

---
## 2) Create a relationship between the Django User class/table with another one:
In a `models.py` file, import the Django Core model, and in a model class create a new attribute, choose an appropriated [field class](/python/web-development/django/3-1-models-database/field-classes.md) and, then, connect the model with the Django users. E.g.: `/apps/your_subapp/models.py`:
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

---   
## 3) Run `makemigrations` and `makemigration`!

---
## 4) (Optional) Making CMS to record who has created and/or updated something:
- [ ] 4.1) In the same model in `models.py`, tell to the database who is using this model instance(s):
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
- [ ] 4.2) In the `admin.py`, ask for the CMS form notifies the model-class who is the user creating/editing things:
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

Done.

---
## Make sure you know how to import a user:
[/python/web-development/django/3-1-models-database/3-users/importing-users](/python/web-development/django/3-1-models-database/3-users/importing-users.md)

