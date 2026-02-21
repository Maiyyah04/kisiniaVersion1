from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, Restaurant, Visinia, Booking, BookingItem


class UserSerializer(serializers.ModelSerializer):
    profile = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'profile']
        read_only_fields = ['id']

    def get_profile(self, obj):
        try:
            profile = obj.profile
            return UserProfileSerializer(profile).data
        except:
            return None


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'role', 'phone', 'avatar', 'created_at', 'updated_at']


class RestaurantSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    owner_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Restaurant
        fields = ['id', 'owner', 'owner_id', 'name', 'description', 'address', 'phone', 'logo', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class VisioniaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Visinia
        fields = ['id', 'restaurant', 'name', 'description', 'price', 'image', 'is_available', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class BookingItemSerializer(serializers.ModelSerializer):
    visinia_name = serializers.CharField(source='visinia.name', read_only=True)

    class Meta:
        model = BookingItem
        fields = ['id', 'visinia', 'visinia_name', 'quantity', 'price']


class BookingSerializer(serializers.ModelSerializer):
    customer = UserSerializer(read_only=True)
    restaurant = RestaurantSerializer(read_only=True)
    items = BookingItemSerializer(many=True, read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'customer', 'restaurant', 'items', 'status', 'total_price', 'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'customer', 'created_at', 'updated_at']


class BookingCreateSerializer(serializers.Serializer):
    restaurant_id = serializers.IntegerField()
    items = serializers.ListField(
        child=serializers.DictField(child=serializers.IntegerField()),
        help_text='List of {visinia_id: quantity}'
    )
    notes = serializers.CharField(required=False, allow_blank=True)
