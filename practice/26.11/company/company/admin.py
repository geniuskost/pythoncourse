from django.contrib import admin
from django.utils.html import format_html

from .models import Client, Department, Employee, News, Service

admin.site.site_header = 'Моя компанія — адмінка'
admin.site.site_title = 'Моя компанія'
admin.site.index_title = 'Керування даними'


def thumbnail(file):
    if not file:
        return '—'
    return format_html('<img src="{}" style="height:48px;border-radius:6px">', file.url)


class EmployeeInline(admin.TabularInline):
    model = Employee
    fields = ['full_name', 'position', 'email', 'hired_at']
    extra = 0


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'floor', 'phone', 'employee_count']
    list_filter = ['floor']
    search_fields = ['name', 'description']
    inlines = [EmployeeInline]

    @admin.display(description='Співробітників')
    def employee_count(self, department):
        return department.employees.count()


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['photo_preview', 'full_name', 'position', 'department', 'email', 'hired_at']
    list_display_links = ['photo_preview', 'full_name']
    list_filter = ['department']
    list_select_related = ['department']
    search_fields = ['full_name', 'position', 'email']
    readonly_fields = ['photo_preview']
    fieldsets = [
        (None, {'fields': ['full_name', 'email']}),
        ('Робота', {'fields': ['position', 'department', 'hired_at']}),
        ('Фото', {'fields': ['photo', 'photo_preview']}),
    ]

    @admin.display(description='Фото')
    def photo_preview(self, employee):
        return thumbnail(employee.photo)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['image_preview', 'title', 'price', 'duration_days', 'is_active']
    list_display_links = ['image_preview', 'title']
    list_editable = ['price', 'is_active']
    list_filter = ['is_active']
    search_fields = ['title', 'description']
    list_per_page = 25
    ordering = ['id']
    actions = ['activate', 'deactivate']

    @admin.display(description='Зображення')
    def image_preview(self, service):
        return thumbnail(service.image)

    @admin.action(description='Зробити доступними')
    def activate(self, request, queryset):
        self.message_user(request, f'Увімкнено послуг: {queryset.update(is_active=True)}')

    @admin.action(description='Зробити недоступними')
    def deactivate(self, request, queryset):
        self.message_user(request, f'Вимкнено послуг: {queryset.update(is_active=False)}')


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['image_preview', 'title', 'published_at', 'is_hot']
    list_display_links = ['image_preview', 'title']
    list_editable = ['is_hot']
    list_filter = ['is_hot', 'published_at']
    search_fields = ['title', 'text']
    date_hierarchy = 'published_at'
    ordering = ['-published_at']

    @admin.display(description='Зображення')
    def image_preview(self, news):
        return thumbnail(news.image)


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'email', 'phone']
    readonly_fields = ['created_at']
