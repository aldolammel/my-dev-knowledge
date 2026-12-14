#### Python > Django > API > Serializers
# Nested field

---
## Before:
- Basic serializer template: [/python/web-development/django/3-2-views-and-API/\_serializer-class-model](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md)

---

Use it when you want to include data from another serializer in the current one.

---

**Context:** A basket can have many packages. A package can have many fruits.
In `models.py`:
```python
class Basket(models.Model):
    #...

class Package(models.Model):
    basket = models.ForeignKey(
        Basket,
        related_name="basket_packages",
        #...
    )
    #...

class Fruit(models.Model):
    package = models.ForeignKey(
        Package,
        related_name="package_fruits",
        #...
    )
    #...
```
In `serializers.py`:
```python
from rest_framework import serializers


class FruitSerializer(...):
    class Meta:
        model = models.Fruit
        fields = [...]


class PackageSerializer(...):
    # Nested Fields (other serializer-based) declaration:
    fruits = FruitSerializer(
        source="package_fruits",  # related_name (CRUCIAL!)
        many=True,
        read_only=True,
    )

    class Meta:
	    # Which model class the data's coming from:
        model = models.Package
        # Which fields (attributes) specifically:
        fields = [
	        "id",
	        "fruits",  # Nested field.
		]


class BasketSerializer(...):
    # Nested Fields (other serializer-based) declaration:
    packages = PackageSerializer(
        source="basket_packages",  # related_name (CRUCIAL!)
        many=True,
        read_only=True,
    )

    class Meta:
	    # Which model class the data's coming from:
        model = models.Basket
        # Which fields (attributes) specifically:
        fields = [
	        "id",
	        "packages",  # Nested field.
		]
```
In `views.py`:
```python
from rest_framework import viewsets
from . import models, serializers

class BasketViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = models.Basket.objects.prefetch_related(
        "basket_packages__package_fruits"
    )
    serializer_class = serializers.BasketSerializer
```
Output JSON:
```json
{
  "id": 1,
  "packages": [
    {
      "id": 1,
      "fruits": [
        {"name": "Banana", "quantity": 1},
        {"name": "Orange", "quantity": 2}
      ]
    },
    {
      "id": 2,
      "fruits": [
        {"name": "Apple", "quantity": 3}
      ]
    }
  ]
}
```

---
## Other serializer field types:
- Explicit field: [/python/web-development/django/3-2-views-and-API/serializers-fields-explicit](/python/web-development/django/3-2-views-and-API/serializers-fields-explicit.md)
- Custom method field: [/python/web-development/django/3-2-views-and-API/serializers-fields-custom-method](/python/web-development/django/3-2-views-and-API/serializers-fields-custom-method.md)


