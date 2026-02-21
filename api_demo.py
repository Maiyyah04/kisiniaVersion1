"""
Sample API Usage Script
This script demonstrates how to use the Kisinia API endpoints
"""

import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"

# Credentials for testing
credentials = {
    "admin": {"username": "admin", "password": "admin123"},
    "owner": {"username": "owner_a", "password": "owneradmin123"},
    "customer_b": {"username": "customer_b", "password": "customerb123"},
    "customer_c": {"username": "customer_c", "password": "customerc123"},
}


def get_token(username, password):
    """Get JWT token for authentication"""
    url = f"{BASE_URL}/token/"
    data = {"username": username, "password": password}
    response = requests.post(url, json=data)
    if response.status_code == 200:
        return response.json()["access"]
    else:
        print(f"Authentication failed: {response.text}")
        return None


def make_request(method, endpoint, token, data=None, files=None):
    """Make API request with authentication"""
    url = f"{BASE_URL}{endpoint}"
    headers = {"Authorization": f"Bearer {token}"}

    if method == "GET":
        response = requests.get(url, headers=headers)
    elif method == "POST":
        if files:
            response = requests.post(url, headers=headers, data=data, files=files)
        else:
            headers["Content-Type"] = "application/json"
            response = requests.post(url, headers=headers, json=data)
    elif method == "PUT":
        headers["Content-Type"] = "application/json"
        response = requests.put(url, headers=headers, json=data)
    elif method == "DELETE":
        response = requests.delete(url, headers=headers)

    return response


def demo_restaurant_owner_workflow():
    """Demo: Restaurant owner creates restaurant and adds visiinias"""
    print("\n" + "=" * 60)
    print("RESTAURANT OWNER WORKFLOW")
    print("=" * 60)

    # Get token
    owner_creds = credentials["owner"]
    token = get_token(owner_creds["username"], owner_creds["password"])

    if not token:
        return

    # 1. Create a restaurant
    print("\n1. Creating a restaurant...")
    restaurant_data = {
        "name": "Delicious Italian Restaurant",
        "description": "Authentic Italian cuisine",
        "address": "123 Main Street, New York",
        "phone": "+1234567890",
    }
    response = make_request("POST", "/restaurants/", token, restaurant_data)
    if response.status_code == 201:
        restaurant = response.json()
        restaurant_id = restaurant["id"]
        print(f"✓ Restaurant created with ID: {restaurant_id}")
        print(f"  Name: {restaurant['name']}")
    else:
        print(f"✗ Failed to create restaurant: {response.text}")
        return

    # 2. Add visiinias to restaurant
    print("\n2. Adding visiinias (food items) to restaurant...")
    visiinias = [
        {
            "restaurant": restaurant_id,
            "name": "Spaghetti Carbonara",
            "description": "Classic Italian pasta with eggs and bacon",
            "price": "12.99",
            "is_available": True,
        },
        {
            "restaurant": restaurant_id,
            "name": "Margherita Pizza",
            "description": "Traditional pizza with tomato, mozzarella, and basil",
            "price": "10.99",
            "is_available": True,
        },
    ]

    for visinia_data in visiinias:
        response = make_request("POST", "/visiinias/", token, visinia_data)
        if response.status_code == 201:
            visinia = response.json()
            print(f"✓ Added: {visinia['name']} (${visinia['price']})")
        else:
            print(f"✗ Failed to add visinia: {response.text}")


def demo_customer_workflow():
    """Demo: Customer views restaurants and creates booking"""
    print("\n" + "=" * 60)
    print("CUSTOMER WORKFLOW")
    print("=" * 60)

    # Get token for customer B
    customer_creds = credentials["customer_b"]
    token = get_token(customer_creds["username"], customer_creds["password"])

    if not token:
        return

    # 1. View available restaurants
    print("\n1. Viewing available restaurants...")
    response = make_request("GET", "/restaurants/", token)
    if response.status_code == 200:
        restaurants = response.json()
        if restaurants:
            print(f"✓ Found {len(restaurants)} restaurant(s)")
            for restaurant in restaurants:
                print(f"  - {restaurant['name']} ({restaurant['id']})")
                restaurant_id = restaurant["id"]
        else:
            print("✗ No restaurants found")
            return
    else:
        print(f"✗ Failed to fetch restaurants: {response.text}")
        return

    # 2. View visiinias from first restaurant
    print(f"\n2. Viewing visiinias from restaurant {restaurant_id}...")
    response = make_request(
        "GET", f"/visiinias/by_restaurant/?restaurant_id={restaurant_id}", token
    )
    if response.status_code == 200:
        visiinias = response.json()
        if visiinias:
            print(f"✓ Found {len(visiinias)} visinia(s)")
            for visinia in visiinias:
                print(f"  - {visinia['name']}: ${visinia['price']} (ID: {visinia['id']})")
                visinia_id = visinia["id"]
        else:
            print("✗ No visiinias found")
            return
    else:
        print(f"✗ Failed to fetch visiinias: {response.text}")
        return

    # 3. Create a booking
    print(f"\n3. Creating a booking...")
    booking_data = {
        "restaurant_id": restaurant_id,
        "items": [{str(visinia_id): 2}],  # Order 2 of the first visinia
        "notes": "Please no onions",
    }
    response = make_request("POST", "/bookings/", token, booking_data)
    if response.status_code == 201:
        booking = response.json()
        print(f"✓ Booking created with ID: {booking['id']}")
        print(f"  Status: {booking['status']}")
        print(f"  Total Price: ${booking['total_price']}")
        print(f"  Items: {len(booking['items'])} item(s)")
    else:
        print(f"✗ Failed to create booking: {response.text}")


def demo_admin_workflow():
    """Demo: Admin views all users and bookings"""
    print("\n" + "=" * 60)
    print("ADMIN WORKFLOW")
    print("=" * 60)

    # Get token for admin
    admin_creds = credentials["admin"]
    token = get_token(admin_creds["username"], admin_creds["password"])

    if not token:
        return

    # 1. View all users
    print("\n1. Viewing all users...")
    response = make_request("GET", "/users/", token)
    if response.status_code == 200:
        users = response.json()
        print(f"✓ Found {len(users)} user(s)")
        for user in users:
            role = user.get("profile", {}).get("role", "N/A")
            print(f"  - {user['username']} ({role})")
    else:
        print(f"✗ Failed to fetch users: {response.text}")

    # 2. View all bookings
    print("\n2. Viewing all bookings...")
    response = make_request("GET", "/bookings/", token)
    if response.status_code == 200:
        bookings = response.json()
        print(f"✓ Found {len(bookings)} booking(s)")
        for booking in bookings:
            print(
                f"  - Booking #{booking['id']}: {booking['customer']['username']} - {booking['status']}"
            )
    else:
        print(f"✗ Failed to fetch bookings: {response.text}")

    # 3. View all restaurants
    print("\n3. Viewing all restaurants...")
    response = make_request("GET", "/restaurants/", token)
    if response.status_code == 200:
        restaurants = response.json()
        print(f"✓ Found {len(restaurants)} restaurant(s)")
        for restaurant in restaurants:
            print(f"  - {restaurant['name']} (Owner: {restaurant['owner']['username']})")
    else:
        print(f"✗ Failed to fetch restaurants: {response.text}")


if __name__ == "__main__":
    print(
        """
╔════════════════════════════════════════════════════════════╗
║          Kisinia API - Sample Usage Demo                   ║
║                                                            ║
║ Make sure the server is running:                           ║
║ python manage.py runserver                                 ║
╚════════════════════════════════════════════════════════════╝
    """
    )

    try:
        # Run workflows
        demo_restaurant_owner_workflow()
        demo_customer_workflow()
        demo_admin_workflow()

        print("\n" + "=" * 60)
        print("DEMO COMPLETED SUCCESSFULLY!")
        print("=" * 60)

    except requests.exceptions.ConnectionError:
        print(
            "✗ Connection Error: Make sure the Django server is running on http://127.0.0.1:8000"
        )
    except Exception as e:
        print(f"✗ Error occurred: {str(e)}")
