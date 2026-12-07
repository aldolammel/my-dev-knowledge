#### Python > Django > Admin (CMS)
# `list_select_related` for *admin class*

---

In Django admin, `list_select_related` tells the `changelist` queryset to call `select_related()` on *foreign-key* and *one-to-one* relationships, fetching related rows in a single SQL `JOIN` instead of running extra queries per row.
## How it works:

- **Default:** Django checks `list_display` and automatically applies `select_related()` only to direct `ForeignKey` fields present in `list_display`.
    
- **Tuple or list of field names:** Explicitly lists relationships to join, useful for nested relations (for example, `"author__profile"`) or relations accessed inside custom `list_display` methods or `list_filter` options.
    
- **Boolean `True`:** Tells Django to call `select_related()` with no arguments, joining all non-null `ForeignKey` and `OneToOneField` relations automatically (use carefully on wide schemas).

```python
from django.contrib import admin
from . import models


@admin.register(models.Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
	    "title",
	    "author_name",
		"publisher_country",
	)
    list_select_related = (
	    "author__profile",  # nested relation!
	    "publisher",
	)

    @admin.display(description="Author")
    def author_name(self, obj):
        return obj.author.profile.display_name

    @admin.display(description="Country")
    def publisher_country(self, obj):
        return obj.publisher.country
```

---
