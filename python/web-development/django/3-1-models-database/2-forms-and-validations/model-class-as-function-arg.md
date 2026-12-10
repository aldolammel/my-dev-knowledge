```python
from django.core.exceptions import ValidationError
from . import lang

# Validators - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# validate_chars_no_spaces = /python/web-development/django/3-1-models-database/2-forms-and-validations/only-valid-txt-characters.py

# Validators > Specialized - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# Reserved space...

# Not traditional validators - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# clean_checker_txt_uniqueness = /python/web-development/django/3-1-models-database/2-forms-and-validations/uniqueness-of-a-name.py

def validate_code_protection(self_pk: int, obj_model, self_code: str):
	"""Protecting the code field to be edited after the model instance creation.
	Return: nothing."""
	# Escape:
	if not self_pk:
		return
	# Checking:
	original = obj_model.objects.filter(pk=self_pk).values("code").first()
	if original and self_code != original["code"]:
		raise ValidationError({"code": lang.W_CODE_NOT_EDITABLE_ANYMORE})
```