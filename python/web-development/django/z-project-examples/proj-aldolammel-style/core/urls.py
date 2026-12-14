# from django.conf import settings
# from django.conf.urls.i18n import i18n_patterns
from django.contrib import admin
from django.urls import path, include
# from django.views.generic.base import RedirectView

from apps.accounts.consts import PATH_ACCOUNTS, PATH_ACCOUNTS_API
from apps.<subappname>.consts import PATH_<SUBAPPSNAME>

# CORE ENDPOINTS DECLARATION:
urlpatterns = [
    path('admin/', admin.site.urls),  # http://localhost:8000/admin/
    # path("cms/", RedirectView.as_view(url="/admin/")),
    # APPLICATION:
    # path(PATH_ACCOUNTS, include("apps.accounts.urls")),
    path('subappname/', include('apps.subappname.urls')), # <---- apply the PATH_<SUBAPPSNAME> only for the path!
    # OTHERS:
    # Reserved space...
]

# CORE REST-API ENDPOINTS:
# Not language-prefixed!
urlpatterns += [
    #path("api/accounts/", include("apps.accounts.urls_api")),  # <---- apply the PATH_ACCOUNTS_API only for the path!
]
