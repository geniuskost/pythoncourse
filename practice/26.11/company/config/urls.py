from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.generic import RedirectView

from company import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('company.api_urls')),
    path('', include('company.urls')),
    path('contacts/', include('offices.urls')),
    re_path(r'^contact(?:/.*)?$', RedirectView.as_view(pattern_name='contacts')),
    *static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT),
    re_path(r'^.*$', views.not_found),
]

handler404 = 'company.views.not_found'
