import os
import django

# Set settings module before anything else
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'resort_system.settings')
django.setup()

from django.test import RequestFactory
from django.contrib.auth.models import User
from datetime import date, timedelta
from resort_system.core.views import create_reservation_admin
from resort_system.core.models import Room, Resort, Reservation

def verify_admin_creation():
    # Setup
    user = User.objects.filter(is_staff=True).first()
    if not user:
        user = User.objects.create_superuser('admin_test', 'admin@test.com', 'pass123')
    
    room = Room.objects.first()
    if not room:
        print("No room found. Please run load_sample_data first.")
        return

    factory = RequestFactory()
    
    # Simulate POST request
    data = {
        'guest_name': 'Test Guest Admin',
        'guest_email': 'testadmin@guest.com',
        'guest_phone': '123456789',
        'room': room.id,
        'check_in': date.today().strftime('%Y-%m-%d'),
        'check_out': (date.today() + timedelta(days=2)).strftime('%Y-%m-%d'),
        'num_guests': 3,
        'status': 'pending'
    }
    
    request = factory.post('/admin/create_reservation/', data)
    request.user = user
    
    print("Attempting to create reservation via admin view...")
    try:
        response = create_reservation_admin(request)
        if response.status_code == 302:
            print("Successfully created reservation (Redirected).")
            # Verify in DB
            res = Reservation.objects.filter(guest__email='testadmin@guest.com').latest('created_at')
            print(f"Verified Reservation ID: {res.id}, Guests: {res.number_of_guests}")
            if res.number_of_guests == 3:
                print("SUCCESS: 'number_of_guests' correctly populated from 'num_guests' POST data.")
            else:
                print(f"FAILURE: 'number_of_guests' is {res.number_of_guests}, expected 3.")
        else:
            print(f"Failed to create reservation. Status: {response.status_code}")
    except Exception as e:
        print(f"Error during verification: {e}")

if __name__ == "__main__":
    verify_admin_creation()
