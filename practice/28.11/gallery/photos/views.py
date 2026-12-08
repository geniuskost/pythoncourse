from django.conf import settings
from django.core.files.storage import default_storage
from django.shortcuts import redirect, render

from .forms import UploadForm


def gallery(request):
    form = UploadForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        for image in form.cleaned_data['images']:
            default_storage.save(f'gallery/{image.name}', image)
        return redirect('gallery')

    names = default_storage.listdir('gallery')[1] if default_storage.exists('gallery') else []
    photos = [{'name': name, 'url': f'{settings.MEDIA_URL}gallery/{name}'} for name in sorted(names)]
    return render(request, 'photos/gallery.html', {'form': form, 'photos': photos})
