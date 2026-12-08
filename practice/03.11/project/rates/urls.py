from django.urls import path

from .views import CurrencyAsyncTemplateView

urlpatterns = [
    path('', CurrencyAsyncTemplateView.as_view(), name='rates'),
]
