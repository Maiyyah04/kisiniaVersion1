# 📚 SWAGGER API DOCUMENTATION

## Overview

Swagger/OpenAPI documentation has been integrated into your Kisinia backend using `drf-yasg`. This provides interactive API documentation that you can use to explore and test all endpoints directly from your browser.

---

## 🌐 Access Documentation

### **Swagger UI** (Interactive)
```
http://127.0.0.1:8000/swagger/
```
- Clean, interactive interface
- Try out endpoints directly
- Real-time API responses
- Best for testing and exploration

### **ReDoc** (Alternative View)
```
http://127.0.0.1:8000/redoc/
```
- Clean, organized documentation
- Better for reading/reference
- Easier on the eyes for long sessions
- Perfect for documentation

### **OpenAPI Schema** (JSON)
```
http://127.0.0.1:8000/api/schema/
```
- Raw OpenAPI 3.0 specification in JSON format
- For integration with other tools
- Machine-readable format

---

## 🚀 Quick Start

1. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

2. **Open in your browser:**
   ```
   http://127.0.0.1:8000/swagger/
   ```

3. **You're ready!** Explore all endpoints, test them, and see real responses.

---

## 🔐 Authentication in Swagger

### To Authenticate:

1. Click the **"Authorize"** button at the top right of Swagger UI
2. Enter your credentials to get a JWT token:
   ```
   Username: admin
   Password: admin123
   ```
3. Or use the `/api/token/` endpoint to get a token manually:
   - Method: POST
   - Endpoint: `/api/token/`
   - Body:
     ```json
     {
       "username": "admin",
       "password": "admin123"
     }
     ```
4. Copy the `access` token from the response
5. Click Authorize and paste: `Bearer YOUR_TOKEN_HERE`

---

## 📋 Testing Workflows in Swagger

### Workflow 1: Login as Restaurant Owner

1. **Get Token:**
   - Endpoint: `POST /api/token/`
   - Body:
     ```json
     {
       "username": "owner_a",
       "password": "owneradmin123"
     }
     ```
   - Copy the `access` token

2. **Authorize** with the token

3. **Create a Restaurant:**
   - Endpoint: `POST /api/restaurants/`
   - Body:
     ```json
     {
       "name": "My Awesome Restaurant",
       "description": "Best food in town",
       "address": "123 Main Street",
       "phone": "+1234567890"
     }
     ```

4. **Get Restaurant ID** from response

5. **Add a Food Item:**
   - Endpoint: `POST /api/visiinias/`
   - Parameters:
     - `restaurant`: (your restaurant ID)
     - `name`: "Spaghetti"
     - `description`: "Delicious pasta"
     - `price`: "12.99"
     - `image`: (upload image file)

### Workflow 2: Login as Customer and Book

1. **Get Token:**
   - Endpoint: `POST /api/token/`
   - Body:
     ```json
     {
       "username": "customer_b",
       "password": "customerb123"
     }
     ```

2. **Authorize** with the token

3. **Browse Restaurants:**
   - Endpoint: `GET /api/restaurants/`
   - View all available restaurants

4. **Create a Booking:**
   - Endpoint: `POST /api/bookings/`
   - Body:
     ```json
     {
       "restaurant_id": 1,
       "items": [
         {"1": 2},
         {"2": 1}
       ],
       "notes": "No onions please"
     }
     ```

5. **View Your Bookings:**
   - Endpoint: `GET /api/bookings/my_bookings/`

---

## 🔍 Exploring Endpoints

### Key Endpoints to Test:

**Users**
- `GET /api/users/` - List all users
- `GET /api/users/me/` - Get current user
- `GET /api/profiles/` - List user profiles

**Restaurants**
- `GET /api/restaurants/` - List all restaurants
- `POST /api/restaurants/` - Create restaurant (Owner only)
- `GET /api/restaurants/{id}/` - Get restaurant details
- `PUT /api/restaurants/{id}/` - Update restaurant

**Visiinias**
- `GET /api/visiinias/` - List available food items
- `POST /api/visiinias/` - Add new food item (Owner only)
- `GET /api/visiinias/{id}/` - Get food item details
- `GET /api/visiinias/by_restaurant/?restaurant_id=1` - Filter by restaurant

**Bookings**
- `GET /api/bookings/` - List bookings
- `POST /api/bookings/` - Create booking (Customer only)
- `GET /api/bookings/{id}/` - Get booking details
- `POST /api/bookings/{id}/confirm/` - Confirm booking (Owner only)
- `POST /api/bookings/{id}/complete/` - Complete booking (Owner only)
- `POST /api/bookings/{id}/cancel/` - Cancel booking

---

## 💡 Tips for Using Swagger

### ✅ DO:
- ✓ Use "Try it out" to test endpoints
- ✓ Copy response bodies for reference
- ✓ Test different authentication scenarios
- ✓ Try error cases to see error messages
- ✓ Use filters and pagination parameters
- ✓ Note endpoint requirements (required fields, etc.)

### ❌ DON'T:
- ✗ Don't expose sensitive tokens in production
- ✗ Don't leave Swagger exposed without authentication (production)
- ✗ Don't make production requests through Swagger UI
- ✗ Don't commit API tokens to version control

---

## 🔒 Security in Production

### Important: Disable Swagger in Production

In production, you should **disable** public access to Swagger UI:

**In `settings.py` for production:**
```python
if not DEBUG:
    # Disable Swagger in production
    INSTALLED_APPS = [app for app in INSTALLED_APPS if app != 'drf_yasg']
```

Or restrict access by IP:

```python
from django.conf import settings

schema_view = get_schema_view(
    openapi.Info(...),
    public=settings.DEBUG,  # Only public in development
    permission_classes=(permissions.IsAuthenticated,),  # Require auth in production
)
```

---

## 📊 Schema Information

The Swagger/OpenAPI schema is configured with:

```python
Info:
  Title: Kisinia API
  Version: v1
  Description: Restaurant & Food Ordering System API Documentation
  Contact: support@kisinia.com
  License: BSD License
```

---

## 🛠️ Customizing Swagger

### To add more information to the schema:

Edit the `schema_view` configuration in [kisinia_project/urls.py](kisinia_project/urls.py):

```python
schema_view = get_schema_view(
    openapi.Info(
        title="Kisinia API",
        default_version='v1',
        description="Your custom description",
        terms_of_service="https://yoursite.com/terms/",
        contact=openapi.Contact(
            name="Your Name",
            email="your@email.com",
            url="https://yoursite.com"
        ),
        license=openapi.License(name="Your License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)
```

---

## 🎯 Default Users for Testing

| Role | Username | Password |
|------|----------|----------|
| Admin | `admin` | `admin123` |
| Restaurant Owner | `owner_a` | `owneradmin123` |
| Customer | `customer_b` | `customerb123` |
| Customer | `customer_c` | `customerc123` |

---

## 📚 Additional Resources

- **drf-yasg Documentation**: https://drf-yasg.readthedocs.io/
- **OpenAPI Specification**: https://spec.openapis.org/oas/v3.0.3
- **Swagger Editor**: https://editor.swagger.io/

---

## ✨ Features Included

✅ Interactive API documentation
✅ Try-it-out functionality for all endpoints
✅ Authentication support
✅ Request/response examples
✅ Parameter validation
✅ ReDoc alternative view
✅ JSON schema export
✅ Dark mode support (in ReDoc)

---

## 🚀 Next Steps

1. **Start the server:**
   ```bash
   python manage.py runserver
   ```

2. **Visit Swagger UI:**
   ```
   http://127.0.0.1:8000/swagger/
   ```

3. **Start testing!** Authenticate with any test user and explore the API.

4. **For production:** Remember to disable or restrict Swagger access.

---

**Happy API exploring! 🎉**
