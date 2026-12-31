from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import EnquiryForm
from .models import Faq, Package, PackageComparison, ProcessStep, Service, TeamRole


def home(request):
    sent = request.GET.get('sent') == '1'
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            if not form.is_spam():
                form.save()
            return redirect(reverse('home') + '?sent=1#contact')
    else:
        form = EnquiryForm()
    return render(request, 'home.html', {
        'team_roles': TeamRole.objects.filter(is_active=True),
        'process_steps': ProcessStep.objects.filter(is_active=True),
        'faqs': Faq.objects.filter(is_active=True),
        'form': form,
        'sent': sent,
    })


def services(request):
    return render(request, 'services.html', {
        'services': Service.objects.filter(is_active=True),
    })


def packages(request):
    return render(request, 'packages.html', {
        'packages': Package.objects.filter(is_active=True).prefetch_related('items'),
        'comparison_rows': PackageComparison.objects.filter(is_active=True),
    })
