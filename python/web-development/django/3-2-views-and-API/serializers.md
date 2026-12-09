#### Python > Django > API
# Serializers

---
## Before:
- What is serializer: [/concepts-dev/serialization](/concepts-dev/serialization.md)

---

Django serialization is a crucial core layer of [API](/api/_about.md) responsible for converting the model data to JSON (and maybe the reverse way too, called *deserialization*), making it easier to send/receive data to/from out there. A view class (`views.py`) could make the same, but with much more code lines and awful scalability. Then use serializer to help view with the JSON task.

A serializer can be bidirectional! 

---
## Serializer data directions:
[/python/web-development/django/3-2-views-and-API/serializers-data-direction](/python/web-development/django/3-2-views-and-API/serializers-data-direction.md)





