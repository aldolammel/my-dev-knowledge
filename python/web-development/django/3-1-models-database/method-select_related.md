#### Python > Django > Models > Methods
# `select_related()` model method

---
    
The `select_related()` follows [ForeignKey](/python/web-development/django/3-1-models-database/model-attr-field-foreignKey.md) and [OneToOneField](/python/web-development/django/3-1-models-database/model-attr-field-one-to-one.md) relationships in a single SQL `JOIN`, pre-loading the related objects into the cache so accessing them later doesn't trigger extra database queries.

- **Best for:** Forward `ForeignKey` and `OneToOneField` relations (plus reverse `OneToOneField`).
- **Avoid for:** `ManyToManyField` and reverse `ForeignKey` relations (use [prefetch_related()](/python/web-development/django/3-1-models-database/method-prefetch_related.md) instead to avoid huge joined result sets).

### When to use this
**“Will I access this relation for every object in the result?”**
- Yep, and it returns one obj, use `select_related()`.
- Yep, and it returns many objs, use `prefetch_related()`.
- No, so you should use neither.

---
## WITHOUT `select_related()` benefits:
```python
books = models.Book.objects.all()   # 1 query for books
for book in books:                  # If 100 books:
    author = book.author            # 100 queries (one per book)
# Total: 101 queries :(
```

---
## With `select_related()` benefits:
```python
books = models.Book.objects.select_related('author')  # 1 query for books + authors
for book in books:
    author = book.author            # Uses cached data, NO additional queries
# Total: 1 query :)
```

---
## Common use:
```python
# Books with their authors (ForeignKey)
books = models.Book.objects.select_related('author')

# Employees with their departments (ForeignKey)
employees = models.Employee.objects.select_related('department')

# Employees with their managers (self-referencing ForeignKey)
employees = models.Employee.objects.select_related('manager')

# Profiles with their users (OneToOneField)
profiles = models.Profile.objects.select_related('user')
```
---
## `select_related()` VS `prefetch_related()`
[/python/web-development/django/3-1-models-database/select_related-vs-prefetch_related](/python/web-development/django/3-1-models-database/select_related-vs-prefetch_related.md)





