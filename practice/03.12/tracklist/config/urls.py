from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from music.views import TrackViewSet

router = DefaultRouter()
router.register('tracks', TrackViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
