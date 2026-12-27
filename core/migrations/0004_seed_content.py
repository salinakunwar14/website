from django.db import migrations


SERVICES = [
    (
        'Social Media Management',
        'Content calendars, page management, audience engagement coordination, and campaign planning for hospitals, laboratories, and clinics.',
    ),
    (
        'Healthcare Content Creation',
        'Health awareness posts, service explainers, captions, short-video/reel scripts, and educational content with appropriate clinical review.',
    ),
    (
        'Graphic Design & Branding',
        'Professional posters, brochures, banners, infographics, and consistent visual identity.',
    ),
    (
        'Website Development',
        'Responsive websites, service pages, contact forms, updates, maintenance, security, backups, and analytics.',
    ),
    (
        'Google & Local Visibility',
        'Google Business Profile setup and optimization, accurate information, and local search support.',
    ),
    (
        'Digital Campaigns',
        'Approved awareness and promotional campaigns, with advertising budgets clearly separated.',
    ),
    (
        'Doctor & Institution Profiles',
        'Structured doctor and healthcare institution profile development.',
    ),
    (
        'Enquiry Tracking',
        'Organized digital enquiry tracking, lead coordination, and referral to the client\'s authorized team.',
    ),
    (
        'Analytics & Reporting',
        'Monthly reporting on reach, engagement, website visits, enquiries, and practical recommendations.',
    ),
]

PACKAGES = [
    (
        'Starter',
        'For clinics or professionals starting their digital presence.',
        'The balanced choice',
        False,
        [
            'Social media setup and basic branding',
            'Monthly content plan (8 posts)',
            'Basic page management',
            'Monthly performance summary',
        ],
    ),
    (
        'Growth',
        'For growing healthcare organizations that need consistent visibility.',
        'The balanced choice',
        True,
        [
            'Everything in Starter',
            'Content creation with approval workflow',
            'Campaign planning and local visibility support',
            'Enquiry tracking coordination',
            'Detailed monthly report',
        ],
    ),
    (
        'Complete',
        'For hospitals and larger teams needing full digital support.',
        'The balanced choice',
        False,
        [
            'Everything in Growth',
            'Website support and updates',
            'Graphic design for campaigns and materials',
            'Profile and reputation support',
            'Priority coordination and strategy reviews',
        ],
    ),
]

TEAM_ROLES = [
    ('Business Development', 'Client relationships and partnerships.'),
    ('Marketing', 'Strategy, campaigns, content, and reporting.'),
    ('IT & Web', 'Websites, security, backups, and analytics.'),
    ('Graphic Design', 'Visual identity and campaign design.'),
    ('Content Creation', 'Health copy and video scripts, clinically reviewed.'),
]

PROCESS_STEPS = [
    ('Listen', 'We learn about your goals, services, and the community you serve.'),
    ('Assess', 'We review your current digital presence and identify practical gaps.'),
    ('Create & approve', 'We plan, create, get your approval, and publish responsibly.'),
    ('Measure & improve', 'We track results monthly and refine what matters most.'),
]

FAQS = [
    (
        'What is Saha Sansar?',
        'Saha Sansar is a Pokhara-based creative communications agency for healthcare. We help hospitals, labs, clinics, and healthcare professionals share clear, trustworthy information online.',
    ),
    (
        'Are you a hospital or a clinic?',
        'No. We\u2019re not a medical provider. We don\u2019t offer diagnosis, treatment, or emergency services\u2014we handle marketing and communication for healthcare teams.',
    ),
    (
        'Who do you work with?',
        'Hospitals, diagnostic laboratories, clinics, and individual healthcare professionals who want a clear, professional presence online.',
    ),
    (
        'How do you handle medical information?',
        'Carefully. Clinical claims and health-education content are reviewed by a qualified healthcare professional, and everything is shared only after your approval.',
    ),
    (
        'How do we get started?',
        'Book a free call or get in touch below. We\u2019ll learn about your goals, suggest a clear next step, and agree on scope before any work begins.',
    ),
    (
        'How much does it cost?',
        'Pricing depends on scope, channels, and deliverables. We share a clear written quote before work starts. Advertising budgets are handled separately and transparently.',
    ),
]


def seed_content(apps, schema_editor):
    Service = apps.get_model('core', 'Service')
    Package = apps.get_model('core', 'Package')
    PackageItem = apps.get_model('core', 'PackageItem')
    TeamRole = apps.get_model('core', 'TeamRole')
    ProcessStep = apps.get_model('core', 'ProcessStep')
    Faq = apps.get_model('core', 'Faq')

    for index, (title, description) in enumerate(SERVICES, start=1):
        Service.objects.get_or_create(
            title=title,
            defaults={'description': description, 'sort_order': index},
        )

    for index, (name, description, note, featured, items) in enumerate(PACKAGES, start=1):
        package, created = Package.objects.get_or_create(
            name=name,
            defaults={
                'description': description,
                'note': note,
                'featured': featured,
                'sort_order': index,
            },
        )
        if created:
            for item_index, text in enumerate(items, start=1):
                PackageItem.objects.create(
                    package=package, text=text, sort_order=item_index
                )

    for index, (title, description) in enumerate(TEAM_ROLES, start=1):
        TeamRole.objects.get_or_create(
            title=title,
            defaults={'description': description, 'sort_order': index},
        )

    for index, (title, description) in enumerate(PROCESS_STEPS, start=1):
        ProcessStep.objects.get_or_create(
            title=title,
            defaults={'description': description, 'sort_order': index},
        )

    for index, (question, answer) in enumerate(FAQS, start=1):
        Faq.objects.get_or_create(
            question=question,
            defaults={'answer': answer, 'sort_order': index},
        )


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_enquiry_org_type_fk'),
    ]

    operations = [
        migrations.RunPython(seed_content, migrations.RunPython.noop),
    ]
