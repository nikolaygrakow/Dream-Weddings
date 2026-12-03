from celery import shared_task
from django.contrib.auth import get_user_model
from accounts.utils import send_password_changed_email


@shared_task
def send_password_changed_email_task(user_id):
    User = get_user_model()
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return

    send_password_changed_email(user)
