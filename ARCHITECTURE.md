# KISINIA BACKEND - ARCHITECTURE DIAGRAM

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        KISINIA API                              │
│              Restaurant & Food Ordering System                  │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│                     Authentication Layer                         │
│  Django User + JWT Token + Role-Based Permissions               │
└──────────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
    ┌─────────┐          ┌──────────┐        ┌──────────┐
    │  ADMIN  │          │  OWNER   │        │ CUSTOMER │
    │ (Staff) │          │(Business)│        │  (User)  │
    └─────────┘          └──────────┘        └──────────┘
         │                    │                    │
         │                    │                    │
    ┌────┴────────────────────┴────────────────────┴─────┐
    │                                                     │
    ▼                    ▼                    ▼           ▼
┌────────────┐  ┌──────────────┐  ┌──────────────┐  ┌────────┐
│  Users &   │  │ Restaurants  │  │  Visiinias   │  │Bookings│
│ Profiles   │  │  (Register & │  │  (Menu Items)│  │(Orders)│
│            │  │    Manage)   │  │  (Add/Edit)  │  │        │
└────────────┘  └──────────────┘  └──────────────┘  └────────┘
```

## Data Model Relationships

```
User (Django Auth)
    │
    ├─── OneToOne ──→ UserProfile
    │                    │
    │                    └─── role: ADMIN | OWNER | CUSTOMER
    │
    ├─── OneToMany ──→ Restaurant (owned by OWNER)
    │                    │
    │                    ├─── OneToMany ──→ Visinia
    │                    │                    │
    │                    │                    └─── ImageField
    │                    │
    │                    └─── OneToMany ──→ Booking (from CUSTOMER)
    │
    └─── OneToMany ──→ Booking (placed by CUSTOMER)
                         │
                         ├─── ManyToMany ──→ Visinia (through BookingItem)
                         │                    │
                         │                    └─── quantity, price
                         │
                         └─── status: PENDING | CONFIRMED | COMPLETED | CANCELLED
```

## API Endpoint Structure

```
Base URL: http://127.0.0.1:8000/api/

┌─────────────────────────────────────────────────────┐
│                API ENDPOINTS                        │
├─────────────────────────────────────────────────────┤
│                                                     │
│ /users/                 ← User listing & details   │
│ /users/me/              ← Current user info        │
│                                                     │
│ /profiles/              ← User profile management  │
│                                                     │
│ /restaurants/           ← List/create restaurants  │
│ /restaurants/{id}/      ← Restaurant details       │
│ /restaurants/my_restaurants/  ← Owner's restaurants│
│                                                     │
│ /visiinias/             ← List food items          │
│ /visiinias/{id}/        ← Food item details        │
│ /visiinias/by_restaurant/    ← Filter by restaurant│
│                                                     │
│ /bookings/              ← List bookings            │
│ /bookings/{id}/         ← Booking details          │
│ /bookings/{id}/confirm/ ← Confirm order            │
│ /bookings/{id}/complete/← Complete order           │
│ /bookings/{id}/cancel/  ← Cancel order             │
│ /bookings/my_bookings/  ← Customer's orders        │
│                                                     │
└─────────────────────────────────────────────────────┘
```

## User Role Access Matrix

```
┌─────────────────┬──────────┬──────────┬──────────┐
│    Action       │  ADMIN   │  OWNER   │ CUSTOMER │
├─────────────────┼──────────┼──────────┼──────────┤
│ View Users      │    ✓     │    ✓     │    ✗     │
│ Edit Profile    │    ✓     │    ✓     │    ✓     │
│ Create Rest.    │    ✓     │    ✓     │    ✗     │
│ Edit Rest.      │    ✓*    │    ✓*    │    ✗     │
│ Delete Rest.    │    ✓*    │    ✓*    │    ✗     │
│ Add Visiinias   │    ✓     │    ✓*    │    ✗     │
│ Edit Visiinias  │    ✓*    │    ✓*    │    ✗     │
│ Delete Visiinias│    ✓*    │    ✓*    │    ✗     │
│ View Visiinias  │    ✓     │    ✓     │    ✓     │
│ Create Booking  │    ✓     │    ✗     │    ✓     │
│ Confirm Booking │    ✓     │    ✓*    │    ✗     │
│ Complete Booking│    ✓     │    ✓*    │    ✗     │
│ Cancel Booking  │    ✓     │    ✓*    │    ✓**   │
│ View Bookings   │    ✓     │    ✓*    │    ✓**   │
│ Manage Django   │    ✓     │    ✗     │    ✗     │
│ Admin           │          │          │          │
└─────────────────┴──────────┴──────────┴──────────┘

Legend:
✓  = Full access
✓* = Own resources only
✓**= Own bookings only
✗  = No access
```

## Request/Response Flow

```
Client Request
    │
    ▼
┌──────────────────┐
│  URL Router      │ → Matches URL pattern
└──────────────────┘
    │
    ▼
┌──────────────────┐
│ Authentication   │ → Validates JWT token
└──────────────────┘     Identifies user
    │
    ▼
┌──────────────────┐
│ Permissions      │ → Checks user role
└──────────────────┘     Validates access
    │
    ▼
┌──────────────────┐
│ ViewSet/View     │ → Handles business logic
└──────────────────┘     Calls serializers
    │
    ▼
┌──────────────────┐
│ Serializer       │ → Validates data
└──────────────────┘     Transforms data
    │
    ▼
┌──────────────────┐
│ Database         │ → Executes queries
│ (ORM)            │ → Returns results
└──────────────────┘
    │
    ▼
┌──────────────────┐
│ Serializer       │ → Converts to JSON
└──────────────────┘
    │
    ▼
JSON Response to Client
```

## Database Tables

```
┌───────────────────────────┐
│    auth_user              │
├───────────────────────────┤
│ id (PK)                   │
│ username                  │
│ email                     │
│ password                  │
│ is_staff                  │
│ is_superuser              │
│ first_name                │
│ last_name                 │
│ date_joined               │
└───────────────────────────┘
           │
           │ OneToOne
           ▼
┌───────────────────────────┐
│   core_userprofile        │
├───────────────────────────┤
│ id (PK)                   │
│ user_id (FK)              │
│ role                      │
│ phone                     │
│ avatar                    │
│ created_at                │
│ updated_at                │
└───────────────────────────┘


┌───────────────────────────┐
│  core_restaurant          │
├───────────────────────────┤
│ id (PK)                   │
│ owner_id (FK)             │
│ name                      │
│ description               │
│ address                   │
│ phone                     │
│ logo                      │
│ is_active                 │
│ created_at                │
│ updated_at                │
└───────────────────────────┘
           │
           │ OneToMany
           ▼
┌───────────────────────────┐
│    core_visinia           │
├───────────────────────────┤
│ id (PK)                   │
│ restaurant_id (FK)        │
│ name                      │
│ description               │
│ price                     │
│ image                     │
│ is_available              │
│ created_at                │
│ updated_at                │
└───────────────────────────┘


┌───────────────────────────┐
│    core_booking           │
├───────────────────────────┤
│ id (PK)                   │
│ customer_id (FK)          │
│ restaurant_id (FK)        │
│ status                    │
│ total_price               │
│ notes                     │
│ created_at                │
│ updated_at                │
└───────────────────────────┘
           │
           │ ManyToMany (through)
           ▼
┌───────────────────────────┐
│   core_bookingitem        │
├───────────────────────────┤
│ id (PK)                   │
│ booking_id (FK)           │
│ visinia_id (FK)           │
│ quantity                  │
│ price                     │
└───────────────────────────┘
```

## Project File Structure

```
kisinia_backend/
│
├── 📁 core/                      ⭐ MAIN APPLICATION
│   │
│   ├── 📁 migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py      ← Database schema
│   │
│   ├── 📁 management/
│   │   └── commands/
│   │       └── seed_users.py    ← Create default users
│   │
│   ├── models.py                 ← Data models (5 models)
│   ├── views.py                  ← API ViewSets (5 viewsets)
│   ├── serializers.py            ← DRF Serializers
│   ├── urls.py                   ← API routing
│   ├── admin.py                  ← Django admin config
│   ├── permissions.py            ← Role-based permissions
│   ├── tests.py                  ← Unit tests
│   ├── apps.py                   ← App configuration
│   └── __init__.py
│
├── 📁 kisinia_project/           ⚙️ PROJECT CONFIGURATION
│   ├── settings.py               ← Django settings
│   ├── urls.py                   ← Main URL routing
│   ├── wsgi.py                   ← WSGI config
│   └── __init__.py
│
├── 📄 manage.py                  ← Django CLI
├── 📄 db.sqlite3                 ← Database file
│
├── 📚 DOCUMENTATION FILES
│   ├── 📄 README.md              ← Complete API docs
│   ├── 📄 IMPLEMENTATION.md      ← Implementation details
│   ├── 📄 COMPLETION_SUMMARY.md  ← This completion summary
│   └── 📄 REQUIREMENTS_CHECKLIST.py ← Verify all features
│
├── 🧪 TESTING & EXAMPLES
│   └── 📄 api_demo.py            ← Practical API examples
│
└── 📁 [Old Apps] - Can be deleted
    ├── customers/
    ├── orders/
    └── restaurants/
```

## Key Design Decisions

```
┌────────────────────────────────────────────────────────┐
│  1. SINGLE CORE APP                                    │
│  ───────────────────                                   │
│  ✓ Simplified maintenance                             │
│  ✓ Clear responsibility boundaries                    │
│  ✓ Easy to understand data relationships              │
│  ✗ Could split into domain apps if it grows           │
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│  2. EXTENDED USER MODEL WITH ROLES                     │
│  ─────────────────────────────────────────            │
│  ✓ Leverages Django's built-in User model             │
│  ✓ Flexible role-based permissions                    │
│  ✓ Easy to add additional user metadata               │
│  ✗ Could use django-guardian for object-level perms   │
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│  3. JWT AUTHENTICATION                                 │
│  ──────────────────────                                │
│  ✓ Stateless token-based auth                         │
│  ✓ Good for mobile/SPAs                               │
│  ✓ Compatible with multiple front-ends                │
│  ✗ Token revocation requires additional setup         │
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│  4. MANY-TO-MANY WITH THROUGH MODEL                    │
│  ────────────────────────────────────                  │
│  ✓ Tracks quantity and price per booking item         │
│  ✓ Audit trail of historical prices                   │
│  ✓ Flexible for future enhancements                   │
└────────────────────────────────────────────────────────┘
```

## Security Considerations

```
┌─────────────────────────────────────────┐
│         AUTHENTICATION                  │
├─────────────────────────────────────────┤
│ ✓ JWT tokens with expiration            │
│ ✓ Password hashing (Django default)     │
│ ✓ HTTPS recommended (set DEBUG=False)   │
│ ✓ CSRF protection on forms              │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│       AUTHORIZATION                     │
├─────────────────────────────────────────┤
│ ✓ Role-based access control             │
│ ✓ Resource ownership validation         │
│ ✓ Permission checks on all endpoints    │
│ ✓ Django admin authentication           │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│        DATA VALIDATION                  │
├─────────────────────────────────────────┤
│ ✓ DRF serializers for input validation  │
│ ✓ Django model validation               │
│ ✓ Type checking on all fields           │
│ ✓ SQL injection prevention (ORM)        │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│         IMAGE UPLOADS                   │
├─────────────────────────────────────────┤
│ ⚠ Validate file types                    │
│ ⚠ Limit file sizes                      │
│ ⚠ Store outside web root                │
│ ⚠ Scan for malicious content            │
└─────────────────────────────────────────┘
```

## Performance Optimization Tips

```
Caching:
├─ Django cache framework for frequently accessed data
├─ Redis for session caching
└─ Browser caching for static files

Database:
├─ Use select_related() for ForeignKey fetches
├─ Use prefetch_related() for ManyToMany
├─ Add database indexes on frequently filtered fields
└─ Consider pagination for large datasets

API:
├─ Implement rate limiting
├─ Use pagination for list endpoints
├─ Compress responses (gzip)
└─ Use CDN for image delivery

Code:
├─ Use Django QuerySet methods efficiently
├─ Avoid N+1 queries
└─ Profile slow endpoints
```

---

This architecture provides a solid foundation for a scalable restaurant and 
food ordering system with clear separation of concerns and role-based access control.
