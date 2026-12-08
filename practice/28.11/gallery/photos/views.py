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

    query = request.GET.get('q', '').strip()
    photos = Photo.objects.all()
    if query:
        # casefold на стороні Python: SQLite не вміє порівнювати кирилицю без урахування регістру
        photos = [photo for photo in photos if query.casefold() in photo.name.casefold()]

    return render(request, 'photos/gallery.html', {'form': form, 'photos': photos, 'query': query})
