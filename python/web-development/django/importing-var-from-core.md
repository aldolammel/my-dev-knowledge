If you need to bring a Core var (those ones defined in the `/core/settings.py` file), do it:
```python
from django.conf import settings

# Then
print(settings.DEBUG)  # output: True or False.
```