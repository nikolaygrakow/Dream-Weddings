from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail


@shared_task
def send_contact_email(name, email, message):
    send_mail(
        subject=f"New Contact Inquiry",
        message=f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.CONTACT_EMAIL],
        fail_silently=False,
    )