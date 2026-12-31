from django.db import migrations


NEW_SERVICES = [
    ('Boosting & Meta Ads', 'Meta and Google paid campaigns, ad setup, targeting, optimization, and reporting. Ad spend is paid directly to the platform.'),
    ('SEO (Search Engine Optimization)', 'Local and national SEO, Google Business Profile optimization, keywords, technical fixes, content, and reporting.'),
    ('Graphic Designing & Social Visuals', 'Social creatives, carousels, banners, ad creatives, and print adaptations.'),
    ('Video Editing (Reels, TikTok, YouTube)', 'Short-form reels, YouTube edits, captions, color correction, and motion graphics.'),
    ('Podcast Editing & Repurposing', 'Audio and video podcast editing, show notes, clips, and publishing support.'),
]


def seed(apps, schema_editor):
    Service = apps.get_model('core', 'Service')
    base = Service.objects.count() + 1
    for index, (title, description) in enumerate(NEW_SERVICES, start=base):
        Service.objects.get_or_create(
            title=title,
            defaults={'description': description, 'sort_order': index},
        )


def unseed(apps, schema_editor):
    Service = apps.get_model('core', 'Service')
    Service.objects.filter(title__in=[s[0] for s in NEW_SERVICES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0011_seed_package_enhancements'),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
