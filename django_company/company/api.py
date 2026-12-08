import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from .forms import ClientForm
from .models import Department, Service


@require_GET
def departments(request):
    data = list(Department.objects.order_by('id').values('id', 'name', 'description', 'floor', 'phone'))
    return JsonResponse(data, safe=False)


@require_GET
def services(request):
    data = list(Service.objects.filter(is_active=True).order_by('id')
                .values('id', 'title', 'description', 'price', 'duration_days'))
    return JsonResponse(data, safe=False)


# React-клієнт працює на іншому порту і не має CSRF-токена
@csrf_exempt
@require_POST
def create_client(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Некоректний JSON'}, status=400)
    form = ClientForm(payload)
    if not form.is_valid():
        return JsonResponse({'errors': form.errors}, status=400)
    client = form.save()
    return JsonResponse({'id': client.id, 'name': client.name}, status=201)
