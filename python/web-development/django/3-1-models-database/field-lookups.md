#### Python > Django > Models
# Field lookups

---

They are filters passed to `QuerySet` methods (like `filter()`, `exclude()`, or `get()`) using double underscores (`__`) to specify how a field is matched against a value.

### Django ORM Field Lookups (`field__lookup`)
Syntax: `<field>__<lookup_type>=<value>` (defaults to `exact` if omitted).

```python
# Finds active users whose email ends with "@example.com"
# and whose profile city starts with "Porto" (case-insensitive)
users = User.objects.filter(
    is_active=True,
    email__endswith="@example.com",
    profile__city__istartswith="Porto",
)
```

Model = User
Attribute (field) = profile (foreignkey of other model)
Lookups = city (unique=True)
## Lookups always are unique!

---

