from django.contrib import admin
from django.urls import path, re_path

from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    # re_path шукає регулярним виразом: підрядок "alex" у будь-якому місці адреси, без урахування регістру
    re_path(r'(?i)alex', views.alex, name='alex'),
]
