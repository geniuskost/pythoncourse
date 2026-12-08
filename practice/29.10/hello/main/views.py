from django.http import HttpResponse


def index(request):
    return HttpResponse("<h1>Hello, World!</h1><p>Мій перший застосунок на Django.</p>")
