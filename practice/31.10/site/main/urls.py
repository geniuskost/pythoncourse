from django.urls import path

from . import views

urlpatterns = [
    path('', views.first, name='first'),
    path('second/', views.second, name='second'),
    path('third/', views.third, name='third'),
    path('time/', views.clock, name='clock'),
    path('date/', views.today, name='today'),
]
