from django.urls import path
from rest_framework.routers import DefaultRouter

from . import views

# SUB-APP URL PREFIX:
# It's defined in /core/urls.py

# SUB-APP DJANGO ENDPOINTS DECLARATIONS:
# In ./urls.py

# SUB-APP REST-API RESOURCE-ORIENTED ENDPOINTS:
# When endpoint represents a collection + individual items that should follow REST verbs!
# Each route = http://localhost:8000/<subapp_url_prefix>/<route_string>/<view_lookup_field>/
router = DefaultRouter()
#router.register("users", views.PublicUserViewSet, basename="public-user")

# SUB-APP REST-API ACTION-ORIENTED ENDPOINTS:
# When endpoint is not classic CRUD!
# Each URL = http://localhost:8000/<subapp_url_prefix>/<path>
urlpatterns = [
    #path("auth/csrf/", views.CsrfView.as_view(), name="csrf"),
    #path("auth/login/", views.LoginView.as_view(), name="login"),
    #path("auth/logout/", views.LogoutView.as_view(), name="logout"),
    #path("auth/me/", views.MeView.as_view(), name="me"),
    # MERGING ALL SUB-APP ENDPOINTS BEFORE CORE URLS.PY:
    *router.urls,
]
