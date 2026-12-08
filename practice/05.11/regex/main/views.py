from django.shortcuts import render


def home(request):
    return render(request, 'main/home.html')


def alex(request):
    return render(request, 'main/alex.html', {'path': request.path})
