#### Python > Django > Admin (CMS)
# Registering a model to be managed by Django CMS:

---
## Make a decision:
- A) Management of the data on the CMS but without customization.
- B) Management of the data on the CMS and with customization.

..............

### Management without customization
In case you wanna just make the model instances visible on the CMS, do it `in /apps/subapp/admin.py`:
```python
from django.contrib import admin
# Importing the models of this sub-app:
from . import models

# Reserved space for those models you wanna customize something...

# Registering models:
admin.site.register(models.Something)
```
Check the result, running the Django server/app: [/python/web-development/django/\_running-app.md](/python/web-development/django/_running-app.md)

..............

### Management with customization
In case you wanna not just make the model instances visible on the CMS, but also customize what data and how it is shown, do it `in /apps/subapp/admin.py`:
```python
from django.contrib import admin
# Importing the models of this sub-app:
from . import models

@admin.register(models.Something)  # This method of registering uses a decorator (@admin) to do it!
class SomethingAdmin(admin.ModelAdmin):  # This 'Admin' as suffix in the classname is a convention.
	# Using the admin class scope here you can do many custom things...
	# ...
```

---




