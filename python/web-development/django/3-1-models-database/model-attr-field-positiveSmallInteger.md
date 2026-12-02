#### Python > Django > Models > Field Classes (Attribute types)
# PositiveSmallIntegerField()

---

The ideal choice for storing small, non-negative integers where saving space is a priority. Perfect for fields with a known, limited positive range like human age, quantity in stock, days until expiration, seats in a theater.

Typical Size:
2 bytes (16-bit)

Signed Range:
0 to 32,767 (It uses the same 2-byte storage as SmallIntegerField but restricts values to positive numbers and zero, enforced by Django).

---
## Examples:
### Basic
```python
pos_on_menu = models.PositiveSmallIntegerField(
	default=0,
	blank=True,
	verbose_name="xxxxxx",
	help_text="",
)
```
### Drop-down field
```python
class Something(...):
	class FavoriteFruit(models.IntegerChoices):  # Avoid to work with TextChoices if you're attached it to a non-string/char/text field-class.
		ORANGE = 1, "Orange is the best fruit"
		BANANA = 2, "Banana is the best fruit"
		AVOCADO = 3, "Avocado is the best fruit"

	favorite_fruit = models.PositiveSmallIntegerField(
		choices=FavoriteFruit.choices,
		default=FavoriteFruit.ORANGE,
		verbose_name="xxxxxx",
		help_text="",
	)
```
Case you need to work with string instead of integers as a value (useful to store codes, identifiers), use [CharField()](/python/web-development/django/3-1-models-database/model-attr-field-char.md) with `choices` argument.
### Drop-down tip: printing out the `choices` readable label, not their value
If you print `favorite_fruit`, the output will be the value (e.g., `1`), but if you wanna use the readable label ("Orange is the best fruit") Django auto-create a method for this:
```python
# get_FIELDNAME_display()
print(obj.get_favorite_fruit_display())
# Output: "Orange is the best fruit"
```

---
## Similar field classes:
Small Integer: [/python/web-development/django/3-1-models-database/model-attr-field-smallInteger](/python/web-development/django/3-1-models-database/model-attr-field-smallInteger.md)
## All Django field class (class attribute):
[/python/web-development/django/3-1-models-database/field-classes](/python/web-development/django/3-1-models-database/field-classes.md)
