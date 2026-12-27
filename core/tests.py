from django.contrib.admin.sites import site
from django.test import TestCase
from django.urls import reverse

from .models import (
    Enquiry, Faq, OrganizationType, Package, PackageItem, ProcessStep,
    Service, TeamRole,
)


class PageTests(TestCase):
    def test_pages_return_200(self):
        for name in ('home', 'services', 'packages'):
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_each_page_has_a_unique_title_and_one_h1(self):
        titles = set()
        for name in ('home', 'services', 'packages'):
            body = self.client.get(reverse(name)).content.decode()
            titles.add(body.split('<title>', 1)[1].split('</title>', 1)[0])
            self.assertEqual(body.count('<h1'), 1, name)
        self.assertEqual(len(titles), 3)

    def test_pages_have_og_tags_skip_link_and_no_cdn_tailwind(self):
        body = self.client.get(reverse('home')).content.decode()
        self.assertIn('property="og:title"', body)
        self.assertIn('property="og:image"', body)
        self.assertIn('Skip to content', body)
        self.assertNotIn('cdn.tailwindcss.com', body)

    def test_contact_form_has_csrf_and_named_fields(self):
        body = self.client.get(reverse('home')).content.decode()
        self.assertIn('csrfmiddlewaretoken', body)
        for field in ('org', 'org_type', 'name', 'email', 'phone', 'service', 'message'):
            self.assertIn(f'name="{field}"', body)


class EnquiryFormTests(TestCase):
    def setUp(self):
        self.org_type = OrganizationType.objects.get(name='Clinic')
        self.valid_data = {
            'org': 'Pokhara Care Clinic',
            'org_type': self.org_type.pk,
            'name': 'Test Person',
            'email': 'test@example.com',
            'phone': '+977-9800000000',
            'service': 'Website',
            'message': 'We need a new website.',
            'website': '',
        }

    def post(self, **overrides):
        data = dict(self.valid_data)
        data.update(overrides)
        return self.client.post(reverse('home'), data)

    def test_valid_submission_saves_enquiry_and_redirects(self):
        response = self.post()
        self.assertRedirects(response, reverse('home') + '?sent=1#contact')
        self.assertEqual(Enquiry.objects.count(), 1)
        enquiry = Enquiry.objects.get()
        self.assertEqual(enquiry.org, 'Pokhara Care Clinic')
        self.assertEqual(enquiry.email, 'test@example.com')
        self.assertEqual(enquiry.org_type, self.org_type)
        self.assertFalse(enquiry.handled)

    def test_success_message_is_shown_after_redirect(self):
        response = self.client.get(reverse('home') + '?sent=1')
        self.assertContains(response, 'Your message has been received')

    def test_invalid_submission_shows_errors_and_keeps_input(self):
        response = self.post(name='', email='not-an-email')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)
        self.assertContains(response, 'Some details need your attention')
        self.assertContains(response, 'Please enter your name.')
        self.assertContains(response, 'That email address is not valid. Check it and try again.')
        self.assertContains(response, 'value="Pokhara Care Clinic"')
        self.assertContains(response, 'aria-invalid="true"')

    def test_honeypot_drops_spam_silently(self):
        response = self.post(website='http://spam.example')
        self.assertRedirects(response, reverse('home') + '?sent=1#contact')
        self.assertEqual(Enquiry.objects.count(), 0)

    def test_honeypot_field_is_hidden_from_people(self):
        body = self.client.get(reverse('home')).content.decode()
        self.assertIn('hp-field', body)

    def test_enquiry_is_registered_in_admin(self):
        self.assertIn(Enquiry, site._registry)


class AdminRegistrationTests(TestCase):
    def test_all_content_models_are_registered_in_admin(self):
        for model in (Enquiry, OrganizationType, Service, Package, PackageItem,
                      TeamRole, ProcessStep, Faq):
            with self.subTest(model=model.__name__):
                self.assertIn(model, site._registry)

    def test_admin_list_and_add_pages_load_for_every_model(self):
        from django.contrib.auth.models import User

        User.objects.create_superuser('admin', 'admin@example.com', 'test-pass-123')
        self.client.login(username='admin', password='test-pass-123')
        for model in (Enquiry, OrganizationType, Service, Package, PackageItem,
                      TeamRole, ProcessStep, Faq):
            name = model._meta.model_name
            for suffix in ('', 'add/'):
                with self.subTest(model=model.__name__, page=suffix or 'list'):
                    url = reverse(f'admin:core_{name}_changelist' if not suffix else f'admin:core_{name}_add')
                    self.assertEqual(self.client.get(url).status_code, 200)
