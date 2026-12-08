from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        label="Ваше ім'я",
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Олександр'}),
    )
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={'placeholder': 'name@example.com'}))
    subject = forms.CharField(label='Тема', max_length=150)
    message = forms.CharField(
        label='Повідомлення',
        widget=forms.Textarea(attrs={'rows': 5, 'placeholder': 'Напишіть ваше повідомлення...'}),
    )
    # додаткове поле — чекбокс
    subscribe = forms.BooleanField(label='Хочу отримувати новини на email', required=False)

    def clean_message(self):
        message = self.cleaned_data.get('message')
        if len(message) < 20:
            raise forms.ValidationError('Повідомлення повинно містити хоча б 20 символів.')
        return message
