#### Python > Django > Router
# Sub-app `urls.py` file

---

==Just makin' it clear==
"Sub-apps" are every folder in the first level of `/apps/` folder that Django says they are "apps". Personally, I hate this name once, for me, "app" is just one thing I am developing with Django, so I call each folder inside `/apps/` as "sub-app" from my Django app. 

---

The `/apps/sub_app_name/urls.py` file is where you declare all endpoints, also called "routes" and "URLs", that belong specifically to a sub-app. 

Once you declare an endpoint here, it's expected the endpoint logic is already built through the same sub-app, through the `views.py` file!

Every sub-app's `urls.py` file MUST be tied to the `/core/urls.py`!

---
E.g. in `/your_subapp/urls.py`:
```python
from django.urls import path
from . import views

# NAMESPACE
# By convention, it defines the sub-app namespace:
# It'll be used, for example, when we create routes on templates and folders for them.
app_name = 'recipes'

...
```
Example using *class-based* method:
```python
...

# Declaring every sub-app endpoint (routes):
urlpatterns = [
    # http://localhost:8000/recipes or http://localhost:8000/recipes/index.html
    path('', views.RecipesList.as_view(), name='list_view'),
    # http://localhost:8000/recipes/1
    path('<int:pk>', views.RecipeDetail.as_view(), name='detail_view'),
    # Crucial: this 'name' above is the 'pattern name' you'll use to build the URL's in templates.
]
```
Example using *function-based* method:
```python
...

# Declaring every sub-app endpoint (routes):
urlpatterns = [
    # http://localhost:8000/recipes or http://localhost:8000/recipes/index.html
    path('', views.recipes, name='list_view'),
    # http://localhost:8000/recipes/1
    path('<int:recipe_id>', views.recipe, name='detail_view'),
    # Crucial: this 'name' above is the 'pattern name' you'll use to build the URL's in templates.
]
```

Initial `/apps/subapp/urls.py` file for your project: [/python/web-development/django/z-project-examples/proj-aldolammel-style/apps/sub_app_1/urls.py](/python/web-development/django/z-project-examples/proj-aldolammel-style/apps/sub_app_1/urls.py)

---
## (Optional) `urls_api.py`:
Real projects demand design decisions. Personally, I like to split what is endpoint to be used by Django itself from what will be used by external solutions like an external front-end framework (Vue, React, Angular). That said, this extra file can coexist with the original `urls.py` no problem:

In `/your_subapp/urls_api.py`, e.g.:
```python
#...

# Declaring REST-API routes when endpoint represents a collection + individual items that should follow REST verbs, so it's a resource:
router = DefaultRouter()
router.register("users", views.PublicUserViewSet, basename="public-user")
#...

# Declaring REST-API routes when endpoint is NOT a classic CRUD, just an action:
urlpatterns = [
	path("auth/login/", views.LoginView.as_view(), name="login"),
	#...
	*router.urls,  # Adding dynamically all resource-oriented routes in the Django 'urlpatterns' to be available in /core/urls.py!
]
```

Initial `/apps/subapp/urls_api.py` file for your project: [/python/web-development/django/z-project-examples/proj-aldolammel-style/apps/sub_app_1/urls_api.py](/python/web-development/django/z-project-examples/proj-aldolammel-style/apps/sub_app_1/urls_api.py)

---
## Path converters:
[/python/web-development/django/3-2-views-and-API/2-building-urls/path-converters](/python/web-development/django/3-2-views-and-API/2-building-urls/path-converters.md)


