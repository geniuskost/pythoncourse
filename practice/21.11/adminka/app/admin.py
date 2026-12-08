from django.contrib import admin

from .models import Author, Book


class BookInline(admin.TabularInline):
    model = Book
    extra = 0


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'birth_year', 'rating')
    search_fields = ('name',)
    inlines = [BookInline]


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'pages', 'stock')
    list_filter = ('author',)
    search_fields = ('title',)


admin.site.site_header = 'Книгарня: адміністрування'
admin.site.index_title = 'Керування даними'
