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
    (
        'Podcast Production & Editing',
        'Recording support, raw video and audio editing, clips, captions, thumbnails, and publishing for healthcare podcasts and interviews.',
    ),
    (
        'Boosting & Meta Ads',
        'Meta and Google paid campaigns, ad setup, targeting, optimization, and reporting. Ad spend is paid directly to the platform.',
    ),
    (
        'SEO (Search Engine Optimization)',
        'Local and national SEO, Google Business Profile optimization, keywords, technical fixes, content, and reporting.',
    ),
    (
        'Graphic Designing & Social Visuals',
        'Social creatives, carousels, banners, ad creatives, and print adaptations.',
    ),
    (
        'Video Editing (Reels, TikTok, YouTube)',
        'Short-form reels, YouTube edits, captions, color correction, and motion graphics.',
    ),
    (
        'Podcast Editing & Repurposing',
        'Audio and video podcast editing, show notes, clips, and publishing support.',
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
    ('Listen', 'We learn your goals, services, and community.'),
    ('Assess', 'We review your digital presence and gaps.'),
    ('Create & approve', 'We plan, create, and publish with your approval.'),
    ('Measure & improve', 'We track results and refine what matters.'),
]

FAQS = [
    (
        'What is Saha Sansar?',
        'Pokhara-based healthcare communications agency. We help hospitals, labs, clinics, and doctors share clear, trustworthy information online.',
    ),
    (
        'Are you a hospital or a clinic?',
        'No. We are not a medical provider. We handle marketing and communication for healthcare teams.',
    ),
    (
        'Who do you work with?',
        'Hospitals, labs, clinics, and healthcare professionals building a professional online presence.',
    ),
    (
        'How do you handle medical information?',
        'Clinical claims are reviewed by a qualified professional. Nothing goes live without your approval.',
    ),
    (
        'How do we get started?',
        'Book a free call or contact us. We learn your goals and agree on scope before work starts.',
    ),
    (
        'How much does it cost?',
        'Depends on scope, channels, and deliverables. Clear written quote before work. Ad budgets handled separately.',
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
