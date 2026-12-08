from django import forms

from .models import Client, Department, Employee, News, Service


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description', 'floor', 'phone']
        widgets = {'description': forms.Textarea(attrs={'rows': 2})}


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['full_name', 'position', 'department', 'email', 'hired_at']
        widgets = {'hired_at': forms.DateInput(attrs={'type': 'date'})}


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'description', 'price', 'duration_days', 'is_active']
        widgets = {'description': forms.Textarea(attrs={'rows': 2})}


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'text', 'published_at', 'is_hot']
        widgets = {'text': forms.Textarea(attrs={'rows': 2}),
                   'published_at': forms.DateInput(attrs={'type': 'date'})}


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone', 'message']
        widgets = {'message': forms.Textarea(attrs={'rows': 2})}
