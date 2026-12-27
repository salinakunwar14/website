from django.db import migrations


OLD_TO_NEW = {
    'Saha Sansar is a Pokhara-based creative communications agency for healthcare. We help hospitals, labs, clinics, and healthcare professionals share clear, trustworthy information online.': 'Pokhara-based healthcare communications agency. We help hospitals, labs, clinics, and doctors share clear, trustworthy information online.',
    'No. We\u2019re not a medical provider. We don\u2019t offer diagnosis, treatment, or emergency services\u2014we handle marketing and communication for healthcare teams.': 'No. We are not a medical provider. We handle marketing and communication for healthcare teams.',
    'Hospitals, diagnostic laboratories, clinics, and individual healthcare professionals who want a clear, professional presence online.': 'Hospitals, labs, clinics, and healthcare professionals building a professional online presence.',
    'Carefully. Clinical claims and health-education content are reviewed by a qualified healthcare professional, and everything is shared only after your approval.': 'Clinical claims are reviewed by a qualified professional. Nothing goes live without your approval.',
    'Book a free call or get in touch below. We\u2019ll learn about your goals, suggest a clear next step, and agree on scope before any work begins.': 'Book a free call or contact us. We learn your goals and agree on scope before work starts.',
    'Pricing depends on scope, channels, and deliverables. We share a clear written quote before work starts. Advertising budgets are handled separately and transparently.': 'Depends on scope, channels, and deliverables. Clear written quote before work. Ad budgets handled separately.',
}


def shorten_faq_answers(apps, schema_editor):
    Faq = apps.get_model('core', 'Faq')
    for faq in Faq.objects.all():
        new = OLD_TO_NEW.get(faq.answer)
        if new is not None:
            faq.answer = new
            faq.save(update_fields=['answer'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0006_shorten_process_steps'),
    ]

    operations = [
        migrations.RunPython(shorten_faq_answers, migrations.RunPython.noop),
    ]
