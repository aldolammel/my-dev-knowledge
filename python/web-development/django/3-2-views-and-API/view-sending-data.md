#### Python > Django > API
# Creating API endpoint logic (`views.py`)

---
## Before:
- ==Assuming you have done the previous steps from this roadmap:== [/python/web-development/django/0-new-project/api](/python/web-development/django/0-new-project/api.md)
- Assuming you're using *Django Rest Framework*: [/python/web-development/django/component-libraries/django-rest-framework/_install](/python/web-development/django/component-libraries/django-rest-framework/_install.md)
- What are *Views*: [/python/web-development/django/3-2-views-and-API/\_about](/python/web-development/django/3-2-views-and-API/_about.md)

---

Views are the place where all Django model data is declared to be, by `urls.py`, sent externally, using or not an [API](/python/web-development/django/3-2-views-and-API/api.md).

## 1) Open your sub-app `views.py`!
In `/apps/subapp/views.py`:

---
## 2) What you need to expose:
- 2A) ...............
- 2B) ...............
- 2C) ..............
- 2D) ..............

....................................

### 2X) For now, just this solution 
```python
from rest_framework import viewsets
from . import models
from . import serializers as serial

class ExampleModelViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only endpoint exposing xxxxxxxxSerializerNamexxxxxxx to Vue Router."""
    
    # option 1:
    queryset = models.ExampleModel.objects.select_related("one_related_field_from_a_foreignkey_or_oneToOne")
    # option 2:
    queryset = models.ExampleModel.objects.prefetch_related("one_related_field_from_a_manyToMany_or_reverse_foreignkey")
    # option 3 (not performatic):
    queryset = models.ExampleModel.objects.all()
    # option 4 (not performatic):
    queryset = models.ExampleModel.objects.filter(something=...)
    serializer_class = serial.ExampleModelSerializer
    lookup_field = "slug"
    lookup_value_regex = "[^/]+" # Handles slugs with hyphens or underscores correctly.

    # def get_queryset(self):
    #     """Built-in method to customize even more the qs."""
    #     pass
```
- More about `select_related()` method: [/python/web-development/django/3-1-models-database/method-select_related](/python/web-development/django/3-1-models-database/method-select_related.md)
- More about `prefetch_related()` method: [/python/web-development/django/3-1-models-database/method-prefetch_related](/python/web-development/django/3-1-models-database/method-prefetch_related.md)
- More about `get_queryset()` method: [/python/web-development/django/3-2-views-and-API/method-get_queryset.py](/python/web-development/django/3-2-views-and-API/method-get_queryset.py)

---
## Django API creating roadmap:
[/python/web-development/django/0-new-project/api](/python/web-development/django/0-new-project/api.md)


