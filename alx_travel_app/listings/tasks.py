from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import Payment, Booking

@shared_task
def send_payment_confirmation_email(payment_id):
    """
    Celery task to send payment confirmation email asynchronously.
    """
    try:
        payment = Payment.objects.get(id=payment_id)
        subject = "Booking Payment Confirmation"
        message = f"""
        Dear {payment.booking.guest_name},

        Your booking payment has been confirmed successfully!

        Booking Details:
        - Booking ID: {payment.booking.id}
        - Listing: {payment.booking.listing.title}
        - Location: {payment.booking.listing.location}
        - Check-in: {payment.booking.start_date}
        - Check-out: {payment.booking.end_date}
        - Amount Paid: ${payment.amount}
        - Transaction Reference: {payment.chapa_tx_ref}

        Thank you for choosing our travel services!

        Best regards,
        The Travel App Team
        """
        recipient_list = [payment.booking.guest_email]
        
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipient_list,
            fail_silently=False,
        )
        return f"Email sent successfully to {payment.booking.guest_email}"
    except Payment.DoesNotExist:
        return f"Payment with ID {payment_id} not found"
    except Exception as e:
        return f"Failed to send email: {str(e)}"


@shared_task
def send_booking_confirmation_email(booking_id):
    """
    Celery task to send booking confirmation email when a booking is created.
    """
    try:
        booking = Booking.objects.get(id=booking_id)
        subject = "Booking Confirmation - Travel App"
        message = f"""
        Dear {booking.guest_name},

        Your booking has been confirmed!

        Booking Details:
        - Booking ID: {booking.id}
        - Listing: {booking.listing.title}
        - Location: {booking.listing.location}
        - Check-in: {booking.start_date}
        - Check-out: {booking.end_date}
        - Total Price: ${booking.listing.price}

        We will send you payment instructions shortly.

        Thank you for choosing our travel services!

        Best regards,
        The Travel App Team
        """
        recipient_list = [booking.guest_email]
        
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipient_list,
            fail_silently=False,
        )
        return f"Booking confirmation email sent successfully to {booking.guest_email}"
    except Booking.DoesNotExist:
        return f"Booking with ID {booking_id} not found"
    except Exception as e:
        return f"Failed to send booking confirmation email: {str(e)}"
