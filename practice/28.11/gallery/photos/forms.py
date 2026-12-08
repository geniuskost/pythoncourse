from django import forms

MAX_FILES = 10


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleImageField(forms.ImageField):
    """ImageField, що приймає одразу кілька файлів і перевіряє кожен."""

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('widget', MultipleFileInput(attrs={'accept': 'image/*'}))
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        files = data if isinstance(data, (list, tuple)) else [data]
        if len(files) > MAX_FILES:
            raise forms.ValidationError(f'Можна завантажити не більше {MAX_FILES} фото за раз.')
        return [super(MultipleImageField, self).clean(item, initial) for item in files]


class UploadForm(forms.Form):
    images = MultipleImageField(label=f'Фото (до {MAX_FILES} за раз)')
