from datetime import timedelta
from django.test import TestCase
from django.core.exceptions import ValidationError
from django.utils import timezone

from weddings.validators import validate_past_wedding_date
from weddings.forms import WeddingCreateForm


class RealWeddingValidationTests(TestCase):
    def test_real_wedding_cannot_have_future_date(self):
        # Arrange
        future_date = timezone.localdate() + timedelta(days=1)

        # Act and Assert
        with self.assertRaises(ValidationError):
            validate_past_wedding_date(future_date)


class WeddingFormTests(TestCase):
    def test_wedding_package_requires_image(self):
        # Arrange
        data = {
            'name': 'Test Wedding',
            'price': '1500.00',
            'description': 'Test description',
        }

        # Act
        form = WeddingCreateForm(data=data)

        # Assert
        self.assertFalse(form.is_valid())
        self.assertIn(
            'Please provide an image URL or upload an image!',
            form.non_field_errors()
        )

    def test_wedding_package_with_image_url_is_valid(self):
        # Arrange
        data = {
            'name': 'Test Wedding',
            'price': '1500.00',
            'description': 'Test description',
            'image_url': 'https://example.com/image.jpg',
        }

        # Act
        form = WeddingCreateForm(data=data)

        # Assert
        self.assertTrue(form.is_valid())