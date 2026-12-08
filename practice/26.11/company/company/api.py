from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Client, Department, Employee, News, Service
from .serializers import (ClientSerializer, DepartmentSerializer, EmployeeSerializer, NewsSerializer,
                          ServiceSerializer)


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.order_by('id')
    serializer_class = DepartmentSerializer

    @action(detail=True)
    def employees(self, request, pk=None):
        """Співробітники одного відділу: /api/v1/departments/<id>/employees/"""
        employees = self.get_object().employees.order_by('id')
        return Response(EmployeeSerializer(employees, many=True).data)


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.select_related('department').order_by('id')
    serializer_class = EmployeeSerializer


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.order_by('id')
    serializer_class = ServiceSerializer


class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.order_by('-created_at')
    serializer_class = ClientSerializer


class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.order_by('-published_at')
    serializer_class = NewsSerializer
