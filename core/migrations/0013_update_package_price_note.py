from django.db import migrations


def update(apps, schema_editor):
    Package = apps.get_model('core', 'Package')
    Package.objects.filter(is_active=True).update(price_note='Starting price')


def revert(apps, schema_editor):
    Package = apps.get_model('core', 'Package')
    Package.objects.filter(is_active=True).update(price_note='Pricing coming soon')


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0012_add_pricing_services'),
    ]

    operations = [
        migrations.RunPython(update, revert),
    ]
