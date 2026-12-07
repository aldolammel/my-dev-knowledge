#### Python > Django > API > Serializers
# Field classes of serializers (*relational field classes*)

---
## Before:
- What is a serializer: [/python/web-development/django/3-2-views-and-API/z_serializer-class-model](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md)

---

In [Django REST Framework (DRF)](/python/web-development/django/component-libraries/django-rest-framework/_install.md) serializers, *relational field classes* map model relationships (foreign keys, many-to-many fields, and reverse relations) between Python model instances and serialized API representations (such as IDs, slugs, strings, or URLs).

All inheriting from `RelatedField`, except `HyperlinkedIdentityField` which inherits from `HyperlinkedRelatedField`):

| field class                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------- |
| [SlugRelatedField()](/python/web-development/django/3-2-views-and-API/field-classes-SlugRelatedField.md)             |
| [PrimaryKeyRelatedField()](/python/web-development/django/3-2-views-and-API/field-classes-PrimaryKeyRelatedField.md) |
| StringRelatedField()                                                                                                 |
| HyperlinkedRelatedField()                                                                                            |
| HyperlinkedIdentityField()                                                                                           |

---






