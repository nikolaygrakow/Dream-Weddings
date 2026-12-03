from celery import shared_task
from django.core.mail import send_mail

from inquiries.models import WeddingInquiry


@shared_task
def send_inquiry_status_email(inquiry_id):
    try:
        inquiry = WeddingInquiry.objects.get(id=inquiry_id)
    except WeddingInquiry.DoesNotExist:
        return

    if inquiry.status == WeddingInquiry.StatusChoices.APPROVED:
        subject = "Your wedding inquiry has been approved!"
        message = (f"Dear {inquiry.user.first_name},\n"
                   f"We are delighted to inform you that your wedding inquiry for {inquiry.wedding.name} "
                   f"has been approved!\n"
                   f"Our team will be in touch to discuss the next steps.\n\n"
                   f"Best Regards,\n"
                   f"The Dream Weddings Team")
    elif inquiry.status == WeddingInquiry.StatusChoices.REJECTED:
        subject = "Update on your wedding inquiry"
        message = (f"Dear {inquiry.user.first_name},\n"
                   f"Unfortunately, we are unable to approve your wedding inquiry for {inquiry.wedding.name}"
                   f" at this time.\n"
                   f"Thank you for considering Dream Weddings.\n\n"
                   f"Best Regards,\n"
                   f"The Dream Weddings Team")
    else:
        return

    send_mail(subject, message, None, [inquiry.user.email])
