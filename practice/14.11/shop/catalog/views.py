from django.shortcuts import render

from .products import PRODUCTS


def catalog(request):
    # ?empty=1 — перевірити вигляд з порожнім списком
    products = [] if request.GET.get('empty') else PRODUCTS
    return render(request, 'catalog/catalog.html', {'products': products})
