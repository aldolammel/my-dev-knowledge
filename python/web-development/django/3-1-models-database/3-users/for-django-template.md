#### Python > Django > Authenticated Users
# Creating the user authentication's endpoints (logic and route) for *Django Templates*

---
## Before:
- This roadmap is a minor part of this initial one: [/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth](/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth.md)

---
## X) Create the Account template folders and its html files:
Create these folders and the html files: `/apps/accounts/templates/user/`
- [register.html](/python/web-development/django/9-forms/user-register-form.md)
- [profile.html](/python/web-development/django/9-forms/user-profile-form.md)
- [login.html](/python/web-development/django/9-forms/user-login.md)
- [logout.html](/python/web-development/django/10-login-and-logout/3-logout-in-django.md)
- all password html files to organized here soon: `/python/web-development/django/9-forms/registration/`

And apparently this is important to be overridden the original one:
create in there: `password_reset_email.html`
```html
{% autoescape off %}
{{ protocol }}://{{ domain }}{% url 'accounts:password_reset_confirm' uidb64=uid token=token %}
{% endautoescape %}
```
Why: Reset email template - django’s default email template reverses `password_reset_confirm` without the namespace and would fail with `NoReverseMatch`. That’s why `email_template_name` is overridden (==I NEVER CONFIRMED THAT==)

---
## X) In `/apps/accounts/views.py`:
```python
from django.contrib.auth import login, views as auth_views
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView

from . import forms
from . import models

class RegisterView(CreateView):
    form_class = forms.RegistrationForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("accounts:profile")

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("accounts:profile")
        return super().dispatch(request, *args, **kwargs)

    @transaction.atomic
    def form_valid(self, form):
        response = super().form_valid(form)  # saves the user; the post_save signal creates the profile
        login(self.request, self.object)
        return response

class LoginView(auth_views.LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True

class LogoutView(auth_views.LogoutView):
    # POST only since Django 5.0, so the template needs a <form method="post">
    pass

class PasswordChangeView(SuccessMessageMixin, auth_views.PasswordChangeView):
    template_name = "accounts/password_change.html"
    success_url = reverse_lazy("accounts:profile")
    success_message = "Your password was changed."

class PasswordResetView(auth_views.PasswordResetView):
    template_name = "accounts/password_reset.html"
    email_template_name = "accounts/password_reset_email.html"
    subject_template_name = "accounts/password_reset_subject.txt"
    success_url = reverse_lazy("accounts:password_reset_done")

class PasswordResetDoneView(auth_views.PasswordResetDoneView):
    template_name = "accounts/password_reset_done.html"

class PasswordResetConfirmView(auth_views.PasswordResetConfirmView):
    template_name = "accounts/password_reset_confirm.html"
    success_url = reverse_lazy("accounts:password_reset_complete")

class PasswordResetCompleteView(auth_views.PasswordResetCompleteView):
    template_name = "accounts/password_reset_complete.html"

class OwnProfileMixin(LoginRequiredMixin):
    """Always resolves to the logged-in user's profile, never one picked via the URL."""

    model = models.UserProfile

    def get_object(self, queryset=None):
        return get_object_or_404(
	        # TODO Should you include profile_type?
            models.UserProfile.objects.select_related("user", "platform", "lang_writing", "bio"),
            user=self.request.user,
        )

class ProfileView(OwnProfileMixin, DetailView):
    template_name = "accounts/profile.html"
    context_object_name = "profile"

class ProfileUpdateView(OwnProfileMixin, SuccessMessageMixin, UpdateView):
    form_class = forms.ProfileForm
    template_name = "accounts/profile_form.html"
    success_url = reverse_lazy("accounts:profile")
    success_message = "Profile updated."

    def form_valid(self, form):
        form.instance.updated_by = self.request.user  # AuditMixin field, not editable in the form
        return super().form_valid(form)
```

---
## X) In `/apps/accounts/urls.py`:

```python
from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("register/", views.RegisterView.as_view(), name="register"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path("password-change/", views.PasswordChangeView.as_view(), name="password_change"),
    path("password-reset/", views.PasswordResetView.as_view(), name="password_reset"),
    path("password-reset/done/", views.PasswordResetDoneView.as_view(), name="password_reset_done"),
    path(
        "password-reset/<uidb64>/<token>/",
        views.PasswordResetConfirmView.as_view(),
        name="password_reset_confirm",
    ),
    path(
        "password-reset/complete/",
        views.PasswordResetCompleteView.as_view(),
        name="password_reset_complete",
    ),
    path("profile/", views.ProfileView.as_view(), name="profile"),
    path("profile/edit/", views.ProfileUpdateView.as_view(), name="profile_edit"),
]
```

---
## X) In `/apps/accounts/serializers.py`:
`clean()` isn’t called by `create_user()` or serializers. The `accepted_terms` rule works in the admin (ModelForm) but not in the API, so the registration serializer must enforce it explicitly:
```python
from django.core.exceptions import ValidationError
from rest_framework import serializers
from rest_framework.exceptions import ValidationError as DRFValidationError

from . import models, validators

class RegisterSerializer(serializers.ModelSerializer):
	class Meta:
		model = models.User
		fields = ["username", "email", "password", "accepted_terms"]
		extra_kwargs = {"password": {"write_only": True}}
		
		def validate(self, attrs):
			attrs = super().validate(attrs)
			try:
				validators.validate_user_agreement(
					is_superuser=False,  # self-register never creates superusers!
					accepted_terms=attrs.get("accepted_terms", False),
				)
		
			except ValidationError as except_:
				# except_.message_dict is {"accepted_terms": ["..."]}, which is the shape DRF expects
				raise DRFValidationError(except_.message_dict)
			return attrs
		
		def create(self, validated_data):
			return models.User.objects.create_user(**validated_data)
```

---

Done.