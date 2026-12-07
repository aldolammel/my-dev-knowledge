#### Python > Django > Authenticated Users
# Creating the user authentication's endpoints (logic and route) for external front-end

---
## Before:
- This roadmap is a minor part of this one: [/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth](/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth.md)
- Currently, this roadmap is considering only authentication strategy based on *Django session + CSRF cookies*.

---
## 1) Create the basic APIs (Views) to be used by front-end:
All of them are action views, no CRUD needed. In `/apps/subapp/views.py`:
```python
import json
from django.contrib.auth import authenticate, login, logout
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import ensure_csrf_cookie
from . import forms, models

  
# ACCOUNTS ENDPOINTS LOGIC:


def user_data(user):
	return {
		"id": user.pk,
		"username": user.get_username(),
		"email": user.email,
	}


@method_decorator(ensure_csrf_cookie, name="dispatch")
class CsrfView(View):
	def get(self, request: HttpRequest) -> HttpResponse:
		return HttpResponse(status=204)

  
class LoginView(View):
	def post(self, request: HttpRequest) -> JsonResponse:
		try:
			data = json.loads(request.body)
		except (json.JSONDecodeError, UnicodeDecodeError):
			return JsonResponse({"detail": "Invalid JSON."}, status=400)
		
		if not isinstance(data, dict):
			return JsonResponse({"detail": "Expected a JSON object."}, status=400)
		
		username = data.get("username")
		password = data.get("password")
		if not isinstance(username, str) or not isinstance(password, str):
			return JsonResponse(
				{"detail": "username and password are required."},
				status=400,
			)
		
		user = authenticate(request, username=username, password=password)
		if user is None:
			return JsonResponse({"detail": "Invalid credentials."}, status=400)
		
		login(request, user)
		return JsonResponse(user_data(user))


class LogoutView(View):
	def post(self, request: HttpRequest) -> HttpResponse:
		logout(request)
		return HttpResponse(status=204)


class MeView(View):
	def get(self, request: HttpRequest) -> JsonResponse:
		if not request.user.is_authenticated:
			return JsonResponse({"detail": "Authentication required."}, status=401)
		return JsonResponse(user_data(request.user))
```

---
## 2) Expose endpoints to the Django Core:
In `/apps/accounts/urls_api.py`:
```python
#...

# SUB-APP REST-API ACTION-ORIENTED ENDPOINTS:
#...
urlpatterns = [
	path("auth/csrf/", views.CsrfView.as_view(), name="csrf"),
	path("auth/login/", views.LoginView.as_view(), name="login"),
	path("auth/logout/", views.LogoutView.as_view(), name="logout"),
	path("auth/me/", views.MeView.as_view(), name="me"),
	#...
]
```
Each route path is considering the *Accounts* sub-app has its path in `/core/urls.py` as something like `api/accounts/`.

Done. 

---

