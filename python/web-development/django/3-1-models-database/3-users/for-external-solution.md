#### Python > Django > Authenticated Users
# Authentication needs for external front-end

---
## Before:
- This roadmap is an extension of this one: [/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth](/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth.md)
- Currently, this roadmap is considering only authentication strategy based on *Django session + CSRF cookies*.
- Assuming this project has [Django REST-Framework](/python/web-development/django/component-libraries/django-rest-framework/_install.md) as dependency.

---
## 1) Creating the serializers:
- [x] 1.1) In `/apps/accounts/serializers.py`, add the login one:
```python
# ACCOUNTS SERIALIZERS

# Authentication serializers - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

class LoginSerializer(serializers.Serializer):
	username = serializers.CharField()
	password = serializers.CharField(trim_whitespace=False)
```

- [x] 1.2) In the same file, create one serializer just for the `UserProfile` (if applicable), one for not-sensitive `Use` data, and another one for all User data (with no data split):
```python
from django.contrib.auth import get_user_model
from rest_framework import serializers
from . import models

User = get_user_model()

#...

class UserProfileSerializer(serializers.ModelSerializer):
	"""Converting UserProfile model instances to JSON data."""
	class Meta:
		model = models.UserProfile
		fields = [
			# "id",
			# "user",
			"bio",
			"created_at",
		]


class PublicUserSerializer(serializers.ModelSerializer):
	"""What any authenticated user may see about another user, converting User model instances to JSON data."""
	# Nested field:
	user_profile_data = UserProfileSerializer(
		source="user_profile",
		read_only=True,
		# If user has no profile, DRF omits the user_profile_data:
		allow_null=False, # Set it 'False' if a user CANNOT exist, in front-end, without a profile.
	)
	
	class Meta:
		model = User
		fields = [
			# "id",
			"username",
			"user_profile_data", # Nested field!
		]
	
	
class UserSerializer(PublicUserSerializer):
	"""Private data: only for the user themself (login and /me), converting User model instances to JSON data."""
	class Meta(PublicUserSerializer.Meta):
		model = User
		fields = [
			*PublicUserSerializer.Meta.fields,
			"email",
			"lang_ui",
			# "accepted_terms",
			# "last_login",
			# "date_joined",
		]
```

---
## 2) Create the authentication service (DRF customizing):
- [x] 2.1) Create the folder and file `/apps/accounts/service/auth.py`.

- [x] 2.2) In `auth.py` file, once this project uses sessions, for security reasons, add the CSRF support in DRF authentication:
```python
from rest_framework.authentication import SessionAuthentication
from rest_framework.request import Request


class StrictSessionAuth(SessionAuthentication):
	"""Custom Django REST Framework authentication from the original StrictSessionAuth. Its purpose is to extend the original with 1 additional behavior:
	1) Enforce CSRF protection even for anonymous requests. The front-end fetches a CSRF cookie at startup and sends it with requests."""
	
	def authenticate(self, request: Request):
		result = super().authenticate(request)  # Already enforces CSRF when a user exists.
		if result is None:
			self.enforce_csrf(request)
		return result
```

---
## 3) Create views for authentication via front-end:
- [x] 3.1) In `/apps/accounts/views.py`, create these most basic views:
```python
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated

from .services.auth import StrictSessionAuth

  
# ACCOUNTS ENDPOINTS LOGIC:

# Authentication views - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -


class AccountsAPIView(APIView):
	authentication_classes = [StrictSessionAuth]
	permission_classes = [AllowAny]

class AuthenticatedAPIView(AccountsAPIView):
	permission_classes = [IsAuthenticated]
```

- [x] 3.2) In the same file, and right after the first views, add these essential ones too:
```python
from django.contrib.auth import authenticate, login, logout
from django.utils.decorators import method_decorator
from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response

from . import serializers


@method_decorator(ensure_csrf_cookie, name="dispatch")
class CsrfView(AccountsAPIView):
	"""Forces Django to set the CSRF cookie on the response so the front-end can later include the CSRF token in mutating requests (POST/PUT/PATCH/DELETE). Classic pattern for SPA + session authentication."""
	def get(self, request: Request) -> Response:
		return Response(status=status.HTTP_204_NO_CONTENT)

  
class LoginView(AccountsAPIView):
	"""Standard session-based login endpoint. If successul, it creates the session and returns the serialized user data via UserSerializer."""
	def post(self, request: Request) -> Response:
		serializer = serializers.LoginSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)
		
		user = authenticate(request, **serializer.validated_data)
		if user is None:
			return Response({"detail": "Invalid credentials."}, status=status.HTTP_400_BAD_REQUEST)
		  
		login(request, user)
		return Response(serializers.UserSerializer(user).data)


class LogoutView(AuthenticatedAPIView):
	"""Ends the current session."""
	def post(self, request: Request) -> Response:
		logout(request)
		return Response(status=status.HTTP_204_NO_CONTENT)
		
		
class MeView(AuthenticatedAPIView):
	"""'Who am I?' So this endpoint is for SPA architecture. This view initializes the auth store in front-end, not for a 'profile' page."""
	def get(self, request: Request) -> Response:
		return Response(serializers.UserSerializer(request.user).data)
```

---
## 4) Expose endpoints to the Django Core:
- [x] 4.1) In `/apps/accounts/urls_api.py`:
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

- [x] 4.2) Make sure in `/core/urls.py` the Accounts sub-app has its router configured:
```python
#...

# CORE REST-API ENDPOINTS:
# Not language-prefixed!
urlpatterns += [
	path("api/accounts/", include("apps.accounts.urls_api")),
]
```

---

Done. 

---
## For your information, back-end of the user registration via external front-end:
[/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-external](/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-external.md)



