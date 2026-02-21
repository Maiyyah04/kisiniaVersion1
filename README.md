# Kisinia - Restaurant & Food Ordering System

A Django REST API backend for a restaurant management and food ordering platform.

## Features

- **User Roles**: Admin, Restaurant Owner, Customer
- **Restaurant Management**: Restaurant owners can register restaurants
- **Menu Management**: Add visiinias (food items) with images, prices, and information
- **Booking System**: Customers can view and book visiinias
- **Admin Dashboard**: Complete management of all entities
- **Interactive API Documentation**: Built-in Swagger/OpenAPI UI
- **Production Ready**: JWT authentication, role-based access control, comprehensive tests

## Quick Links

- **Interactive API Docs (Swagger)**: http://127.0.0.1:8000/swagger/
- **Alternative Docs (ReDoc)**: http://127.0.0.1:8000/redoc/
- **OpenAPI Schema**: http://127.0.0.1:8000/api/schema/
- **Django Admin**: http://127.0.0.1:8000/admin/

---

## Architecture

The application is built as a single **`core`** app with the following structure:

- **Models**: UserProfile, Restaurant, Visinia, Booking, BookingItem
- **Views**: RESTful API endpoints for all models
- **Serializers**: Data validation and transformation
- **Permissions**: Role-based access control

## Project Structure

```
kisinia_backend/
├── core/                          # Main application
│   ├── migrations/               # Database migrations
│   ├── management/commands/      # Custom management commands
│   │   └── seed_users.py        # Initialize default users
│   ├── models.py                # Database models
│   ├── views.py                 # API views/viewsets
│   ├── serializers.py           # DRF serializers
│   ├── urls.py                  # API routing
│   ├── admin.py                 # Django admin configuration
│   ├── apps.py                  # App configuration
│   ├── permissions.py           # Custom permissions
│   └── tests.py                 # Unit tests
├── kisinia_project/              # Project settings
│   ├── settings.py              # Django settings
│   ├── urls.py                  # Main URL routing
│   └── wsgi.py                  # WSGI configuration
├── manage.py                     # Django management
└── db.sqlite3                    # SQLite database
```

## Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirement.txt
pip install Pillow djangorestframework-simplejwt
```

### 2. Apply Migrations

```bash
python manage.py migrate
```

### 3. Seed Default Users

```bash
python manage.py seed_users
```

**Default Credentials**:
- **Admin**: `admin` / `admin123`
- **Restaurant Owner A**: `owner_a` / `owneradmin123`
- **Customer B**: `customer_b` / `customerb123`
- **Customer C**: `customer_c` / `customerc123`

### 4. Run Development Server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

---

## 📚 API Documentation

### Interactive Documentation

Visit these URLs after starting the server:

- **Swagger UI** (Recommended): http://127.0.0.1:8000/swagger/
  - Interactive interface to test endpoints
  - Built-in authorization
  - Real-time responses

- **ReDoc**: http://127.0.0.1:8000/redoc/
  - Alternative documentation view
  - Better for reading
  - Clean organization

### API Endpoints

#### Authentication
- `POST /api/token/` - Obtain JWT token
- `POST /api/token/refresh/` - Refresh token

#### Users
- `GET /api/users/` - List all users
- `GET /api/users/{id}/` - Get user details
- `GET /api/users/me/` - Get current user info

#### User Profiles
- `GET /api/profiles/` - List profiles
- `GET /api/profiles/{id}/` - Get profile details
- `PUT /api/profiles/{id}/` - Update profile

#### Restaurants
- `GET /api/restaurants/` - List restaurants
- `POST /api/restaurants/` - Create restaurant (Restaurant Owner only)
- `GET /api/restaurants/{id}/` - Get restaurant details
- `PUT /api/restaurants/{id}/` - Update restaurant
- `DELETE /api/restaurants/{id}/` - Delete restaurant
- `GET /api/restaurants/my_restaurants/` - Get owner's restaurants

#### Visiinias (Food Items)
- `GET /api/visiinias/` - List available visiinias
- `POST /api/visiinias/` - Create visinia (Restaurant Owner only)
- `GET /api/visiinias/{id}/` - Get visinia details
- `PUT /api/visiinias/{id}/` - Update visinia
- `DELETE /api/visiinias/{id}/` - Delete visinia
- `GET /api/visiinias/by_restaurant/?restaurant_id=1` - Get restaurant's visiinias

#### Bookings (Orders)
- `GET /api/bookings/` - List bookings
- `POST /api/bookings/` - Create booking (Customer)
- `GET /api/bookings/{id}/` - Get booking details
- `POST /api/bookings/{id}/confirm/` - Confirm booking (Restaurant Owner)
- `POST /api/bookings/{id}/complete/` - Complete booking (Restaurant Owner)
- `POST /api/bookings/{id}/cancel/` - Cancel booking
- `GET /api/bookings/my_bookings/` - Get customer's bookings

---

## Usage Examples

### 1. Register a Restaurant (as Restaurant Owner)

**Using Swagger UI:**
1. Visit http://127.0.0.1:8000/swagger/
2. Click "Authorize" and login with `owner_a` / `owneradmin123`
3. Find `POST /api/restaurants/`
4. Click "Try it out"
5. Fill in the details and execute

**Using curl:**
```bash
curl -X POST http://127.0.0.1:8000/api/restaurants/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Italian Corner",
    "description": "Authentic Italian cuisine",
    "address": "123 Main St, City",
    "phone": "+1234567890"
  }'
```

### 2. Add Visinia to Restaurant (as Restaurant Owner)

**Using curl:**
```bash
curl -X POST http://127.0.0.1:8000/api/visiinias/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: multipart/form-data" \
  -F "restaurant=1" \
  -F "name=Spaghetti Carbonara" \
  -F "description=Classic Italian pasta dish" \
  -F "price=12.99" \
  -F "image=@/path/to/image.jpg"
```

### 3. Browse Visiinias (as Customer)

**Using Swagger UI:**
1. Login as `customer_b`
2. Find `GET /api/visiinias/`
3. Click "Try it out" and execute

### 4. Create a Booking (as Customer)

**Using curl:**
```bash
curl -X POST http://127.0.0.1:8000/api/bookings/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "restaurant_id": 1,
    "items": [
      {"1": 2},
      {"2": 1}
    ],
    "notes": "Please no onions"
  }'
```

### 5. Confirm Booking (as Restaurant Owner)

**Using curl:**
```bash
curl -X POST http://127.0.0.1:8000/api/bookings/1/confirm/ \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## Database Models

### UserProfile
- `user`: OneToOne with Django User
- `role`: ADMIN, RESTAURANT_OWNER, or CUSTOMER
- `phone`: Contact phone
- `avatar`: Profile picture (optional)

### Restaurant
- `owner`: Foreign key to User (Restaurant Owner)
- `name`: Restaurant name
- `description`: Restaurant description
- `address`: Location
- `phone`: Contact phone
- `logo`: Restaurant logo (optional)
- `is_active`: Activation status

### Visinia
- `restaurant`: Foreign key to Restaurant
- `name`: Dish name
- `description`: Dish description
- `price`: Menu item price
- `image`: Dish image
- `is_available`: Availability status

### Booking
- `customer`: Foreign key to User
- `restaurant`: Foreign key to Restaurant
- `visiinias`: Many-to-Many through BookingItem
- `status`: PENDING, CONFIRMED, COMPLETED, CANCELLED
- `total_price`: Total booking amount
- `notes`: Special instructions

### BookingItem
- `booking`: Foreign key to Booking
- `visinia`: Foreign key to Visinia
- `quantity`: Order quantity
- `price`: Item price at time of booking

---

## Permissions & Access Control

| Action | Admin | Restaurant Owner | Customer |
|--------|-------|------------------|----------|
| View all users | ✓ | ✓ | ✗ |
| View own profile | ✓ | ✓ | ✓ |
| Create restaurant | ✓ | ✓ | ✗ |
| Edit own restaurant | ✓ | ✓ | ✗ |
| Delete restaurant | ✓ | ✓ | ✗ |
| Add visiinias | ✓ | ✓ | ✗ |
| View visiinias | ✓ | ✓ | ✓ |
| Create booking | ✓ | ✗ | ✓ |
| View all bookings | ✓ | ✓ | ✗ |
| Confirm booking | ✓ | ✓ | ✗ |
| Complete booking | ✓ | ✓ | ✗ |
| Cancel booking | ✓ | ✓ | ✓ |

---

## Running Tests

```bash
python manage.py test core
```

---

## Configuration

### Static and Media Files
- `STATIC_URL`: `/static/`
- `MEDIA_URL`: `/media/`
- `MEDIA_ROOT`: `BASE_DIR / 'media'`

### JWT Tokens
- Access token lifetime: 1 day
- Refresh token lifetime: 7 days

### CORS
CORS is enabled for all origins in development mode.

---

## Documentation Files

This project includes comprehensive documentation:

- **QUICK_REFERENCE.md** - Quick command reference
- **IMPLEMENTATION.md** - Implementation details
- **ARCHITECTURE.md** - System architecture and design
- **COMPLETION_SUMMARY.md** - Project completion summary
- **SWAGGER_GUIDE.md** - Guide to using Swagger/OpenAPI documentation
- **api_demo.py** - Practical API usage examples
- **REQUIREMENTS_CHECKLIST.py** - Verify all requirements

---

## Notes

- All API endpoints require authentication (JWT token)
- Image uploads are supported for Restaurant logos, Visiinias images, and User avatars
- The system uses SQLite by default (suitable for development)
- CORS is enabled for all origins in development

---

## Future Enhancements

- Payment integration
- Order tracking and notifications
- Rating and review system
- Advanced search and filtering
- Restaurant operating hours
- Delivery/pickup options
- Promotional codes and discounts

---

## Support

For detailed API documentation and usage examples:
1. Start the server: `python manage.py runserver`
2. Visit Swagger UI: http://127.0.0.1:8000/swagger/
3. Read SWAGGER_GUIDE.md for detailed instructions

---

**Happy coding! 🚀**
