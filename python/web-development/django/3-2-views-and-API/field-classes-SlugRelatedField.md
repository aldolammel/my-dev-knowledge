#### Python > Django > API > Serializers > Relational field classes
# `SlugRelatedField()`

---
## Before:
- What are *relational field classes*: [/python/web-development/django/3-2-views-and-API/field-classes](/python/web-development/django/3-2-views-and-API/field-classes.md)

---

The `SlugRelatedField` in DRF represents a relationship target using a specific field on the related model instead of the primary key (`PrimaryKeyRelatedField`) or a full nested serializer.

In `/apps/subapp/serializers.py`:
```python
class BookSerializer(...):
	author = serializers.SlugRelatedField(
		slug_field="slug",
		# Define the filter...
		queryset=models.Author.objects.all(),
		# Or set it:
		read_only=True,  # Don't use this if the data is NOT one-way. 
	)
```
Another example:
```python
lang_ui = serializers.SlugRelatedField(
	slug_field="code",
	queryset=Language.objects.filter(supported_ui=True),
)
```

---
## Similar logic, but for database-level, is the `to_field` arg (NOT RECOMMENDED):
One thing doesn't replace other, then on model classes, you can use it for very specific cases: [/python/web-development/django/3-1-models-database/arg-to_field](/python/web-development/django/3-1-models-database/arg-to_field.md)

---
## Similar field classes:
xxxxxxxxxxxxxxxxxxxxxxxxxx
## All DRF relational field classes:
[/python/web-development/django/3-2-views-and-API/field-classes](/python/web-development/django/3-2-views-and-API/field-classes.md)






