#### Python > Django > Authenticated Users
# Extending user authentication to the front-end

---

If your project requires a login from a front-end's form, and/or to show *User Profile* as a page on there, or even a simple user registering from the front-end, you must use these roadmap, regardless what front-end solution the project requires, Django demands these settings. 

Let's create another model/table in order to isolate extra data associate with each user. That's why here you'll create a `UserProfile` class.

---
## Before:
1. [x] Check the project's documentation to make sure it really need a front-end user authentication. In case to review your necessity, check the best solution here: [/python/web-development/django/3-1-models-database/3-users/\_users-auth-setup](/python/web-development/django/3-1-models-database/3-users/_users-auth-setup.md)

---
## 1) Create a sub-app called `accounts`:
- [x] This sub-app name (`accounts`) is a convention, so you will see mentions about it everywhere. Create it: [/python/web-development/django/2-creating-and-deleting-apps/creating](/python/web-development/django/2-creating-and-deleting-apps/creating.md)

---
## 2) (If applicable) In `/apps/accounts/validators.py`:
- [x] 2.1) First, include these constants in `/apps/accounts/consts.py`:
```python
# OTHERS
#...
INT_USERNAME_MIN = 3 # Duplicated on front-end (/frontend/<PATH---HEREEEEEEEEEEEEEEEEEEEEE)
INT_USERNAME_MAX = 15 # Duplicated on front-end (/frontend/<PATH---HEREEEEEEEEEEEEEEEEEEEEE)
```

- [x] 2.2) In case users can be registered through the front-end, create the opt-in validation for `validators.py` file:
```python
from django.core.exceptions import ValidationError
from . import consts

def validate_username(value: str) -> None:
	"""Additional server-side validation for username requirements.
	CRITICAL: It's duplicated with the front-end's /<XXXXXXXXXXXXXXXXXXXX--PATH-HERE--XXXXXXXXXXXXXXXXXXXX>!"""
	
	if not consts.INT_USERNAME_MIN <= len(value) <= consts.INT_USERNAME_MAX:
		raise ValidationError(
			"Username must contain between 3 and 15 characters.",
			code="invalid_length",
		)
	
	if not value[0].islower() or not value[0].isalpha():
		raise ValidationError(
			"Username must start with a lowercase letter.",
			code="invalid_start",
		)
	
	if not all(char.islower() or char.isdigit() or char in "_.-" for char in value):
		raise ValidationError(
			"Username can contain only lowercase letters, numbers, underscores, periods, and hyphens.",
			code="invalid_characters",
		)

def validate_user_agreement(is_superuser: bool = False, accepted_terms: bool = False):
	"""Server-side validation for ordinary users to accept the app's terms."""
	if not is_superuser and not accepted_terms:
		raise ValidationError(
			{"accepted_terms": "To use our services, you must read and accept our terms."}
		)
```

---   
## 3) In `/apps/accounts/models.py`:
- [x] The built-in class `User` is a child of `AbstractUser` class where all original fields are. That said, let's extend the original class with the fields we need. Go to `models.py` and work on it based in this example below. E.g.:
```python
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.functions import Lower
from . import validators


class User(AbstractUser):
	"""Overriding the original fields just to custom them (as translating, for example)."""
	
	username = models.CharField(
		max_length=15,
		unique=True,
		validators=[validators.validate_username],
	)
	email = models.EmailField(
		max_length=255,
		unique=True,
		blank=False,
		verbose_name="E-mail",
		help_text="",
	)
	# Except fields right above, those original fields from AbstractUser are not been overridden, so they're working as expected!
	
	# Below, new fields to extending the User features:
	profile_type = models.PositiveSmallIntegerField(
		# This attr can be ignored in CMS and front-end case you don't need, but keep its value 1!
		default=1,
		blank=False,
		# verbose_name="Profile Type",
		# help_text="",
	)
	lang_ui = models.ForeignKey(
		Language,
		to_field="code",
		related_name="user",
		on_delete=models.SET_NULL,
		null=True,
		blank=False,
		verbose_name="Interface Language",
		help_text="",
	)
	# This attribute can be invisible once the reason behind the hood is to make this more flexible, depending the project:
	accepted_terms = models.BooleanField(
		default=False,
		verbose_name="Accepted Terms",
		help_text="",
		# error_messages in validators.py
	)
	# 'password' from the built-in class xxxxx.
	# 'date_joined' (like a created_at) from the built-in class AbstractUser.
	# 'last_login' from the built-in class AbstractBaseUser.
	
	class Meta:
		db_table = "auth_user" # I like to keep the original name!
		ordering = ["username"]
		verbose_name = "User"
		verbose_name_plural = "Users"
		constraints = [
			models.UniqueConstraint(
				Lower("email"),
				name="user_unique_email_lowered",
			),
		]
	
	def __str__(self):
		return self.username
		
	def clean(self):
		"""Built-in Model method to cross-field custom validations at the model-level once the code explicit calls full_clean() before save() the instance."""
		super().clean()
		validators.validate_user_agreement(self.is_superuser, self.accepted_terms)


class UserProfile(models.Model):
	"""A reusable one-to-one profile model. A profile isn't auto-created by this model. To create an instance in registration: UserProfile.objects.get_or_create(user=user)."""
	user = models.OneToOneField(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,  # Del the UserProfile if the User is deleted.
		related_name="profile",
	)
	bio = models.TextField(
		max_length=255,
		default="",
		blank=True,
		verbose_name="Bio",
		help_text="",
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)
	
	def __str__(self):
		return f"{self.user.username}'s profile"
```

---
## 4) Create `/apps/accounts/signals.py`:
- [x] Create a signal to automatically create a `UserProfile` instance once a `User` is created from the app front-end or CMS. Users get created from several places (admin, front-end registration, `createsuperuser`, shell, tests). A `post_save()` signal on `User` is the one spot that guarantees “every user has a profile” without repeating logic everywhere.
```python
from django.dispatch import receiver
from django.db.models.signals import post_save
from . import models

# Creates and associates one of UserProfile types to the new User:
@receiver(post_save, sender=models.User)
def create_user_profile(sender, instance, created, raw, **kwargs):
	if created and not raw:  # 'raw' skips fixture loading!
		if instance.profile_type == 1:
			models.UserProfile.objects.get_or_create(
				user=instance,
				# defaults={},  # If needed, you can populate initial values for fields.
			)
		else:
			# Reserved space in case more profile types available.
			pass
```

---
## 5) Edit `/apps/accounts/apps.py`:
- [x] Register the `signals` file in there:
```python
from django.apps import AppConfig

class AccountsConfig(AppConfig):
	default_auto_field = 'django.db.models.BigAutoField'
	name = 'apps.accounts'

	def ready(self):
		from . import signals  # noqa: F401
```

---
## 6) Declare globally on Django which sub-app and model class manages user and permissions:
- [x] 6.1) In `/core/settings.py`, update user model address, pointing it to the new sub-app (`accounts`): [/python/web-development/django/3-1-models-database/3-users/importing-users](/python/web-development/django/3-1-models-database/3-users/importing-users.md)

- [x] 6.2) Still in the same file (`settings.py`), include these vars:
```python
SESSION_COOKIE_AGE = 2419200  # a month
LOGIN_URL = 'accounts:login'  # It's built-in.
LOGIN_REDIRECT_URL = 'accounts:profile'  # On CMS only!
LOGOUT_REDIRECT_URL = 'accounts:login'  # On CMS only!
```

---
## 7) In Django Core:
- [x] Declare the new sub-app router, in `/core/urls.py`:
```python
# CORE ENDPOINTS DECLARATION:
# ...
# APPLICATION:
path('accounts/', include('apps.accounts.urls')),
# ...
```

---
## 8) Update the database schema:
- [x] Run `makemigrations` and `migrate` commands!

---
## 9) In `/apps/accounts/forms.py`:
- [x] In `/apps/accounts/forms.py` create these Admin forms customizations:
```python
from typing import Any
from django import forms
from django.contrib.auth.forms import AdminUserCreationForm as BaseAdminUserCreationForm
from django.contrib.auth.forms import UserChangeForm as BaseUserChangeForm
from . import models


class UniqueEmailMixin:
    """Case-insensitive unique email; safe for both create and edit forms."""

    # Typing:
	instance: Any
	cleaned_data: dict[str, Any]

    def clean_email(self):
        email = self.cleaned_data["email"]
        duplicates = models.User.objects.filter(email__iexact=email)
        if self.instance.pk:
            duplicates = duplicates.exclude(pk=self.instance.pk)
        if duplicates.exists():
            raise forms.ValidationError("A user with this email already exists.")
        return email


class AdminUserCreationForm(UniqueEmailMixin, BaseAdminUserCreationForm):
    class Meta(BaseAdminUserCreationForm.Meta):
	    # Model tied used to populate it:
        model = models.User
        # Ordering fields on the form:
        fields = (
	        "username",
	        "email",
	        "accepted_terms",
		)

class AdminUserChangeForm(UniqueEmailMixin, BaseUserChangeForm):
    class Meta(BaseUserChangeForm.Meta):
	    # Model tied used to populate it:
        model = models.User
```

---
## 10) In `/apps/accounts/admin.py`:
- [x] In `/apps/accounts/admin.py`:
```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
#from django.utils.translation import gettext_lazy as _

from . import forms, models


class UserProfileInline(admin.StackedInline):
	'''UserProfile data to be used in the Admin detail-view of User's instance.'''
    model = models.UserProfile
    fk_name = "user"  # required: UserProfile has two FKs to User (user and updated_by)
    can_delete = False  # the profile lives and dies with its user
    extra = 0
    max_num = 1
    fields = (
		"bio",
		"created_at",
		"updated_at",
		"updated_by",
	)
    readonly_fields = (
	    "created_at",
	    "updated_at",
	    "updated_by",
	)


@admin.register(models.User)
class UserAdmin(DjangoUserAdmin):
	'''Customizing the management of the users on the CMS.'''
    form = forms.AdminUserChangeForm
    add_form = forms.AdminUserCreationForm
    inlines = [UserProfileInline]

    list_display = (
        "username",
        "email",
        # "first_name",
	    # "last_name",
        # "profile_type",
        "lang_ui",
        "accepted_terms",
        "is_staff",
        "is_active",
        "date_joined",
        # "last_login",
    )
    list_filter = (
	    *DjangoUserAdmin.list_filter,
	    "lang_ui",
	    "profile_type",
	    "accepted_terms",
	)
    list_select_related = ("lang_ui",)
    search_fields = (
	    "username",
	    "email",
	    "first_name",
	    "last_name",
	)
    readonly_fields = (
	    "last_login",
	    "date_joined",
	    "profile_type",
	    "updated_at",
	    "updated_by",
	)

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "email",
                    "lang_ui",
                    "accepted_terms",
                    "usable_password",
                    "password1",
                    "password2",
                ),
            },
        ),
    )
    
    fieldsets = tuple(DjangoUserAdmin.fieldsets or ()) + (
        (
	        "Service", {
		        "fields": (
			        "profile_type",
			        "lang_ui",
			        "accepted_terms",
				)
			}
		),
        (
	        "Audit", {
				"fields": (
					"updated_at",
					"updated_by",
				)
			}
		),
    )

    def get_inline_instances(self, request, obj=None):
	    '''Built-in admin method that returns the inline model admin instances to be displayed on the model's admin page.'''
        # On the add page there is no user yet. The post_save signal creates the profile, so showing the inline here would try to create a second one (unique violation).
        if obj is None:
            return []
        return super().get_inline_instances(request, obj)

    def save_model(self, request, obj, form, change):
	    '''Built-in admin method that allows you to customize what happens when a model is saved through the Django CMS interface.'''
        obj.updated_by = request.user
        super().save_model(request, obj, form, change)

    def save_formset(self, request, form, formset, change):
	    '''Built-in admin method that customizes the saving objs submitted via inline formset.'''
        instances = formset.save(commit=False)
        for instance in instances:
            instance.updated_by = request.user
            instance.save()
        formset.save_m2m()


@admin.register(models.UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
	'''Customizing the management of the user profiles on the CMS, individually.'''
    list_display = (
	    "user",
	    # "bio",
	    "created_at",
	    "updated_at",
	)
    # list_filter = ()
    list_select_related = ("user",)  # Once user is a FK in list_display, Django automatically set it as select_related in QS.
    search_fields = (
	    "user__username",
	    "user__email",
	    "bio",
	)
    fields = (
	    "user",
	    "bio",
	    "created_at",
	    "updated_at",
	    "updated_by",
	)
    readonly_fields = (
	    "user",
	    "created_at",
	    "updated_at",
	    "updated_by",
	)
		
    def has_add_permission(self, request):
	    """This built-in method should return True if adding obj's allowed."""
        return False  # profiles are created by the signal, never by hand.

    def has_delete_permission(self, request, obj=None):
		"""This built-in method should return True if deleting obj is permitted."""
		# If no superuser or if in the userprofile list-view/detail-view, don't allow deletion:
		if not request.user.is_superuser or request.path.startswith(
			"/admin/accounts/userprofile/" # or '/admin/auth/userprofile/'
		):
			return False
		# Otherwise, if through other sections like deleting the user itself, it's okay:
		return super().has_delete_permission(request, obj)

    def save_model(self, request, obj, form, change):
	    """Built-in admin method that allows you to customize what happens when a model is saved through the Django CMS interface."""
        obj.updated_by = request.user
        super().save_model(request, obj, form, change)
```

---
## 11) Authentication needs based on the front-end solution:
- [x] Which front-end solution this project demand (it should be declared in the project's [TDD](/python/web-development/django/document-templates/tdd.md)):
	- 11A) Built-in Django solution (Django Template): [/python/web-development/django/3-1-models-database/3-users/for-django-template](/python/web-development/django/3-1-models-database/3-users/for-django-template.md)
	- 11B) Or external front-end solution: [/python/web-development/django/3-1-models-database/3-users/for-external-solution](/python/web-development/django/3-1-models-database/3-users/for-external-solution.md)

---
## 12) Test it:
- [x] Test it: [/python/web-development/django/1-install-and-first-steps/2.1-installed-project-testing](/python/web-development/django/1-install-and-first-steps/2.1-installed-project-testing.md)

Done.

---
## Make sure you know how to import a user in back-end:
[/python/web-development/django/3-1-models-database/3-users/importing-users](/python/web-development/django/3-1-models-database/3-users/importing-users.md)


