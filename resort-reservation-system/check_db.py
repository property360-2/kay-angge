import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'resort_system.settings')
django.setup()

from resort_system.core.models import Resort, Room, RoomType, Amenity

print(f"Resorts: {Resort.objects.count()}")
print(f"Rooms: {Room.objects.count()}")
print(f"RoomTypes: {RoomType.objects.count()}")
print(f"Amenities: {Amenity.objects.count()}")
