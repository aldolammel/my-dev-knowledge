#### Python > Django > API > Serializers
# Examples for confidential/sensitive data

---
## Before:
- What is serializer: [/concepts-dev/serialization](/concepts-dev/serialization.md)

---

If your API demands the traffic of confidential/private data like e-mail, phone number, address, id card number, or everything that should be restricted to one person or a limited group, you as a developer, need to protect the data, making sure the API will be accessible only for authenticated and specific user(s).

---
## Which sensitive level:
- A) Nothing, the entire data is public: go easy so - [/python/web-development/django/3-2-views-and-API/\_serializer-class-model](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md)
- B) All the API data is sensitive/confidential/private.
- C) Just a piece of the API data is sensitive/confidential/private.

......................................

### B) All the API data is sensitive/confidential/private
Good, all you need to do is develop the serializer as a normal one. The difference - the shield - will be in the endpoint itself. Take the `A` choice's link.

......................................

### C) Just a piece of the API data is sensitive/confidential/private
Let's split the API data in 3 pieces/serializers, one for public data, and another just for the private stuff.

**Example context:** your API is to transmit user data. Users can see the other user profiles where a few fields will be visible for everyone.

C.1) Create the [regular serializer](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md) as usual, with all data:
```python
class UserSerializer(...):
	...
	class Meta:
		model = models.User
		fields = [
			"username",
			"country",
			"email",  # sensitive data!
			"phone",  # sensitive data!
		]
```

C.2) Right before the previous serializer, create a new one but this one only with those fields that can be public:
```python
class PublicUserSerializer(...):
	...

	class Meta:
		model = models.User
		fields = [
			"username",
			"country",
		]
```

C.3) Now, return to the main serializer, and let's remove the public fields and include them dynamically:
```python
class UserSerializer(PublicUserSerializer):  # Make it inherits the public version. It brings also possible custom field declarations from there as well.
	...
	
	class Meta(PublicUserSerializer.Meta):  # Fetching the Meta of the public version!
		fields = [
			*PublicUserSerializer.Meta.fields,  # Adding those public fields here!
			"email",  # sensitive data!
			"phone",  # sensitive data!
		]
```

**Done.** Now, when you need populate the front-end for a unlimited users, you must use only the endpoint transmitting `PublicUserSerializer` data. And when the specific user or limited user group access the authenticated endpoint, you use the `UserSerializer` data once it brings all fields.

---




