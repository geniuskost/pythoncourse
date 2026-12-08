from django.shortcuts import render

from .products import PRODUCTS


def catalog(request):
    return render(request, 'catalog/catalog.html', {'products': PRODUCTS})
