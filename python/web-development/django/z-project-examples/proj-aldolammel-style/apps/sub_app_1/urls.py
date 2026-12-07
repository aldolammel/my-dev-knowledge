# from django.urls import path
# from . import views

# NAMESPACE
app_name = "subappnamehere"

"""
Sub-app endpoint declaration model:
https://github.com/aldolammel/my-dev-knowledge/blob/main/python/web-development/django/3-2-views-and-API/2-building-urls/3-urls-from-subapp.md
"""

# SUB-APP URL PREFIX:
# It's defined in /core/urls.py

# SUB-APP DJANGO ENDPOINTS DECLARATIONS:
# (admin, template views, etc)
urlpatterns = []

# SUB-APP REST-API DECLARATIONS:
# In ./urls_api.py
