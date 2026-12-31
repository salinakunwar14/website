from django.db import models


class OrganizationType(models.Model):
    name = models.CharField('Organization type', max_length=80, unique=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'name']
        verbose_name = 'organization type'
        verbose_name_plural = 'organization types'

    def __str__(self):
        return self.name


class Service(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.title


class Package(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.TextField()
    note = models.CharField(
        max_length=120, blank=True, default='The balanced choice',
        help_text='Hand-written note shown on the featured column. Leave empty to hide it.',
    )
    badge = models.CharField(
        max_length=60, blank=True, default='',
        help_text='Short badge shown on the column, e.g. "Most popular". Leave empty to hide.',
    )
    price = models.CharField(
        max_length=60, blank=True, default='',
        help_text='Display price, e.g. "NPR 15,000". Leave empty to show "Pricing coming soon".',
    )
    price_period = models.CharField(
        max_length=60, blank=True, default='per month',
        help_text='Billing period shown next to the price, e.g. "per month".',
    )
    price_note = models.CharField(
        max_length=120, default='Pricing coming soon',
    )
    featured = models.BooleanField(
        default=False,
        help_text='Featured packages get the highlighted column style.',
    )
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.name


class PackageItem(models.Model):
    package = models.ForeignKey(
        Package, on_delete=models.CASCADE, related_name='items'
    )
    text = models.CharField(max_length=200)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.text


class PackageComparison(models.Model):
    feature = models.CharField(max_length=120)
    starter_included = models.BooleanField(default=False)
    growth_included = models.BooleanField(default=False)
    complete_included = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'id']
        verbose_name = 'package comparison row'
        verbose_name_plural = 'package comparison rows'

    def __str__(self):
        return self.feature


class TeamRole(models.Model):
    title = models.CharField(max_length=80)
    description = models.TextField()
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'id']
        verbose_name = 'team role'
        verbose_name_plural = 'team roles'

    def __str__(self):
        return self.title


class ProcessStep(models.Model):
    title = models.CharField(max_length=80)
    description = models.TextField()
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'id']
        verbose_name = 'process step'
        verbose_name_plural = 'process steps'

    def __str__(self):
        return self.title


class Faq(models.Model):
    question = models.CharField(max_length=200)
    answer = models.TextField()
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'id']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'

    def __str__(self):
        return self.question


class Enquiry(models.Model):
    org = models.CharField('Organization name', max_length=120)
    org_type = models.ForeignKey(
        OrganizationType, on_delete=models.SET_NULL, null=True,
        verbose_name='Organization type', related_name='enquiries',
    )
    name = models.CharField('Your name', max_length=120)
    email = models.EmailField('Email')
    phone = models.CharField('Phone / WhatsApp', max_length=40, blank=True)
    service = models.CharField('Service needed', max_length=160, blank=True)
    message = models.TextField('Message')
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'enquiries'

    def __str__(self):
        return f'{self.org} - {self.name} ({self.created_at:%Y-%m-%d})'
