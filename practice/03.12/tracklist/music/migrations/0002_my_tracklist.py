from django.db import migrations

TRACKS = [
    ('Обійми', 'Океан Ельзи', 2013, 227),
    ('Stefania', 'Kalush Orchestra', 2022, 176),
    ('Шум', 'Go_A', 2021, 173),
    ('Bohemian Rhapsody', 'Queen', 1975, 355),
    ('Numb', 'Linkin Park', 2003, 187),
    ('Blinding Lights', 'The Weeknd', 2019, 200),
]


def add_tracks(apps, schema_editor):
    Track = apps.get_model('music', 'Track')
    Track.objects.bulk_create(
        Track(title=title, artist=artist, year=year, duration=duration)
        for title, artist, year, duration in TRACKS
    )


def remove_tracks(apps, schema_editor):
    apps.get_model('music', 'Track').objects.filter(title__in=[track[0] for track in TRACKS]).delete()


class Migration(migrations.Migration):
    dependencies = [('music', '0001_initial')]
    operations = [migrations.RunPython(add_tracks, remove_tracks)]
