from unittest.mock import patch

from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.contrib.auth.models import Permission
from django.core.exceptions import ValidationError
from datetime import timedelta

from django.utils import timezone
from model_bakery import baker

from inquiries.models import WeddingInquiry
from inquiries.tasks import send_inquiry_status_email
from inquiries.validators import validate_wedding_date
from weddings.models import Wedding

User = get_user_model()

class InquiryPermissionTests(TestCase):
    def test_regular_user_cannot_access_management(self):
        # Arrange
        user = User.objects.create_user(
            email='test@example.com',
            first_name='Test',
            last_name='test',
            password='Password123!',
        )
        self.client.force_login(user)

        # Act
        response = self.client.get(
            reverse('inquiries:management')
        )

        # Assert
        self.assertEqual(response.status_code, 403)

    def test_user_with_permission_can_access_management(self):
        # Arrange
        user = User.objects.create_user(
            email='test@example.com',
            first_name='Test',
            last_name='test',
            password='Password123!',
        )
        permission = Permission.objects.get(
            content_type__app_label='inquiries',
            codename='view_weddinginquiry',
        )
        user.user_permissions.add(permission)
        self.client.force_login(user)

        # Act
        response = self.client.get(
            reverse('inquiries:management')
        )

        # Assert
        self.assertEqual(response.status_code, 200)


class InquiryValidationTests(TestCase):
    def test_wedding_date_cannot_be_in_the_past(self):
        # Arrange
        past_date = timezone.localdate() - timedelta(days=1)

        # Act and Assert
        with self.assertRaises(ValidationError):
            validate_wedding_date(past_date)


class InquiryCreationTests(TestCase):
    def test_successful_inquiry_creation(self):
        # Arrange
        user = baker.make(User)
        wedding = baker.make(Wedding, price=1500)

        self.client.force_login(user)
        data = {
            'bride_name': 'test bride',
            'groom_name': 'test groom',
            'wedding_date': timezone.localdate() + timedelta(days=30),
            'location': 'test location',
            'guest_count': 100,
        }

        # Act
        response = self.client.post(
            reverse('inquiries:create-inquiry', kwargs={'pk': wedding.pk}),
            data=data,
        )

        # Assert
        self.assertRedirects(
            response,
            reverse('weddings:details', kwargs={'pk': wedding.pk})
        )
        self.assertTrue(
            WeddingInquiry.objects.filter(
                user=user,
                wedding=wedding,
                status=WeddingInquiry.StatusChoices.PENDING
            ).exists()
        )


class InquiryManagementTests(TestCase):

    @patch('inquiries.views.send_inquiry_status_email.delay_on_commit')
    def test_successful_inquiry_approval(self, mock_email):
        # Arrange
        manager = baker.make(User)

        permission = Permission.objects.get(
            content_type__app_label='inquiries',
            codename='change_weddinginquiry'
        )
        manager.user_permissions.add(permission)
        inquiry = baker.make(WeddingInquiry, status=WeddingInquiry.StatusChoices.PENDING)

        self.client.force_login(manager)

        # Act
        response = self.client.post(
            reverse('inquiries:update-status', kwargs={'pk': inquiry.pk}),
            data={'status': 'approved'},
        )

        inquiry.refresh_from_db()

        # Assert
        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            inquiry.status,
            WeddingInquiry.StatusChoices.APPROVED
        )

    @patch('inquiries.views.send_inquiry_status_email.delay_on_commit')
    def test_processed_inquiry_cannot_change_status(self, mock_email):
        # Arrange
        manager = baker.make(User)

        permission = Permission.objects.get(
            content_type__app_label='inquiries',
            codename='change_weddinginquiry'
        )
        manager.user_permissions.add(permission)
        inquiry = baker.make(WeddingInquiry,status=WeddingInquiry.StatusChoices.APPROVED)

        self.client.force_login(manager)

        # Act
        self.client.post(
            reverse('inquiries:update-status', kwargs={'pk': inquiry.pk}),
            data={'status': 'rejected'}
        )

        inquiry.refresh_from_db()

        # Assert
        self.assertEqual(inquiry.status, WeddingInquiry.StatusChoices.APPROVED)
        mock_email.assert_not_called()

    @patch('inquiries.views.send_inquiry_status_email.delay_on_commit')
    def test_regular_user_cannot_update_inquiry_status(self, mock_email):
        # Arrange
        user = baker.make(User)
        inquiry = baker.make(WeddingInquiry, status=WeddingInquiry.StatusChoices.PENDING)

        self.client.force_login(user)

        # Act
        response = self.client.post(
            reverse('inquiries:update-status', kwargs={'pk': inquiry.pk}),
            data={'status': 'approved'}
        )

        inquiry.refresh_from_db()

        # Assert
        self.assertEqual(response.status_code, 403)
        self.assertEqual(inquiry.status, WeddingInquiry.StatusChoices.PENDING)
        mock_email.assert_not_called()


class InquiryTaskTests(TestCase):
    @patch('inquiries.tasks.send_mail')
    def test_inquiry_status_email_task(self, mock_email):
        # Arrange
        inquiry = baker.make(WeddingInquiry, status=WeddingInquiry.StatusChoices.APPROVED)

        # Act
        send_inquiry_status_email(inquiry.pk)

        # Assert
        mock_email.assert_called_once()
