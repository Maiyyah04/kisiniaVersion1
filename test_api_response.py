import os
import sys
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kisinia_project.settings')
sys.path.insert(0, r'c:\Users\user\Desktop\kisinia_backend')

import django
django.setup()

from django.contrib.auth.models import User
from core.serializers import RestaurantSerializer, VisioniaSerializer
from core.models import Restaurant, Visinia
import json

# Get restaurants
restaurants = Restaurant.objects.filter(is_active=True)[:1]
serializer = RestaurantSerializer(restaurants, many=True)
data = serializer.data
print("Restaurant API Response:")
print(json.dumps(data, indent=2))

print("\n\n")

# Get visiinias
visiinias = Visinia.objects.filter(is_available=True)[:1]
serializer = VisioniaSerializer(visiinias, many=True)
data = serializer.data
print("Visinia API Response:")
print(json.dumps(data, indent=2))
