from django.core.mail import send_mail
from django.conf import settings


def send_booking_confirmation(booking):

    email_body = f"""
Dear {booking.fullname},

Thank you for choosing our service.

Booking Details

Full Name: {booking.fullname}
Email: {booking.email}
Phone: {booking.phone}

Check-in Date: {booking.check_in}
Check-out Date: {booking.check_out}

Number of Rooms: {booking.number_of_rooms}
Adults: {booking.adults}

Total Amount: PKR {booking.total_price}

Thank you for booking with us.

Best Regards,
Booking Team
"""

    send_mail(
        subject="Booking Confirmation",
        message=email_body,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[booking.email],
        fail_silently=False,
    )