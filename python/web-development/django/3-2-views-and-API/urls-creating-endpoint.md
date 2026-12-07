#### Python > Django > API
# Creating API endpoint (`urls.py` / `urls_api.py`)

---
## Before:
- [ ] ==Assuming you have done the previous steps from this roadmap:== [/python/web-development/django/0-new-project/api](/python/web-development/django/0-new-project/api.md)
- [ ] Assuming you're using *Django Rest Framework*: [/python/web-development/django/component-libraries/django-rest-framework/_install](/python/web-development/django/component-libraries/django-rest-framework/_install.md)
- [ ] Assuming you already have the *View* (endpoint logic) created: [/python/web-development/django/3-2-views-and-API/view-sending-data](/python/web-development/django/3-2-views-and-API/view-sending-data.md)

---
## 1) Core setup:
In `/core/urls.py`, make sure you have declared once what is the sub-app API path and where its `urls_api.py` lives:
```python
#...

# CORE ENDPOINTS DECLARATION:
urlpatterns = [
    # ...
]

# CORE REST-API ENDPOINTS:
# Not language-prefixed!
urlpatterns += [
	# ...
	path("api/<subappname>/", include("apps.<subappname>.urls_api")),
]
```

---
## 2) Sub-app setup:
- [ ] 1.1) If you are creating a REST-API endpoint, there's nothing to include or modify in `/apps/subapp/urls.py` file! This one is just for endpoints used by Django itself when, for example, you're working with *Django Template*, admin stuff.

- [ ] 1.2) Make sure you already got the custom REST-API endpoint file: `/apps/subapp/urls_api.py`

---
## 3) Sub-app's endpoint creation:

- [ ] 3.1) (If applicable) In case you need a model for a `urls_api.py` file: [/python/web-development/django/z-project-examples/proj-aldolammel-style/apps/sub_app_1/urls_api.py](/python/web-development/django/z-project-examples/proj-aldolammel-style/apps/sub_app_1/urls_api.py)

- [ ] 3.2) Create the endpoint, in `/apps/subapp/urls_api.py`:
```python
#...


# SUB-APP REST-API RESOURCE-ORIENTED ENDPOINTS:
# When endpoint represents a collection + individual items that should follow REST verbs!
# Each route = http://localhost:8000/<subapp_url_prefix>/<route_string>/<view_lookup_field>/
router = DefaultRouter()
# ...
router.register("<somethingmodelnameinplural>", views.<NameOfThisEndpointViewSet>, basename="name-simplified-as-identifier")
# E.g. router.register("users", views.PublicUserViewSet, basename="public-user")

# SUB-APP REST-API ACTION-ORIENTED ENDPOINTS:
# When endpoint is not classic CRUD!
# Each URL = http://localhost:8000/<subapp_url_prefix>/<path>
urlpatterns = [
	# ...
	path("<suffix-of-the-api-url>/", views.<NameOfThisEndpointView>.as_view(), name="name-simplified-as-identifier"),
	# E.g. path("auth/login/", views.LoginView.as_view(), name="login"),
	# ...
	# MERGING ALL SUB-APP ENDPOINTS BEFORE CORE URLS.PY:
	*router.urls,
]
```

==Important:==
DRF's `DefaultRouter`/`SimpleRouter` and Django's `path()` can coexist in the same `urlpatterns`. DRF's routers and Django's `path()` work perfectly well together.

---
## 4) (If applicable) Test it:

- [ ] 4.1) [Run Django's app](/python/web-development/django/_running-app.md)

- [ ] 4.2) Test it: `http://localhost:8000/<subapp_url_prefix>/<route_declared>`

---
## Django serialization roadmap:
[/python/web-development/django/3-2-views-and-API/api](/python/web-development/django/3-2-views-and-API/api.md)



