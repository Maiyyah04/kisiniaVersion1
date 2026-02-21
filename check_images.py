import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kisinia_project.settings')
import django
django.setup()

from core.models import Restaurant, Visinia
from core.serializers import RestaurantSerializer, VisioniaSerializer

print('=== RESTAURANTS WITH IMAGES ===')
restaurants = Restaurant.objects.filter(is_active=True)
ser = RestaurantSerializer(restaurants, many=True)
for r in ser.data:
    print(f'ID: {r["id"]}, Name: {r["name"]}, Logo: {r["logo"]}')

print('\n=== VISIINIAS WITH IMAGES ===')
visiinias = Visinia.objects.filter(is_available=True)
ser = VisioniaSerializer(visiinias, many=True)
for v in ser.data:
    print(f'ID: {v["id"]}, Name: {v["name"]}, Image: {v["image"]}')
