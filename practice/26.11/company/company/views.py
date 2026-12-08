from datetime import date

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import ListView, TemplateView

from .auth import create_user, log_in, log_out
from .entities import NewsItem, Person
from .forms import (ClientForm, DepartmentForm, EmployeeForm, LoginForm, NewsForm, RegisterForm,
                    ServiceForm, ComplaintForm, ProductForm)
from .models import Product, Service

DATA_FORMS = {
    'department': DepartmentForm,
    'employee': EmployeeForm,
    'service': ServiceForm,
    'news': NewsForm,
    'client': ClientForm,
}

NEWS = [
    NewsItem(date(2026, 10, 28), 'Новий офіс в Одесі',
             'Ми переїхали в сучасний простір у центрі міста: більше світла, більше місця для команди.',
             'company/img/news-1.svg', is_hot=True),
    NewsItem(date(2026, 10, 15), 'Запуск оновленого сайту',
             'Новий сайт з розділами про компанію, керівництво та офіси в різних країнах.',
             'company/img/news-2.svg'),
    NewsItem(date(2026, 10, 2), 'Команда зросла до 120 людей',
             'До нас приєдналися нові розробники, дизайнери та аналітики з трьох країн.',
             'company/img/news-3.svg'),
    NewsItem(date(2026, 9, 20), 'Партнерство з європейським ринком',
             'Відкрито представництва у Франції та Австрії для роботи з клієнтами в ЄС.',
             'company/img/news-1.svg'),
]

MANAGEMENT = [
    Person('Олена Коваленко', 'Генеральний директор',
           'Очолює компанію з 2015 року. Відповідає за стратегію та розвиток.', 11, 'o.kovalenko@mycompany.example'),
    Person('Андрій Мельник', 'Технічний директор',
           'Керує розробкою та архітектурою всіх продуктів компанії.', 8, 'a.melnyk@mycompany.example'),
    Person('Ірина Шевченко', 'Фінансовий директор',
           'Відповідає за бюджет, звітність і міжнародні розрахунки.', 4),
    Person('Максим Бондаренко', 'Директор з розвитку',
           'Будує партнерства та відкриває нові ринки.', 1),
]

TIMELINE = [
    ('2010', 'Заснування компанії в Одесі, команда з п’яти людей.'),
    ('2014', 'Перший великий проєкт для міжнародного замовника.'),
    ('2018', 'Команда виросла до 50 співробітників, з’явився другий офіс.'),
    ('2022', 'Запуск власного продукту та перехід на віддалену роботу.'),
    ('2026', 'Представництва у Франції та Австрії, 120 співробітників.'),
]

STATS = [('16', 'років на ринку'), ('120', 'співробітників'), ('3', 'країни'), ('250+', 'проєктів')]


class HomeView(TemplateView):
    template_name = 'company/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page'] = {
            'news': {'title': 'Останні новини', 'items': NEWS[:3], 'total': len(NEWS)},
            'team': {'title': 'Наша команда', 'leader': MANAGEMENT[0], 'people': MANAGEMENT},
        }
        return context


class NewsView(TemplateView):
    template_name = 'company/news.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page'] = {
            'title': 'Новини',
            'news': NEWS,
            'archive': [],
        }
        return context


class ManagementView(TemplateView):
    template_name = 'company/management.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['board'] = {
            'title': 'Керівництво компанії',
            'people': MANAGEMENT,
            'contacts': {'email': 'board@mycompany.example'},
        }
        return context


class AboutView(TemplateView):
    template_name = 'company/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['stats'] = STATS
        return context


class HistoryView(TemplateView):
    template_name = 'company/history.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['timeline'] = TIMELINE
        return context


class ServicesView(ListView):
    template_name = 'company/services.html'
    queryset = Service.objects.order_by('id')
    context_object_name = 'services'
    paginate_by = 25


def data_page(request):
    """Сторінка заповнення таблиць БД через форми."""
    kind = request.POST.get('kind')
    forms = {
        name: form_class(request.POST if name == kind else None, prefix=name)
        for name, form_class in DATA_FORMS.items()
    }
    if request.method == 'POST' and kind in forms and forms[kind].is_valid():
        record = forms[kind].save()
        messages.success(request, f'Запис «{record}» додано!')
        return redirect('data')

    tables = []
    for name, form in forms.items():
        model = form.Meta.model
        tables.append({
            'kind': name,
            'title': model._meta.verbose_name_plural,
            'form': form,
            'count': model.objects.count(),
            'latest': model.objects.order_by('-id')[:3],
        })
    return render(request, 'company/data.html', {'tables': tables})


def register_page(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        data = form.cleaned_data
        create_user(data['username'], data['email'], data['password'])
        log_in(request, data['username'])
        return redirect('home')
    return render(request, 'company/register.html', {'form': form})


def login_page(request):
    form = LoginForm(request.POST or None)
    if form.is_valid():
        log_in(request, form.cleaned_data['username'])
        return redirect('home')
    return render(request, 'company/login.html', {'form': form})


@require_POST
def logout_page(request):
    log_out(request)
    return redirect('login')


def section_redirect(request, section):
    return redirect(section)


def not_found(request, exception=None):
    return render(request, '404.html', status=404)


def complaint_page(request):
    complaint = None
    form = ComplaintForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        # пари "назва поля — значення" для відформатованого виводу
        complaint = [(form.fields[name].label, value) for name, value in form.cleaned_data.items()]
        form = ComplaintForm()
    return render(request, 'company/complaint.html', {'form': form, 'complaint': complaint})


def products_page(request):
    form = ProductForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('products')
    return render(request, 'company/products.html', {'form': form, 'products': Product.objects.all()})
