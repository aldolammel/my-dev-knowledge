#### Python > Django > API
# Serializer class template

---
## Before:
- Serializers on Django: [/python/web-development/django/3-2-views-and-API/serializers](/python/web-development/django/3-2-views-and-API/serializers.md)
- Assuming you are following Django API roadmap: [/python/web-development/django/0-new-project/api](/python/web-development/django/0-new-project/api.md)
- Assuming your project is using *Django Rest Framework* (DRF): [/python/web-development/django/component-libraries/django-rest-framework/\_install](/python/web-development/django/component-libraries/django-rest-framework/_install.md)

---
## Basic template:
In `/apps/subapp/serializers.py`:
```python
from rest_framework import serializers
from . import models

class SomethingSerializer(serializers.ModelSerializer):
    """Bidirectional API, serializer and deserializer of XXXXXXXX model instance to/from JSON."""
    # or
    """Outbound API, serializer of XXXXXXXX model instance to JSON."""
    # or
    """Inbound API, deserializer for XXXXXXXXX model instance from JSON."""

    # Explicit Fields declaration:
    # Reserved space...
    
    # Nested Fields (other serializer-based) declaration:
    # Reserved space...

    # Custom Method Fields (SerializerMethodField) declaration:
    # (These declarations call their get_something() automatically)
    # Reserved space...

    class Meta:
        # Which model class the data's coming from:
        model = models.Something
        # Which fields (attributes) specifically:
        fields = "__all__"  # Make this first to reveal all the potential forgotten/inherited fields that are available!
        """fields = [
            "xxxxxxxxx_1",
            "xxxxxxxxx_2",
            "xxxxxxxxx_3",
            "xxxxxxxxx_4",
        ]"""


    # Custom Method Fields:
    # Reserved space...
```

---
## Template for sensitive/private/confidential data
[/python/web-development/django/3-2-views-and-API/serializers-for-confidential-data](/python/web-development/django/3-2-views-and-API/serializers-for-confidential-data.md)

---
## How to create/modify fields in a serializer class:
When you create a serializer class, you're building up an API and, if needed, you can add new fields to extract even more data. These are 3 ways to pack data in serializer:

- **Explicit Field:**
	- Use it when you can retrieve the information directly from a model field or a related model field. Perfect when the data already is in the target model of your serializer.
	- Examples: [/python/web-development/django/3-2-views-and-API/serializers-fields-explicit](/python/web-development/django/3-2-views-and-API/serializers-fields-explicit.md)
- **Nested Field**: 
	- Use it when you want to include data from another serializer in the current one. Perfect when you already got another serialized model and wanna represent that into your current serializer structure.
	- Examples: [/python/web-development/django/3-2-views-and-API/serializers-fields-nested](/python/web-development/django/3-2-views-and-API/serializers-fields-nested.md)
- **Custom Method Field:**
	- Use it when the returned value requires custom logic. Perfect when you need Python to figure out what the data should be (using conditions, querysets).
	- Examples: [python/web-development/django/3-2-views-and-API/serializers-fields-custom-method](python/web-development/django/3-2-views-and-API/serializers-fields-custom-method.md)

---
## Creating API roadmap:
[/python/web-development/django/0-new-project/api](/python/web-development/django/0-new-project/api.md)



