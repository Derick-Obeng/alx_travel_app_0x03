#!/usr/bin/env python
"""
Test script to verify Celery and email functionality.
Run this after setting up the environment to test background tasks.
"""

import os
import sys
import django
from django.conf import settings

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alx_travel_app.settings')
django.setup()

from alx_travel_app.listings.models import Listing, Booking
from alx_travel_app.listings.tasks import send_booking_confirmation_email

def test_celery_tasks():
    """Test Celery tasks"""
    print("Testing Celery background tasks...")
    
    # Create a test listing if it doesn't exist
    listing, created = Listing.objects.get_or_create(
        title="Test Travel Package",
        defaults={
            'description': "A test travel package for Celery testing",
            'location': "Test Location",
            'price': 99.99
        }
    )
    
    if created:
        print(f"Created test listing: {listing.title}")
    else:
        print(f"Using existing listing: {listing.title}")
    
    # Create a test booking
    booking = Booking.objects.create(
        listing=listing,
        guest_name="Test User",
        guest_email="test@example.com",
        start_date="2024-01-15",
        end_date="2024-01-20"
    )
    
    print(f"Created test booking: {booking.id}")
    
    # Trigger the email task
    try:
        result = send_booking_confirmation_email.delay(booking.id)
        print(f"Email task triggered successfully. Task ID: {result.id}")
        print("Check your Celery worker logs to see the email being processed.")
        print("If using console email backend, the email content will appear in the Django server logs.")
    except Exception as e:
        print(f"Error triggering email task: {e}")
    
    print("\nTest completed!")

if __name__ == "__main__":
    test_celery_tasks()
