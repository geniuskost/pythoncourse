from django.contrib import admin
from django.urls import path

from info import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/fact', views.fact, name='fact'),
    path('api/exchange', views.exchange, name='exchange'),
]
