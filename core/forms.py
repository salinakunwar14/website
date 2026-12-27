from django import forms

from .models import Enquiry, OrganizationType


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
        if self.is_bound:
            for name in self.errors:
                field = self.fields.get(name)
                if field is not None:
                    field.widget.attrs['aria-invalid'] = 'true'
                    field.widget.attrs['aria-describedby'] = f'id_{name}-error'

    def is_spam(self):
        return bool(self.data.get('website', '').strip())
