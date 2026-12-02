#### Python > Django > Models > Field Classes (Attribute types)
# CharField()

---

Requiring the max_length parameter to define the maximum number of characters, this field is for storing short-to-medium-length strings like a person's first or last name, a city name, country code, category name, an ISBN number, product code, or other short identifier.

Field look-like on front-end:
- Single line field.

---
## Examples:
### Basic
`CharField()` field class the default value is an empty string (`''`) and `null=True` should be avoided.
```python
class Something(...):
	first_name = models.CharField(
		max_length=consts.INT_GENERIC_MAX,
		default="",  # or None, but avoid to use 'null=True' if blank=True!
		blank=True,
		verbose_name="xxxxxx",
		help_text="",
	)
```
### Advanced
```python
class Something(...):
	first_name = models.CharField(
		max_length=consts.INT_GENERIC_MAX,
		default="",  # or None, but avoid to use 'null=True' if blank=True!
		blank=True,
		verbose_name="xxxxxx",
		help_text="",
		validators=[
			MinLengthValidator(consts.INT_GENERIC_MIN),
			MaxLengthValidator(consts.INT_GENERIC_MAX),
			# validators.validate_chars_spaces_enabled,
		],
	)
```
### Drop-down field
```python
class Something(...):
	class FavoriteFruit(models.TextChoices):  # Avoid to work with IntegerChoices if you're attached it to non-integer field-class.
		ORANGE = "orange", "Orange is the best fruit"
		BANANA = "banana", "Banana is the best fruit"
		AVOCADO = "avocado", "Avocado is the best fruit"
		
	favorite_fruit = models.CharField(
		max_length=consts.INT_GENERIC_MAX,  # Database level checking.
		choices=FavoriteFruit.choices,
		default=FavoriteFruit.ORANGE,
		verbose_name="xxxxxx",
		help_text="",
	)
```
For better performance: use `IntegerChoices` associated to any *field class* based on *integer* and that accept `choices` as argument like [PositiveSmallIntegerField](/python/web-development/django/3-1-models-database/model-attr-field-positiveSmallInteger.md).
### Drop-down tip: printing out the `choices` readable label, not their value
If you print `favorite_fruit`, the output will be the value (e.g., `orange`), but if you wanna use the readable label ("Orange is the best fruit") Django auto-create a method for this:
```python
# get_FIELDNAME_display()
print(obj.get_favorite_fruit_display())
# Output: "Orange is the best fruit"
```

---
## Similar field classes:
- Text Field: [/python/web-development/django/3-1-models-database/model-attr-field-text](/python/web-development/django/3-1-models-database/model-attr-field-text.md)
- Email Field: [/python/web-development/django/3-1-models-database/model-attr-field-email](/python/web-development/django/3-1-models-database/model-attr-field-email.md)
- URL Field: [/python/web-development/django/3-1-models-database/model-attr-field-url](/python/web-development/django/3-1-models-database/model-attr-field-url.md)
- Slug Field: [/python/web-development/django/3-1-models-database/model-attr-field-slug](/python/web-development/django/3-1-models-database/model-attr-field-slug.md)
- Binary Field: [/python/web-development/django/3-1-models-database/model-attr-field-binary](/python/web-development/django/3-1-models-database/model-attr-field-binary.md)
## All Django field class (class attribute):
[/python/web-development/django/3-1-models-database/field-classes](/python/web-development/django/3-1-models-database/field-classes.md)

