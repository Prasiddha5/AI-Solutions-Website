from django.test import TestCase
from .models import Contact
from django.urls import reverse
from unittest.mock import patch
from rest_framework.test import APITestCase
from rest_framework import status


class ContactModelTest(TestCase):

    def test_contact_creation(self):
        contact = Contact.objects.create(
            name="John Doe",
            email="john@example.com",
            phone_number="1234567890",
            company_name="Test Company",
            country="Australia",
            job_title="Backend Developer",
            job_details="Looking for a Django developer."
        )

        self.assertEqual(contact.name, "John Doe")
        self.assertEqual(contact.email, "john@example.com")
        self.assertEqual(contact.company_name, "Test Company")

    def test_contact_string_representation(self):
        contact = Contact.objects.create(
            name="John Doe",
            email="john@example.com",
            phone_number="1234567890",
            company_name="Test Company",
            country="Australia",
            job_title="Backend Developer",
            job_details="Looking for a Django developer."
        )

        self.assertEqual(str(contact), "John Doe")

from .forms import ContactForm


class ContactFormTest(TestCase):

    def test_valid_contact_form(self):
        form_data = {
            "name": "John Doe",
            "email": "john@example.com",
            "phone_number": "1234567890",
            "company_name": "Test Company",
            "country": "Australia",
            "job_title": "Backend Developer",
            "job_details": "Looking for a Django developer.",
        }

        form = ContactForm(data=form_data)

        self.assertTrue(form.is_valid())

    def test_invalid_email(self):
        form_data = {
            "name": "John Doe",
            "email": "not-an-email",
            "phone_number": "1234567890",
            "company_name": "Test Company",
            "country": "Australia",
            "job_title": "Backend Developer",
            "job_details": "Looking for a Django developer.",
        }

        form = ContactForm(data=form_data)

        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_missing_required_field(self):
        form_data = {
            "name": "",
            "email": "john@example.com",
            "phone_number": "1234567890",
            "company_name": "Test Company",
            "country": "Australia",
            "job_title": "Backend Developer",
            "job_details": "Looking for a Django developer.",
        }

        form = ContactForm(data=form_data)

        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)

class ContactViewTest(TestCase):

    @patch("ai_solution.views.send_mail")
    def test_contact_form_submission(self, mock_send_mail):
        form_data = {
            "name": "John Doe",
            "email": "john@example.com",
            "phone_number": "1234567890",
            "company_name": "Test Company",
            "country": "Australia",
            "job_title": "Backend Developer",
            "job_details": "Looking for a Django developer.",
        }

        response = self.client.post(
            reverse("contact_form"),
            data=form_data
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Contact.objects.count(), 1)
        self.assertEqual(Contact.objects.first().name, "John Doe")
        self.assertEqual(mock_send_mail.call_count, 2)

class ContactAPITest(APITestCase):

    def setUp(self):
        self.contact = Contact.objects.create(
            name="John Doe",
            email="john@example.com",
            phone_number="1234567890",
            company_name="Test Company",
            country="Australia",
            job_title="Backend Developer",
            job_details="Looking for a Django developer."
        )

    def test_get_all_contacts(self):
        response = self.client.get(
            reverse("contact_api")
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "John Doe")

    def test_create_contact(self):
        data = {
            "name": "Jane Smith",
            "email": "jane@example.com",
            "phone_number": "9876543210",
            "company_name": "Another Company",
            "country": "Nepal",
            "job_title": "Software Engineer",
            "job_details": "Looking for a developer."
        }

        response = self.client.post(
            reverse("contact_api"),
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            Contact.objects.count(),
            2
        )

    def test_get_single_contact(self):
        response = self.client.get(
            reverse(
                "contact_detail_api",
                kwargs={"pk": self.contact.pk}
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data["name"],
            "John Doe"
        )

    def test_get_nonexistent_contact(self):
        response = self.client.get(
            reverse(
                "contact_detail_api",
                kwargs={"pk": 9999}
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )
        