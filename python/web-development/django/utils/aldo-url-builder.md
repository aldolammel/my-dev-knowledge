#### Python > Django > Utils > aldolammel's solutions
# URL builder

---

This solution is a generic and simplified version of the aldolammel's Pagex `url_builder`. 

Make sure you got your project's environment vars in `/core/settings.py` available, e.g.:
```python
DEBUG=True  # or False
PROD_BASE_URL="https://your-domain-on-production.com"
BACK_URL1="http://localhost:8000"
FRONT_URL1="http://localhost:5173"  # (case using Vue, for example)
```

In `/core/utils.py`:
```python
# About this file: only funcs, with no db-access, stateless, agnostic!

from django.conf import settings

from apps.<a_subapp>.consts import PATH_API_SOMETHING_A
from apps.<b_subapp>.consts import PATH_API_SOMETHING_B


def url_setup():
	"""Set the front and the back-ends URL based in the project's phase.
	:Returns: tuple w/ front_base, and back_base if success; if fails: None."""
	from django.core.exceptions import ImproperlyConfigured
	
	front_base = settings.PROD_BASE_URL
	back_base = settings.PROD_BASE_URL
	# ATTENTION - it's NOT for debug purpose:
	# If debug is true, front-end and back-end can be two servers apart:
	if settings.DEBUG:
		if not settings.FRONT_URL1 or not settings.BACK_URL1:
			e = f"Missing Core vars (settings.py): FRONT_URL1 and/or BACK_URL1."
			print(e)
			raise ImproperlyConfigured(e)
		front_base = settings.FRONT_URL1
		back_base = settings.BACK_URL1
	return front_base, back_base # Packing data in a tuple!

  
def url_builder(obj: object, builder: int, is_urls_relative: bool, option: str | None = None):
	"""Builds front-end and back-end URLs for front-end-previews or API/JSON-visualizers.
	Args:
		obj: Target object that must have a slug or code or identifier or id attribute.
		builder: int, URL builder type:
			1: Front-end xxxxxxxxxx;
				option: 'xxxxx', 'xxxxx' or 'xxxxx';
			2: Front-end xxxxxxxxxxx;
			3: Back-end Something A (JSON);
			4: Back-end Something B (JSON);
		is_urls_relative: bool.
	Returns:
		str | None: Built URL or None if invalid parameters.
	Suggest call e.g.:
		core_utils.url_builder(obj, 4, True)
	"""
	
	# Escape:
	if (
		not hasattr(obj, "slug")
		and not hasattr(obj, "code")
		and not hasattr(obj, "identifier")
		and not hasattr(obj, "id")
	):
		return None
	# Initial values:
	prefix_front = ""
	prefix_back = ""
	# Declaring:
	base_urls_data = url_setup()
	# Escape:
	if base_urls_data is None:
		return None
	front_base, back_base = base_urls_data # Unpacking
	# Selecting the URL Builder:
	match builder:
		case 1:
			# Develop it ;)
			pass
		case 2:
			# Develop it ;)
			pass
		case 3:
			# Building something-a url:
			if hasattr(obj, "id"):
				url = f"/{PATH_API_SOMETHING_A}/{obj.id}/?format=json"
				if is_urls_relative:
					# e.g. "/api/something-a/43/?format=json":
					return url
				# e.g. "http://localhost:8000/api/something-a/43/?format=json":
				return f"{back_base}{url}"
		case 4:
			# Building something-b url:
			if hasattr(obj, "id"):
				url = f"/{PATH_API_SOMETHING_B}/{obj.id}/?format=json"
				if is_urls_relative:
					# e.g. "/api/something-b/23/?format=json":
					return url
				# e.g. "http://localhost:8000/api/something-b/23/?format=json"
				return f"{back_base}{url}"
	# If builder fails:
	return None
```

---
## Applying example:
In an `/apps/subapp/admin.py` file, for example:
```python
#...
from core import utils as core_utils

#...
url = core_utils.url_builder(obj, 4, True)
```

---




