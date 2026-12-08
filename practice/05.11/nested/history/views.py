from django.shortcuts import render

DATES = [
    ('2010', 'Заснування компанії в Одесі'),
    ('2013', 'Перший офіс і команда з 20 людей'),
    ('2017', 'Відкриття філії в Лондоні'),
    ('2021', 'Відкриття філії в Парижі'),
    ('2025', 'Понад 500 завершених проєктів'),
]

FACTS = [
    'Перший сайт компанії зробили за одні вихідні.',
    'Перший великий клієнт досі співпрацює з нами.',
    'Половина керівників відділів починали стажерами.',
    'Кожного року команда проводить хакатон.',
]


def history(request):
    return render(request, 'history.html', {'title': 'Історія'})


def history_dates(request):
    return render(request, 'history_dates.html', {'title': 'Історія: перелік дат', 'dates': DATES})


def history_facts(request):
    return render(request, 'history_facts.html', {'title': 'Історія: значимі факти', 'facts': FACTS})
