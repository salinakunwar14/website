from django.db import migrations


PRICES = {
    'Starter': ('NPR 8,000', 'per month'),
    'Growth': ('NPR 15,000', 'per month'),
    'Complete': ('NPR 28,000', 'per month'),
}

BADGES = {
    'Growth': 'Most popular',
}

COMPARISON_ROWS = [
    ('Social media setup and branding', True, True, True),
    ('Monthly content plan', True, True, True),
    ('Basic page management', True, True, True),
    ('Monthly performance summary', True, True, True),
    ('Content creation with approval workflow', False, True, True),
    ('Campaign planning and local visibility', False, True, True),
    ('Enquiry tracking coordination', False, True, True),
    ('Detailed monthly report', False, True, True),
    ('Website support and updates', False, False, True),
    ('Graphic design for campaigns and materials', False, False, True),
    ('Profile and reputation support', False, False, True),
    ('Priority coordination and strategy reviews', False, False, True),
]


def seed(apps, schema_editor):
    Package = apps.get_model('core', 'Package')
    PackageComparison = apps.get_model('core', 'PackageComparison')

    for name, (price, period) in PRICES.items():
        Package.objects.filter(name=name).update(
            price=price, price_period=period, badge=BADGES.get(name, ''),
        )

    if not PackageComparison.objects.exists():
        for index, (feature, starter, growth, complete) in enumerate(COMPARISON_ROWS, start=1):
            PackageComparison.objects.create(
                feature=feature,
                starter_included=starter,
                growth_included=growth,
                complete_included=complete,
                sort_order=index,
            )


def unseed(apps, schema_editor):
    Package = apps.get_model('core', 'Package')
    PackageComparison = apps.get_model('core', 'PackageComparison')
    Package.objects.filter(name__in=PRICES.keys()).update(price='', price_period='per month', badge='')
    PackageComparison.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0010_packagecomparison_package_badge_package_price_and_more'),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
