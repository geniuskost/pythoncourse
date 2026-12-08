from django.shortcuts import render


def home(request):
    return render(request, 'main/home.html')


def biography(request):
    return render(request, 'main/biography.html', {'section': 'me'})


def facts(request):
    return render(request, 'main/facts.html', {'section': 'me'})


def city_info(request):
    return render(request, 'main/city_info.html', {'section': 'city'})


def city_places(request):
    return render(request, 'main/city_places.html', {'section': 'city'})
