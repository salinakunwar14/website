from django.shortcuts import render

SERVICES = [
    ("Social Media Management", "Content calendars, page management, audience engagement coordination, and campaign planning for hospitals, laboratories, and clinics."),
    ("Healthcare Content Creation", "Health awareness posts, service explainers, captions, short-video/reel scripts, and educational content with appropriate clinical review."),
    ("Graphic Design & Branding", "Professional posters, brochures, banners, infographics, and consistent visual identity."),
    ("Website Development", "Responsive websites, service pages, contact forms, updates, maintenance, security, backups, and analytics."),
    ("Google & Local Visibility", "Google Business Profile setup and optimization, accurate information, and local search support."),
    ("Digital Campaigns", "Approved awareness and promotional campaigns, with advertising budgets clearly separated."),
    ("Doctor & Institution Profiles", "Structured doctor and healthcare institution profile development."),
    ("Enquiry Tracking", "Organized digital enquiry tracking, lead coordination, and referral to the client's authorized team."),
    ("Analytics & Reporting", "Monthly reporting on reach, engagement, website visits, enquiries, and practical recommendations."),
]

PACKAGES = [
    ("Starter", "For clinics or professionals starting their digital presence.", [
        "Social media setup and basic branding",
        "Monthly content plan (8 posts)",
        "Basic page management",
        "Monthly performance summary",
    ]),
    ("Growth", "For growing healthcare organizations that need consistent visibility.", [
        "Everything in Starter",
        "Content creation with approval workflow",
        "Campaign planning and local visibility support",
        "Enquiry tracking coordination",
        "Detailed monthly report",
    ]),
    ("Complete", "For hospitals and larger teams needing full digital support.", [
        "Everything in Growth",
        "Website support and updates",
        "Graphic design for campaigns and materials",
        "Profile and reputation support",
        "Priority coordination and strategy reviews",
    ]),
]

TEAM_ROLES = [
    ("Business Development", "Client relationships and partnerships."),
    ("Marketing", "Strategy, campaigns, content, and reporting."),
    ("IT & Web", "Websites, security, backups, and analytics."),
    ("Graphic Design", "Visual identity and campaign design."),
    ("Content Creation", "Health copy and video scripts, clinically reviewed."),
]

def home(request):
    return render(request, 'home.html', {
        'team_roles': TEAM_ROLES,
        'services_preview': SERVICES[:3],
        'packages_preview': PACKAGES,
    })


def services(request):
    return render(request, 'services.html', {
        'services': SERVICES,
    })


def packages(request):
    return render(request, 'packages.html', {
        'packages': PACKAGES,
    })