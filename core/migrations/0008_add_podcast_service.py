from django.db import migrations


def add_podcast_service(apps, schema_editor):
    Service = apps.get_model('core', 'Service')
    Service.objects.get_or_create(
        title='Podcast Production & Editing',
        defaults={
            'description': 'Recording support, raw video and audio editing, clips, captions, thumbnails, and publishing for healthcare podcasts and interviews.',
            'sort_order': 10,
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0007_shorten_faq_answers'),
    ]

    operations = [
        migrations.RunPython(add_podcast_service, migrations.RunPython.noop),
    ]
