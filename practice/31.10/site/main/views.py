from django.shortcuts import render
from django.utils import timezone


def first(request):
    return render(request, 'main/first.html')


def second(request):
    return render(request, 'main/second.html')


def third(request):
    return render(request, 'main/third.html')


def clock(request):
    return render(request, 'main/clock.html')


def today(request):
    return render(request, 'main/today.html', {'today': timezone.localdate()})
