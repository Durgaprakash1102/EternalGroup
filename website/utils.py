
import logging

from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings

logger = logging.getLogger(__name__)


def notify_superusers(subject, message):
    """
    Send an email notification to all active superusers.
    """

    User = get_user_model()

    recipients = list(
        User.objects.filter(
            is_superuser=True,
            is_active=True,
        )
        .exclude(email="")
        .values_list("email", flat=True)
        .distinct()
    )

    if not recipients:
        logger.warning("No active superusers with email addresses found.")
        return False

    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipients,
            fail_silently=False,
        )
        return True

    except Exception:
        logger.exception("Failed to send superuser email notification.")
        return False
