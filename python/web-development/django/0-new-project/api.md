#### Python > Back-end > Django > Project types
# API with Django

---

==Ultra simple solution!==
If you're creating a project just to build up an API, be sure you will use *Django* as solution just 'cause the system where the API will run already use *Django* or this API demands authentication, admin interface, or ORM. Otherwise, consider a micro-framework like *Flask*: [/python/web-development/flask/0-new-project/api](/python/web-development/flask/0-new-project/api.md)

---
## Before:
1. [ ] What is an API: [/api/\_about](/api/_about.md)
2. [ ] Assuming the project got its Django app running with its database.
3. [ ] Assuming the project already got an Web API toolkit like *Django REST Framework*: [/python/web-development/django/component-libraries/django-rest-framework/_install](/python/web-development/django/component-libraries/django-rest-framework/_install.md)
4. [ ] Remember the Django data-flow (bottom to the top):
![](/python/web-development/django/django-dataflow-simplified-by-aldolammel.png)

---
## Overview about how to create an API:
**Back-end Django needs:**
1. Make sure you already got a Model with the data (`/apps/subapp/models.py`).
2. Create a Serializer (`/apps/subapp/serializers.py`).
3. Create a View (`/apps/subapp/views.py`).
4. Create a view's route (`/apps/subapp/urls_api.py`).
5. Make sure the core is exposing sub-app routes (`/core/urls.py`).

**External front-end needs:**
- If Vue: [/javascript/web-development/frontend/vue/0-new-project/api](/javascript/web-development/frontend/vue/0-new-project/api.md)
- If React: /xxxxxxxxxxxxx
- If Angular: /xxxxxxxxx

---
## Creating the API
### Before
- [ ] Define the API strategy: [/api/\_how-to-plan-an-api](/api/_defining-strategy.md)
### 1) Creating a serializer (`/apps/subapp/serializers.py`)
- [ ] Creating a Serializer-class tied with the Model-class where the data belongs. This new serializer would demand extra careful for sensitive/confidential/private data:
	- No: [/python/web-development/django/3-2-views-and-API/\_serializer-class-model](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md)
	- Yes: [/python/web-development/django/3-2-views-and-API/serializers-for-confidential-data](/python/web-development/django/3-2-views-and-API/serializers-for-confidential-data.md) 
### 2) Creating the endpoint logic (`/apps/subapp/views.py`)
- [ ] Developing which serialized data must be sent/released externally: [/python/web-development/django/3-2-views-and-API/view-sending-data](/python/web-development/django/3-2-views-and-API/view-sending-data.md)
### 3) Declaring the endpoints (`/apps/subapp/urls.py`)
- [ ] Pointing incoming web requests to the right `views.py` class: [/python/web-development/django/3-2-views-and-API/urls-creating-endpoint](/python/web-development/django/3-2-views-and-API/urls-creating-endpoint.md)
### 4) Adding a friendly JSON link preview on the CMS (`/apps/subapp/admin.py`)
- [ ] Creating a JSON link for visual inspection on CMS: [/python/web-development/django/3-2-views-and-API/admin-json-preview](/python/web-development/django/3-2-views-and-API/admin-json-preview.md)
### 5) Test it
[/python/web-development/django/\_running-app](/python/web-development/django/_running-app.md)

---

Done.

---
## Integrating back-end API with front-end:
- with Django Template: /xxxxxxxxxxxxxxxx
- with Vue: [/javascript/web-development/frontend/vue/4-backend-integration/spa-dev-part2-integrating](/javascript/web-development/frontend/vue/4-backend-integration/spa-dev-part2-integrating.md)
- with React: /xxxxx
- with Angular: /xxxx



