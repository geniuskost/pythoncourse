from django.shortcuts import render

from .forms import ContactForm


def contact(request):
    sent = None
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            sent = form.cleaned_data
            print(sent)
            form = ContactForm()
    else:
        form = ContactForm()

    return render(request, 'app/contact.html', {'form': form, 'sent': sent})
