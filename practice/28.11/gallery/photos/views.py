from django.shortcuts import redirect, render

from .forms import UploadForm
from .models import Photo


def gallery(request):
    form = UploadForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        for image in form.cleaned_data['images']:
            # час uploaded_at у базі в UTC, у шаблоні показується за TIME_ZONE (Europe/Kyiv)
            Photo.objects.create(image=image, name=image.name)
        return redirect('gallery')

    return render(request, 'photos/gallery.html', {'form': form, 'photos': Photo.objects.all()})
