# 🚀 Kisinia Full Stack - Quick Start Guide

## System Overview

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│  Frontend: React + Vite (Port 5173)                │
│  ├─ Login Page                                      │
│  ├─ Admin Dashboard                                │
│  ├─ Restaurant Owner Dashboard                     │
│  └─ Customer Dashboard                             │
│                                                     │
│           ↓ API Requests (JWT Auth) ↓              │
│                                                     │
│  Backend: Django + DRF (Port 8000)                 │
│  ├─ User Authentication (JWT)                      │
│  ├─ Restaurants API                                │
│  ├─ Menu Items API (Visiinias)                     │
│  └─ Bookings API                                   │
│                                                     │
├─ Database: SQLite (db.sqlite3)                     │
└─────────────────────────────────────────────────────┘
```

---

## Prerequisites

- **Node.js 22.x** ([Download](https://nodejs.org/))
- **Python 3.11+** ([Download](https://www.python.org/))
- **Git** (Optional, for version control)

---

## Step 1: Backend Setup

### 1.1 Navigate to Backend Directory
```bash
cd c:\Users\user\Desktop\kisinia_backend
```

### 1.2 Create Virtual Environment (If not done)
```bash
python -m venv venv
venv\Scripts\activate
```

### 1.3 Install Dependencies
```bash
pip install -r requirement.txt
pip install Pillow djangorestframework-simplejwt drf-yasg
```

### 1.4 Run Migrations
```bash
python manage.py migrate
```

### 1.5 Create Demo Users
```bash
python manage.py seed_users
```

Output should show:
```
✓ Admin user created: username=admin, password=admin123
✓ Restaurant owner created: username=owner_a, password=owneradmin123
✓ Customer created: username=customer_b, password=customerb123
✓ Customer created: username=customer_c, password=customerc123
```

### 1.6 Start Backend Server
```bash
python manage.py runserver
```

Backend running at: **http://127.0.0.1:8000**

---

## Step 2: Frontend Setup

*In a NEW terminal window:*

### 2.1 Navigate to Frontend Directory
```bash
cd c:\Users\user\Desktop\kisinia_backend\frontend
```

### 2.2 Install Dependencies
```bash
npm install
```

### 2.3 Start Development Server
```bash
npm run dev
```

Frontend running at: **http://localhost:5173**

---

## Step 3: Access the Application

Open your browser and go to:
```
http://localhost:5173
```

You'll see the **Login Page** with demo credentials.

---

## Testing Each Role

### Test Admin Account

1. **Login Credentials**:
   - Username: `admin`
   - Password: `admin123`

2. **Available Features**:
   - ✓ View all restaurants
   - ✓ Delete restaurants
   - ✓ View all users
   - ✓ View all bookings globally
   - ✓ Complete/cancel any order
   - ✓ View all menu items

3. **Test Steps**:
   - Login → See Admin Dashboard
   - Click "🏪 Restaurants" → Browse all restaurants
   - Click "👥 Users" → See all user accounts
   - Click "📋 Bookings" → Manage all orders
   - Click "🍽️ Menu Items" → See all items

---

### Test Restaurant Owner Account

1. **Login Credentials**:
   - Username: `owner_a`
   - Password: `owneradmin123`

2. **Available Features**:
   - ✓ Create restaurants
   - ✓ Add menu items with images
   - ✓ Set prices and descriptions
   - ✓ Confirm customer orders
   - ✓ Complete orders

3. **Test Steps**:
   - Login → See Owner Dashboard
   - Click "+ Add Restaurant" → Create a new restaurant
   - Click "+ Add Menu Item" → Add dishes with prices
   - Click "📋 Orders" → See customer orders
   - Click "Confirm" → Confirm a pending order
   - Click "Complete" → Mark order as ready

---

### Test Customer Account

1. **Login Credentials**:
   - Username: `customer_b`
   - Password: `customerb123`

2. **Available Features**:
   - ✓ Browse restaurants
   - ✓ View menu items
   - ✓ Add items to cart
   - ✓ Place orders
   - ✓ Track order status

3. **Test Steps**:
   - Login → See Customer Dashboard
   - Click "🏪 Browse" → See all restaurants
   - Click on a restaurant → View its menu
   - Click "Add to Cart" → Add items
   - Click "🛒 Cart" → Review order
   - Click "Place Order" → Submit order
   - Click "📋 My Orders" → See order status

---

## Full Testing Workflow

**Recommended Test Sequence**:

1. **Owner Setup** (5 min):
   ```
   Login as owner_a
   → Create a restaurant (e.g., "Pasta Paradise")
   → Add 3-4 menu items with prices
   → Logout
   ```

2. **Customer Orderning** (5 min):
   ```
   Login as customer_b
   → Browse restaurants
   → Select "Pasta Paradise"
   → Add items to cart
   → Place order with notes
   → Logout
   ```

3. **Owner Fulfilling** (3 min):
   ```
   Login as owner_a
   → See the new order in "Orders" tab
   → Click "Confirm" button
   → Click "Complete" button
   → Logout
   ```

4. **Customer Tracking** (2 min):
   ```
   Login as customer_b
   → Go to "My Orders"
   → See order status updated to "COMPLETED"
   ```

5. **Admin Oversight** (3 min):
   ```
   Login as admin
   → View all restaurants
   → View all users
   → View all bookings (see the recent order)
   → View all menu items
   ```

---

## API Documentation

### Access Swagger UI (Interactive API Docs)
```
http://127.0.0.1:8000/swagger/
```

### Alternative: ReDoc
```
http://127.0.0.1:8000/redoc/
```

### Get Raw OpenAPI Schema
```
http://127.0.0.1:8000/api/schema/
```

---

## Manual API Testing with cURL

### Get JWT Token
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"customer_b","password":"customerb123"}'
```

Response:
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### Get Current User (using Access Token)
```bash
curl -X GET http://127.0.0.1:8000/api/users/me/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### List All Restaurants
```bash
curl -X GET http://127.0.0.1:8000/api/restaurants/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Create Order
```bash
curl -X POST http://127.0.0.1:8000/api/bookings/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "restaurant_id": 1,
    "items": [{"1": 2}, {"2": 1}],
    "notes": "No cheese on pasta please"
  }'
```

---

## Troubleshooting

### Issue: Backend won't start
```bash
# Check Python version
python --version  # Should be 3.11+

# Check migrations
python manage.py migrate

# Run system check
python manage.py check
```

### Issue: Frontend won't load
```bash
# Clear npm cache
npm cache clean --force

# Reinstall dependencies
npm install

# Check if port 5173 is available
netstat -ano | findstr :5173
```

### Issue: Login fails
```
✓ Verify backend is running on port 8000
✓ Check credentials in demo accounts above
✓ Check browser console for CORS errors
✓ Clear browser cookies/localStorage: localStorage.clear()
```

### Issue: API calls fail (Network errors)
```
✓ Ensure backend is on http://127.0.0.1:8000 (not localhost)
✓ Check CORS settings in Django settings.py
✓ Verify token in Authorization header
✓ Check Network tab in Developer Tools
```

### Issue: Image upload fails
```bash
# Verify Pillow is installed
pip show Pillow

# Check media folder exists
cd kisinia_backend
ls media/  # or dir media\ on Windows
```

---

## File Organization

```
kisinia_backend/
│
├── backend-files/
│   ├── core/
│   │   ├── models.py (UserProfile, Restaurant, Visinia, Booking)
│   │   ├── views.py (API ViewSets)
│   │   ├── serializers.py (Data validation)
│   │   ├── urls.py (API routes)
│   │   └── admin.py (Django admin)
│   ├── kisinia_project/
│   │   ├── settings.py (CORS, JWT config)
│   │   └── urls.py (Main routes, Swagger config)
│   └── manage.py
│
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   │   ├── client.js (Axios + JWT)
│   │   │   └── endpoints.js (API services)
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── AdminDashboard.jsx
│   │   │   ├── OwnerDashboard.jsx
│   │   │   └── CustomerDashboard.jsx
│   │   ├── components/
│   │   │   └── ProtectedRoute.jsx
│   │   ├── App.jsx (Main routing)
│   │   └── main.jsx (Entry point)
│   └── package.json
│
└── README files
```

---

## Key Features Summary

✅ **JWT Authentication** - Secure token-based API
✅ **Role-Based Access** - Different dashboards per role
✅ **Full CRUD Operations** - Create, read, update, delete
✅ **Image Uploads** - Restaurant logos and menu item images
✅ **Shopping Cart** - Add/remove items, adjust quantities
✅ **Order Management** - Confirm, complete, cancel orders
✅ **Responsive Design** - Works on desktop and tablets
✅ **Real-Time Updates** - Fresh data on each action
✅ **Error Handling** - Proper error messages and feedback
✅ **API Documentation** - Built-in Swagger UI

---

## Performance Tips

- **Frontend**: Vite provides hot module replacement (HMR) during development
- **Backend**: Django debug mode enabled (disable in production)
- **Database**: SQLite for dev (use PostgreSQL in production)
- **Images**: Consider CDN/S3 for production image hosting

---

## Next Steps

1. ✅ Test the application thoroughly
2. Customize styling/branding
3. Add more menu items and restaurants
4. Create additional admin features
5. Setup production deployment
6. Integrate payment gateway
7. Add email notifications
8. Implement real-time updates

---

## Support Resources

- **Django REST Framework**: https://www.django-rest-framework.org/
- **React Documentation**: https://react.dev/
- **Vite Documentation**: https://vitejs.dev/
- **JWT Authentication**: https://django-rest-framework-simplejwt.readthedocs.io/
- **Axios Documentation**: https://axios-http.com/

---

**Congratulations! 🎉 Your full-stack Kisinia application is ready to use!**

For questions or issues, check the backend and frontend README files for detailed information.
