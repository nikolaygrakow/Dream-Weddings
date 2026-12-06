from django.test import TestCase

from common.forms import ContactForm


class ContactFormTests(TestCase):

    def test_contact_form_with_valid_data(self):
        # Arrange
        form = ContactForm(data={
            'name': 'Test',
            'email': 'test@example.com',
            'message': 'Test message',
        })

        # Act and Assert
        self.assertTrue(form.is_valid())

    def test_contact_form_with_invalid_email(self):
        # Arrange
        form = ContactForm(data={
            'name': 'Test',
            'email': 'invalid-email',
            'message': 'Test message',
        })

        # Act and Assert
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)