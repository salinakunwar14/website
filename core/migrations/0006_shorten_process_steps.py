from django.db import migrations


OLD_TO_NEW = {
    'We learn about your goals, services, and the community you serve.': 'We learn your goals, services, and community.',
    'We review your current digital presence and identify practical gaps.': 'We review your digital presence and gaps.',
    'We plan, create, get your approval, and publish responsibly.': 'We plan, create, and publish with your approval.',
    'We track results monthly and refine what matters most.': 'We track results and refine what matters.',
}


def shorten_process_steps(apps, schema_editor):
    ProcessStep = apps.get_model('core', 'ProcessStep')
    for step in ProcessStep.objects.all():
        new = OLD_TO_NEW.get(step.description)
        if new is not None:
            step.description = new
            step.save(update_fields=['description'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_seed_content'),
    ]

    operations = [
        migrations.RunPython(shorten_process_steps, migrations.RunPython.noop),
    ]
