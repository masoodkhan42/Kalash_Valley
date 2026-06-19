from django.core.mail import send_mail
from django.conf import settings


def send_contact_email(data):

    subject = "New Contact Form Submission"

    message = f"""
New Contact Form Submission

First Name: {data['firstName']}
Last Name: {data['lastName']}
Email: {data['email']}
Phone: {data['phone']}

Message:
{data['message']}
"""

    send_mail(
        subject=subject,
        message=message,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[data["email"]],
        fail_silently=False,
    )