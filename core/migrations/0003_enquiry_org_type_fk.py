from django.db import migrations, models
import django.db.models.deletion


ORG_TYPES = [
    'Hospital',
    'Laboratory',
    'Clinic',
    'Healthcare Professional',
    'Other',
]


def seed_org_types_and_map(apps, schema_editor):
    OrganizationType = apps.get_model('core', 'OrganizationType')
    Enquiry = apps.get_model('core', 'Enquiry')

    types = {}
    for index, name in enumerate(ORG_TYPES, start=1):
        types[name], _ = OrganizationType.objects.get_or_create(
            name=name, defaults={'sort_order': index}
        )

    for enquiry in Enquiry.objects.all():
        name = (enquiry.org_type or '').strip() or 'Other'
        org_type, _ = OrganizationType.objects.get_or_create(
            name=name, defaults={'sort_order': len(ORG_TYPES) + 1}
        )
        enquiry.org_type_temp_id = org_type.pk
        enquiry.save(update_fields=['org_type_temp'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_content_models'),
    ]

    operations = [
        migrations.AddField(
            model_name='enquiry',
            name='org_type_temp',
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='enquiries',
                to='core.organizationtype',
                verbose_name='Organization type',
            ),
        ),
        migrations.RunPython(seed_org_types_and_map, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name='enquiry',
            name='org_type',
        ),
        migrations.RenameField(
            model_name='enquiry',
            old_name='org_type_temp',
            new_name='org_type',
        ),
    ]
