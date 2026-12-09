#### Python > Django > Authenticated Users
# Authentication needs for *Django Templates*

---
## Before:
- This roadmap is an extension of this one: [/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth](/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth.md)

---
## X) Create the *Accounts* template folders and its HTML files:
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
xxxxxxxxxxxxxxx
```

---
## X) In `/apps/accounts/urls.py`:

```python
xxxxxxxxxxxxxxxxxxxxxxx
```

---
## X) In `/apps/accounts/serializers.py`:
`clean()` isn’t called by `create_user()` or serializers. The `accepted_terms` rule works in the admin (ModelForm) but not in the API, so the registration serializer must enforce it explicitly:
```python
xxxxxxxxxxxxxxxxxxxxx
```

---

Done.