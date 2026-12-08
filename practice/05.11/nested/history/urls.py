from django.urls import path

from . import views

urlpatterns = [
    path('', views.history, name='history'),
    path('dates/', views.history_dates, name='history_dates'),
    path('facts/', views.history_facts, name='history_facts'),
]
