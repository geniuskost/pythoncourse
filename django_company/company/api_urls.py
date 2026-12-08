"""Ендпоінти API: іменники у множині, версія в адресі (/api/v1/...)."""
from rest_framework.routers import DefaultRouter

from . import api

router = DefaultRouter()
router.register('departments', api.DepartmentViewSet)
router.register('employees', api.EmployeeViewSet)
router.register('services', api.ServiceViewSet)
router.register('clients', api.ClientViewSet)
router.register('news', api.NewsViewSet)

urlpatterns = router.urls
