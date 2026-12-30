
from django import forms

from .models import Enquiry, OrganizationType

FIELD_MESSAGES = {
    'org': {
        'required': 'Please enter the name of your hospital, clinic, or organization.',
        'max_length': 'Please keep the organization name under 120 characters.',
    },
    'org_type': {
        'required': 'Please choose your organization type from the list.',
    },
    'name': {
        'required': 'Please enter your name.',
        'max_length': 'Please keep your name under 120 characters.',
    },
    'email': {
        'required': 'Please enter your email address.',
        'invalid': 'That email address is not valid. Check it and try again.',
        'max_length': 'That email address is too long. Please use a shorter one.',
    },
    'phone': {
        'invalid': 'That phone number is not valid. Use digits, spaces, or a plus sign.',
        'max_length': 'That phone number is too long. Please use a shorter one.',
    },
    'service': {
        'max_length': 'Please keep the service name under 160 characters.',
    },
    'message': {
        'required': 'Please write a short message about what you need.',
    },
}


class EnquiryForm(forms.ModelForm):
    # Honeypot: real users never fill this hidden field.
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={'tabindex': '-1', 'autocomplete': 'off', 'class': 'hp-field'}
        ),
        label='Website',
    )

    class Meta:
        model = Enquiry
        fields = ['org', 'org_type', 'name', 'email', 'phone', 'service', 'message']
        labels = {
            'org': 'Organization name',
            'org_type': 'Organization type',
            'name': 'Your name',
            'email': 'Email',
            'phone': 'Phone / WhatsApp',
            'service': 'Service needed',
            'message': 'Message',
        }
        widgets = {
            'org': forms.TextInput(attrs={
                'class': 'field', 'autocomplete': 'organization',
                'placeholder': 'e.g. Pokhara Care Clinic',
            }),
            'org_type': forms.Select(attrs={'class': 'field'}),
            'name': forms.TextInput(attrs={
                'class': 'field', 'autocomplete': 'name',
                'placeholder': 'Full name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'field', 'autocomplete': 'email',
                'placeholder': 'name@example.com',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'field', 'autocomplete': 'tel',
                'placeholder': '+977-98...',
            }),
            'service': forms.TextInput(attrs={
                'class': 'field',
                'placeholder': 'e.g. Social media, website, branding',
            }),
            'message': forms.Textarea(attrs={
                'class': 'field resize-y', 'rows': 4,
                'placeholder': 'Tell us about your goals...',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['org_type'].required = True
        self.fields['org_type'].queryset = OrganizationType.objects.filter(is_active=True)
        for name, messages in FIELD_MESSAGES.items():
            field = self.fields.get(name)
            if field is not None:
                field.error_messages.update(messages)
        if self.is_bound:
            for name in self.errors:
                field = self.fields.get(name)
                if field is not None:
                    field.widget.attrs['aria-invalid'] = 'true'
                    field.widget.attrs['aria-describedby'] = f'id_{name}-error'

    def is_spam(self):
        return bool(self.data.get('website', '').strip())
