from datetime import date
from django.contrib import admin
from django.test import TestCase
from django.urls import reverse
from .models import AttachmentApplication, HostOrganization


class PlacementsTests(TestCase):
    def setUp(self):
        self.org1 = HostOrganization.objects.create(
            organization_name='Safaricom PLC',
            location='Nairobi',
            contact_email='attachments@safaricom.co.ke',
            industry='Telecommunications',
        )
        self.org2 = HostOrganization.objects.create(
            organization_name='Kenya Commercial Bank',
            location='Mombasa',
            contact_email='hr@kcbgroup.com',
            industry='Banking & Finance',
        )

    def test_models_registered_in_admin_with_list_display(self):
        self.assertIn(HostOrganization, admin.site._registry)
        self.assertIn(AttachmentApplication, admin.site._registry)
        org_admin = admin.site._registry[HostOrganization]
        app_admin = admin.site._registry[AttachmentApplication]
        self.assertEqual(
            org_admin.list_display,
            ('organization_name', 'location', 'contact_email', 'industry'),
        )
        self.assertEqual(
            app_admin.list_display,
            ('student_name', 'admission_number', 'course', 'host_organization', 'start_date', 'status'),
        )

    def test_host_organization_list_view(self):
        response = self.client.get(reverse('placements:host_organization_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Safaricom PLC')
        self.assertContains(response, 'Kenya Commercial Bank')
        self.assertContains(
            response,
            reverse('placements:apply_attachment_for_org', args=[self.org1.id]),
        )

    def test_apply_attachment_get_and_post(self):
        url = reverse('placements:apply_attachment_for_org', args=[self.org1.id])
        get_res = self.client.get(url)
        self.assertEqual(get_res.status_code, 200)
        self.assertContains(get_res, 'Safaricom PLC')

        post_res = self.client.post(
            url,
            data={
                'student_name': 'Jane Doe',
                'admission_number': 'BIT/045/2026',
                'course': 'BSc. Information Technology',
                'host_organization': self.org1.id,
                'start_date': '2027-01-15',
            },
            follow=True,
        )
        self.assertEqual(post_res.status_code, 200)
        self.assertContains(post_res, 'Application submitted successfully for Safaricom PLC!')
        self.assertContains(post_res, 'Jane Doe')
        self.assertContains(post_res, 'Pending')

        app = AttachmentApplication.objects.get(admission_number='BIT/045/2026')
        self.assertEqual(app.host_organization, self.org1)
        self.assertEqual(app.start_date, date(2027, 1, 15))
        self.assertEqual(app.status, 'Pending')

    def test_application_status_tracking_filter(self):
        AttachmentApplication.objects.create(
            student_name='John Kamau',
            admission_number='BIT/099/2026',
            course='BSc. Computer Science',
            host_organization=self.org2,
            start_date=date(2027, 2, 1),
            status='Approved',
        )
        res = self.client.get(
            reverse('placements:application_list'),
            {'admission_number': 'BIT/099'},
        )
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'John Kamau')
        self.assertContains(res, 'Approved')
