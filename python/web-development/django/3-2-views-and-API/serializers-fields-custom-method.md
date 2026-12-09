#### Python > Django > API > Serializers
# Custom method field

---
## Before:
- Basic serializer template: [/python/web-development/django/3-2-views-and-API/\_serializer-class-model](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md)

---

Use it when the returned value requires custom Python logic. You extract external data, creating a method to filtering data with a queryset.

==Be aware:== `SerializerMethodField` is read-only!

**Example 1/3:**

Context (`models.py`):
```python
class User(...):
	username = ...
	f_name = ...
	l_name = ...

class Something(models.Model):
	# ...
	created_by = models.ForeignKey(User, ...)
```
In `serializers.py`:
```python
from rest_framework import serializers
from . import models

class SomethingSerializer(serializers.ModelSerializer):

	# ...
	
	# Custom Method Fields (SerializerMethodField) declaration:
	# (These declarations call their get_something() automatically)
	created_by_name = serializers.SerializerMethodField()

	class Meta:
		model = models.Something
		fields = [
			# ...
			# "created_by",  # It would bring the user ID (e.g. 1) and not the username or user full name.
			"created_by_name",  # Custom method field.
		]
	
	def get_created_by_name(self, obj):
		if obj.created_by:
			if obj.created_by.f_name and obj.created_by.l_name:
				return f"{obj.created_by.f_name} {obj.created_by.l_name}"  # Output: e.g. "John Doe"
			return obj.created_by.username  # Output: e.g. "johndoe1984"
		return ""
```

**Example 2/3:**

These examples below returning list, dict, and even an argument value from another model, unlikely the current model declared in the current serializer's Meta class:

Context (`models.py`):
```python
class AppModel(models.Model):
	is_something_active = ...
	
class Pg(models.Model):
	title = ...
	categories = models.ManyToManyField("PgCategory",...)
	keywords = models.ManyToManyField("PgKeyword", ...)
	
class PgCategory(models.Model):
	name = ...
	slug = ...
	
class PgKeyword(models.Model):
	name = ...
```
In `serializers.py`:
```python
class PgSerializer(serializers.ModelSerializer):

	# ...
	
	# Custom Method Fields (SerializerMethodField) declaration:
	# (These declarations call their get_something() automatically)
	is_active = serializers.SerializerMethodField()
	pg_categories = serializers.SerializerMethodField()
	pg_keywords = serializers.SerializerMethodField()

class Meta:
	model = models.Pg
	fields = [
		"title",
		#"categories", # pg_categories instead!
		"is_active", # Custom method field.
		"pg_categories", # Custom method field.
		"pg_keywords", # Custom method field.
	]

def get_is_active(self, obj):
	"""Example of how to consult an attr status from another model not used in local Meta"""
	singleton = models.AppModel.objects.first()
	if singleton and hasattr(singleton, "is_something_active"):
		return singleton.is_something_active
	return "ERROR: get_is_active"
  
def get_pg_categories(self, obj):
	"""Returns a list with a dict of all page categories in (but if empty, returns [])"""
	return [{"name": cat.title, "slug": cat.slug} for cat in obj.categories.all()]
  
def get_pg_keywords(self, obj):
	"""Returns a list of all page keywords (but if empty, returns [])"""
	return list(obj.keywords.values_list("name", flat=True))
```

**Example 3/3:**

Using another endpoint (serializer) to collect even more data and filtered:

Context (`models.py`):
```python
class Page(models.Model):
	title = ...
	slug = ...
	is_published = ...
	categories = models.ManyToManyField(
		"PageCategory",
		related_name="related_page_categories",
	)

class PageCategory(models.Model):
	name = ...
	slug = ...
```
In `serializers.py`:
```python
class CategoryDetailSerializer(serializers.ModelSerializer): # serializer used to detail something

	class Meta:
		model = models.Page
		fields = [
			"title",
			"slug",
			"desc",
		]


class CategorySerializer(serializers.ModelSerializer):  # main serializer what will be the endpoint!

	# Custom Method Fields (SerializerMethodField) declaration:
	# (These declarations call their get_something() automatically)
	related_pages = serializers.SerializerMethodField()
	
	class Meta:
		model = models.PageCategory
		fields = [
			"slug",
			"name",
			"related_pages", # Custom method field
		]

	def get_related_pages(self, obj):
		# This 'related_page_categories' comes from the PageModel's category attribute that has defined the 'related_name' argument:
		qs_published_pages = obj.related_page_categories.filter(is_published=True).order_by("title")
		return CategoryDetailSerializer(qs_published_pages, many=True).data

```

---
## Other serializer field types:
- Explicit field: [/python/web-development/django/3-2-views-and-API/serializers-fields-explicit](/python/web-development/django/3-2-views-and-API/serializers-fields-explicit.md)
- Nested field: [/python/web-development/django/3-2-views-and-API/serializers-fields-nested](/python/web-development/django/3-2-views-and-API/serializers-fields-nested.md)









