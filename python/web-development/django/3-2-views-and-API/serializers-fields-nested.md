#### Python > Django > API > Serializers
# Nested field

---
## Before:
- Basic serializer template: [/python/web-development/django/3-2-views-and-API/\_serializer-class-model](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md)

---

Use it when you want to include data from another serializer in the current one.

Context (`models.py`):
```python
class Menu(...):
	# ...
	
class MenuLink(...):
	menu = models.ForeignKey(Menu, related_name="menu_links")
```
In `serializers.py`:
```python
from rest_framework import serializers
from . import models

class MenuLinkSerializer(serializers.ModelSerializer):
	class Meta:
		model = models.MenuLink
		# ...

class MenuSerializer(serializers.ModelSerializer):
	# ...
	
	# Nested Fields (other serializer-based) declaration:
	links = MenuLinkSerializer(
		many=True,
		source="menu_links",  # CRUCIAL!
		read_only=True,
		allow_null=True,
	)
	
	# ...
	
	class Meta:
		# Which model class the data's coming from:
		model = models.Menu
		# Which fields (attributes) specifically:
		fields = [
			# ...
			"links", # Custom field
		]
	# ...
```





---
## Other serializer field types:
- Explicit field: [/python/web-development/django/3-2-views-and-API/serializers-fields-explicit](/python/web-development/django/3-2-views-and-API/serializers-fields-explicit.md)
- Custom method field: [/python/web-development/django/3-2-views-and-API/serializers-fields-custom-method](/python/web-development/django/3-2-views-and-API/serializers-fields-custom-method.md)


