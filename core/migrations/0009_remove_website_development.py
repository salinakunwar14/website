from django.db import migrations


def remove_website_development(apps, schema_editor):
    Service = apps.get_model('core', 'Service')
    Service.objects.filter(title='Website Development').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0008_add_podcast_service'),
    ]

    operations = [
        migrations.RunPython(remove_website_development, migrations.RunPython.noop),
    ]
