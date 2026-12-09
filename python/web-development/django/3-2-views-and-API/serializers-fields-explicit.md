#### Python > Django > API > Serializers
# Explicit field

---
## Before:
- Basic serializer template: [/python/web-development/django/3-2-views-and-API/\_serializer-class-model](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md)

---

Use them when you can retrieve the information directly from a model field or a related model field. For example, *DRF* already knows how to retrieve model attributes and relationships. You don't need to write a method (option C) just to access them.
Context (`models.py`):
```python
class Something(...):
	platform = models.ForeignKey(Platform, ...)
	created_by = models.ForeignKey(User, ...)
```
In `serializers.py`:
```python
from rest_framework import serializers
from . import models

class SomethingSerializer(serializers.ModelSerializer):

    # Explicit Fields declaration:
    platform = serializers.CharField(
        source="platform.name",  # Instead of the original value (id)
        read_only=True,
    )
    created_by = serializers.CharField(
        source="created_by.username",  # Instead of the original value (id)
        read_only=True,
    )
	
	# ...
	
    class Meta:
        # ...
        fields = [
            "platform",
            "created_by",
        ]
```




---
## Other serializer field types:
- Nested field: [/python/web-development/django/3-2-views-and-API/serializers-fields-nested](/python/web-development/django/3-2-views-and-API/serializers-fields-nested.md)
- Custom method field: [/python/web-development/django/3-2-views-and-API/serializers-fields-custom-method](/python/web-development/django/3-2-views-and-API/serializers-fields-custom-method.md)


