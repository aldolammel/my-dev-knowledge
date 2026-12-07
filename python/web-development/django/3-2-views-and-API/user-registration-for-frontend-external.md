#### Python > Django > API
# Creating a user registration for external front-end solution

---
## Before:
- [ ] Assuming you've done all previous steps from this user authentication roadmap: [/python/web-development/django/3-1-models-database/3-users/\_users-auth-setup](/python/web-development/django/3-1-models-database/3-users/_users-auth-setup.md)
- [ ] Assuming the project uses [Django REST Framework](/python/web-development/django/component-libraries/django-rest-framework/_install.md) as dependency and it's already integrated.

---
## 1) Creating the serializer:
- [ ] 1.1) In `/apps/accounts/serializers.py`, create the `RegisterSerializer` class based your user class attributes to identify which fields you include in this JSON. E.g.:
```python
from django.contrib.auth import get_user_model, password_validation
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from . import models

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    """xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"""
    
    # Explicit Fields declaration:
    lang_ui = serializers.SlugRelatedField(
        slug_field="code",
        queryset=Language.objects.filter(supported_ui=True),
    )
    password = serializers.CharField(
        write_only=True, trim_whitespace=False, style={"input_type": "password"}
    )
    password_confirm = serializers.CharField(
        write_only=True, trim_whitespace=False, style={"input_type": "password"}
    )
    accepted_terms = serializers.BooleanField()

    class Meta:
	    # Which model class the data's coming from:
        model = models.User
        # Which fields (attributes) specifically:
        fields = [
            "username",
            "email",
            "lang_ui",
            "password",
            "password_confirm",
            # "accepted_terms",
			# "last_login",
			# "date_joined",
        ]

    def validate_email(self, value: str) -> str:
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value
        
    def validate_lang_ui(self, value: str) -> str:
	    if not Language.objects.filter(code=value, supported_ui=True).exists():
	        raise serializers.ValidationError("Unsupported interface language.")
	    return value

	def validate_lang_writing(self, value: str) -> str:
	    if not Language.objects.filter(code=value).exists():
	        raise serializers.ValidationError("Unsupported language.")
	    return value

    def validate_accepted_terms(self, value: bool) -> bool:
        if not value:
            raise serializers.ValidationError("You must accept the Terms of Use.")
        return value

    def validate(self, attrs: dict) -> dict:
        if attrs["password"] != attrs["password_confirm"]:
            raise serializers.ValidationError({"password_confirm": ["Passwords do not match."]})

        # Runs AUTH_PASSWORD_VALIDATORS, including similarity to username/email:
        candidate = User(username=attrs["username"], email=attrs["email"])
        try:
            password_validation.validate_password(attrs["password"], user=candidate)
        except DjangoValidationError as exc:
            raise serializers.ValidationError({"password": list(exc.messages)})
        return attrs

	def create(self, validated_data: dict) -> "User":
        validated_data.pop("password_confirm")
        password = validated_data.pop("password")

        # Inactive until the email is confirmed (sitemap: "User Email Confirmation"):
        return User.objects.create_user(password=password, is_active=False, **validated_data)
```

- [ ] 1.2) (If applicable) Still in the `serializers.py`, include the serializer for email confirmation using Django built-in solution:
```python
from django.utils.encoding import force_str
from django.utils.http import urlsafe_base64_decode
from .tokens import email_confirmation_token  # original one: from django.contrib.auth.tokens import default_token_generator


class ConfirmEmailSerializer(serializers.Serializer):
	"""xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"""
    
    # Explicit Fields declaration:
    uid = serializers.CharField()
    token = serializers.CharField()

    def validate(self, attrs: dict) -> dict:
        try:
            user = User.objects.get(pk=force_str(urlsafe_base64_decode(attrs["uid"])))
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            user = None
		
		if user is None or not email_confirmation_token.check_token(user, attrs["token"]):  # Using the custom token function!
            raise serializers.ValidationError({"token": ["Invalid or expired link."]})

        attrs["user"] = user
        return attrs
```

- [ ] 1.3) (If applicable) Still in the `serializers.py`, create a serializer for those weirdos what can't find an specific email in their inboxes: 
```python
class ResendConfirmationSerializer(serializers.Serializer):
    email = serializers.EmailField()
```

- [ ] 1.4) (If applicable) Still in the `serializers.py`, create a serializer for languages (good example how to deal with drop-downs in this situation, creating a isolated serializer):
```python
class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Language
        fields = [
	        "name",
	        "code",
	        "supported_ui",
		]
```

---
## 2) Creating the email logic for register confirmation:
- [ ] 2.1) In `/apps/accounts/utils.py`, create a custom token generator to be used to confirm the user registration (and their valid email address):
```python
# This is a custom version of the Django built-in "email_confirmation_token". This version expects the "is_active" attribute in User instance and manage its benefits.

from django.contrib.auth.tokens import PasswordResetTokenGenerator


class EmailConfirmationTokenGenerator(PasswordResetTokenGenerator):
    key_salt = "apps.accounts.EmailConfirmationTokenGenerator"

    def _make_hash_value(self, user, timestamp) -> str:
        return f"{super()._make_hash_value(user, timestamp)}{user.is_active}"


email_confirmation_token = EmailConfirmationTokenGenerator()
```
- [ ] 2.2) Still in `/apps/accounts/utils.py`, create the sender itself:
```python
from urllib.parse import urlencode

from django.conf import settings
from .tokens import email_confirmation_token  #original one: from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils import translation
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode


def send_confirmation_email(user) -> None:
    query = urlencode(
        {
            "uid": urlsafe_base64_encode(force_bytes(user.pk)),
            "token": email_confirmation_token.make_token(user),  # Using the custom one!
        }
    )
    link = f"{settings.FRONTEND_URL}/confirmed?{query}"

    # Writes the email in the language the user chose at sign-up:
    with translation.override(user.lang_ui_id):
        subject = "Confirm your email"
        body = render_to_string("accounts/email/confirm_email.txt", {"user": user, "link": link})

    send_mail(subject, body, None, [user.email])  # None = DEFAULT_FROM_EMAIL
```
- [ ] 2.3) In `/apps/accounts/templates/accounts/email/confirm_email.txt`, create the message:
With translation support:
```txt
{% load i18n %}{% autoescape off %}{% blocktranslate with username=user.username %}Hi {{ username }}, welcome to AirProcedures! Open the link below to confirm your email address:{% endblocktranslate %}

{{ link }}

{% translate "If you did not create this account, you can ignore this message." %}
{% endautoescape %}
```
Without translation support:
```txt
{% autoescape off %}
Hi {{ username }}, welcome to AirProcedures! Open the link below to confirm your email address:

{{ link }}

If you did not create this account, you can ignore this message.
{% endautoescape %}
```

---
## 3) Creating views:
- [ ] 3.1) In `/apps/accounts/views.py`, create the view for the front-end's register form:
```python
import logging
from rest_framework.throttling import ScopedRateThrottle

from . import utils

logger = logging.getLogger(__name__)

class RegisterView(AccountsAPIView):
	throttle_classes = [ScopedRateThrottle]
    throttle_scope = "register"

    def post(self, request: Request) -> Response:
        serializer = serializers.RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        try:
            utils.send_confirmation_email(user)
        except Exception:
            # The account exists already, so don't turn it into a 500 for the visitor:
            logger.exception("Confirmation email failed for user id=%s", user.pk)
        return Response(status=status.HTTP_201_CREATED)
```

- [ ] 3.2) Still in the file (`views.py`), create the view for the email confirmation:
```python
class ConfirmEmailView(AccountsAPIView):
    def post(self, request: Request) -> Response:
        serializer = serializers.ConfirmEmailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        if not user.is_active:
            user.is_active = True
            user.save(update_fields=["is_active"])
        return Response(status=status.HTTP_204_NO_CONTENT)
```

- [ ] 3.3) Still in the file (`views.py`), create the endpoint logic for the re-sending email-confirmation:
```python
from django.core.cache import cache
from rest_framework.throttling import ScopedRateThrottle

RESEND_COOLDOWN_SECONDS = 300


class ResendConfirmationView(AccountsAPIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "resend_confirmation"

    def post(self, request: Request) -> Response:
        serializer = serializers.ResendConfirmationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = models.User.objects.filter(
            email__iexact=serializer.validated_data["email"], is_active=False
        ).first()
        # cache.add only succeeds if the key doesn't exist yet: a per-account cooldown,
        # so one inbox can't be flooded even by many different IPs.
        if user and cache.add(
            f"resend-confirmation:{user.pk}", True, timeout=RESEND_COOLDOWN_SECONDS
        ):
            try:
                send_confirmation_email(user)
                cache.set(f"resend-confirmation:{user.pk}", True, timeout=RESEND_COOLDOWN_SECONDS)
            except Exception:
                logger.exception("Resend confirmation failed for user id=%s", user.pk)

        # Always the same answer, so it never reveals which emails are registered:
        return Response(status=status.HTTP_204_NO_CONTENT)
```

- [ ] 3.4) (If applicable) Still in the file (`views.py`), create the endpoint logic for the language drop-down:
```python
from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

class LanguageListView(ListAPIView):
    """Public: the registration form needs it before any login."""

    authentication_classes = []
    permission_classes = [AllowAny]
    pagination_class = None  # Small list, so the response is a plain array!
    queryset = models.Language.objects.order_by("name")
    serializer_class = serializers.LanguageSerializer
```
---
## 4) Declare the endpoint routes:
- [ ] 4.1) In `/apps/accounts/urls_api.py`:
```python
# All of them are actions, so include them in "urlpatterns":
path("auth/register/", views.RegisterView.as_view(), name="register"),
path("auth/confirm-email/", views.ConfirmEmailView.as_view(), name="confirm-email"),
path("auth/resend-confirmation/", views.ResendConfirmationView.as_view(), name="resend-confirmation"),
path("languages/", views.LanguageListView.as_view(), name="language-list"),
```

- [ ] 4.2) (If applicable) In case the `Language` model class comes from another sub-app, create the `/apps/another_subapp/urls_api.py` following this pattern: [/python/web-development/django/z-project-examples/proj-aldolammel-style/apps/sub_app_1/urls_api.py](/python/web-development/django/z-project-examples/proj-aldolammel-style/apps/sub_app_1/urls_api.py) 

- [ ] 4.3) (If applicable) Add in that `/apps/another_subapp/urls_api.py` inside the `urlpatterns` list:
```python
#...

# SUB-APP REST-API ACTION-ORIENTED ENDPOINTS:
path("languages/", views.LanguageListView.as_view(), name="language-list"),
#...
```

- [ ] 4.4) (If applicable) In case the `Language` model class comes from another sub-app, declare the sub-app API endpoint address in `/core/urls.py`:
```python
path("api/<subappname>/", include("apps.<subappname>.urls_api")),
```

---
## 5) Configuration on the core:
- [ ] Before:
	- Assuming you know how to check/create environment vars for Django: [/python/web-development/django/3-1-models-database/env-vars-on-django](/python/web-development/django/3-1-models-database/env-vars-on-django.md)

- [ ] 5.1) Define these env vars:
```python
FRONTEND_URL = env("FRONTEND_URL")  # e.g. http://localhost:5173 in dev
DEFAULT_FROM_EMAIL = env("DEFAULT_FROM_EMAIL", default="planeprocedures@gmail.com")
# Dev: emails are printed in the runserver terminal. In prod, set an SMTP backend via env.
EMAIL_BACKEND = env("EMAIL_BACKEND", default="django.core.mail.backends.console.EmailBackend")
```

- [ ] 5.2) Add the Throttle Rates in the current DRF dictionary:
```python
REST_FRAMEWORK = {
	#...
	"DEFAULT_THROTTLE_RATES": {
        "register": "5/hour",
        "resend_confirmation": "5/hour",
    },
}
```

---

Done.

---
## For your information, all of this but in the front-end:
- Using Vue: [/javascript/web-development/frontend/vue/4-backend-integration/registration-form-integration](/javascript/web-development/frontend/vue/4-backend-integration/registration-form-integration.md)

