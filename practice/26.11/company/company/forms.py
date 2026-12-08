from django import forms
from django.core.validators import RegexValidator
from django.utils import timezone

from .auth import USERS, check_user
from .models import Client, Department, Employee, News, Product, Service


class RegisterForm(forms.Form):
    username = forms.CharField(label='Логін', min_length=3, max_length=30)
    email = forms.EmailField(label='Email')
    password = forms.CharField(label='Пароль', min_length=6, widget=forms.PasswordInput)
    password_confirm = forms.CharField(label='Підтвердження пароля', widget=forms.PasswordInput)

    def clean_username(self):
        username = self.cleaned_data['username']
        if username in USERS:
            raise forms.ValidationError('Такий логін вже зайнятий.')
        return username

    def clean(self):
        data = super().clean()
        if data.get('password') != data.get('password_confirm'):
            self.add_error('password_confirm', 'Паролі не збігаються.')
        return data


class LoginForm(forms.Form):
    username = forms.CharField(label='Логін')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

    def clean(self):
        data = super().clean()
        if data.get('username') and data.get('password') and not check_user(data['username'], data['password']):
            raise forms.ValidationError('Невірний логін або пароль.')
        return data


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


letters_only = RegexValidator(
    r"^[A-Za-zА-ЩЬЮЯҐЄІЇа-щьюяґєії]+(?:[-'’ʼ ][A-Za-zА-ЩЬЮЯҐЄІЇа-щьюяґєії]+)*$",
    'Поле може містити лише літери.',
)
phone_number = RegexValidator(r'^\+?[\d ()-]{10,18}$', 'Введіть телефон у форматі +380 XX XXX XX XX.')


class ComplaintForm(forms.Form):
    """Скарга на товар або послугу."""

    first_name = forms.CharField(label="Ім'я", max_length=50, validators=[letters_only])
    last_name = forms.CharField(label='Прізвище', max_length=50, validators=[letters_only])
    phone = forms.CharField(label='Контактний телефон', validators=[phone_number])
    email = forms.EmailField(label='Email')
    product_name = forms.CharField(label='Назва товару або послуги', max_length=100)
    purchase_date = forms.DateField(label='Дата придбання', widget=forms.DateInput(attrs={'type': 'date'}))
    problem = forms.CharField(label='Опис проблеми', min_length=10, widget=forms.Textarea(attrs={'rows': 4}))

    def clean_purchase_date(self):
        date = self.cleaned_data['purchase_date']
        if date > timezone.localdate():
            raise forms.ValidationError('Дата придбання не може бути в майбутньому.')
        return date


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'description', 'image']
        widgets = {'description': forms.Textarea(attrs={'rows': 3})}
