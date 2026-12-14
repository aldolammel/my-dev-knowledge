#### Python > Django > Models > Arguments
# `to_field`

---

The `to_field` argument on a [ForeignKey](/python/web-development/django/3-1-models-database/model-attr-field-foreignKey.md) (FK) specifies which field on the related (target) model the FK points to. By default, Django links to the target model's *primary key* (PK), commonly an `id` attribute or whatever has the `primary_key=True` argument). When you set a `to_field`, it links to a different field on that foreign model, which must have `unique=True` to be useful.

==AVOID THIS==, EXCEPT:
### Why to use `to_field`
1. **Integrating with a legacy or external database** where the referenced column is the real business key and you can't change the schema.
2. **The natural key is truly immutable and the table is stable.** ISO codes are the typical candidate, but even those get deprecated or reassigned occasionally.
3. **You need to read the code straight from the FK column** in raw SQL, data exports, or database-level debugging, without a join. That is a real but minor convenience.
4. **Cross-database or fixture portability**, where PKs differ between environments. Natural keys in fixtures (`natural_key()` / `get_by_natural_key()`) solve this better, without changing the schema.

---
## Example:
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
## ==Careful:== using `to_field` changes `attname`:
Let's say you would use a FK's `to_field="code"`. It would force all [attname](/python/web-development/django/3-1-models-database/4-querysets/attname.md) to another value and, potentially, to another *data-type*:
```python
# Without lo_field, printing ID:
print(user.language_id) # output: 2
# With lo_field pointing to code/slug:
print(user.language_id) # output: 'br'
```
If you are looking for a solution to pass another value is a serializer, check this out: [/python/web-development/django/3-2-views-and-API/field-classes-SlugRelatedField](/python/web-development/django/3-2-views-and-API/field-classes-SlugRelatedField.md)

---








