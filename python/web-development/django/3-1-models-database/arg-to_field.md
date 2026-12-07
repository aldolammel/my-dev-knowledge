#### Python > Django > Models > Arguments
# `to_field`

---

The `to_field` argument on a [ForeignKey](/python/web-development/django/3-1-models-database/model-attr-field-foreignKey.md) specifies which field on the related (target) model the foreign key points to. By default, Django links to the target model's *primary key* (`id` or whatever has `primary_key=True`). Setting `to_field` links to a different field on that model, which must have `unique=True`.
### Example
If you get the `interface_language` attribute, it returns an `id` value (integer):
```python
interface_language = models.ForeignKey(
	Language,
	#...
)
```
But let's assume this `Language` class has an attribute called `code` and it's more useful your use to force that class in this specific ForeignKey to return that attribute instead:
```python
interface_language = models.ForeignKey(
	Language,
	to_field="code"  # <-----------
	#...
)
```
==BE AWARE:== 
- To use the `to_field` argument benefits, that attribute you are calling on that must be configured as `unique=True`, otherwise Django will print an error.
- It changes which column the foreign key points to, so the DB column stores the code (e.g.,`br`) instead of the primary key.

---
## Similar logic but for serializers:
One thing doesn't replace other, then if you need this care for a serializer, check this out: [/python/web-development/django/3-2-views-and-API/field-classes-SlugRelatedField](/python/web-development/django/3-2-views-and-API/field-classes-SlugRelatedField.md)

---








