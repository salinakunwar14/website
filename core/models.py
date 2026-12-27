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
        help_text='Hand-written note shown on the card. Leave empty to hide the card as a featured one.',
    )
    price_note = models.CharField(
        max_length=120, default='Pricing coming soon',
    )
    featured = models.BooleanField(
        default=False,
        help_text='Featured packages get the dark card style.',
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
