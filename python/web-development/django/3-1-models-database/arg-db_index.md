#### Python > Django > Models
# `db_index`

---

It works similarly to an index in a book, allowing the database to quickly locate rows without scanning the entire table. When you set `db_index=True` on a field in your Django model, Django will create a database index for that field when you run migrations. This can significantly speed up queries that filter, order, or perform [lookups](/python/web-development/django/3-1-models-database/field-lookups.md) on that field.

E.g. in `models.py`:
```python
class Product(models.Model):
	name = models.CharField(max_length=100, db_index=True)
```

---




