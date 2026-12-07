# from django.conf import settings
# from django.conf.urls.i18n import i18n_patterns
from django.contrib import admin
from django.urls import path, include
# from django.views.generic.base import RedirectView

# CORE ENDPOINTS DECLARATION:
urlpatterns = [
    path('admin/', admin.site.urls),  # http://localhost:8000/admin/
    # path("cms/", RedirectView.as_view(url="/admin/")),
    # APPLICATION:
    # path("accounts/", include("apps.accounts.urls")),
    path('subappname/', include('apps.subappname.urls')),
    # OTHERS:
    # Reserved space...
]

# CORE REST-API ENDPOINTS:
# Not language-prefixed!
urlpatterns += [
    #path("api/accounts/", include("apps.accounts.urls_api")),
]
