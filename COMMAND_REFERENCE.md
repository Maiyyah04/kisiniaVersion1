# 🚀 Kisinia - Command Reference Card

## Quick Commands

### Terminal 1: Start Backend
```bash
cd c:\Users\user\Desktop\kisinia_backend
python manage.py runserver
```
**URL**: http://127.0.0.1:8000
**Swagger Docs**: http://127.0.0.1:8000/swagger/

---

### Terminal 2: Start Frontend
```bash
cd c:\Users\user\Desktop\kisinia_backend\frontend
npm run dev
```
**URL**: http://localhost:5173

---

## Login Credentials

| Role | Username | Password |
|------|----------|----------|
| **Admin** | `admin` | `admin123` |
| **Owner** | `owner_a` | `owneradmin123` |
| **Customer** | `customer_b` | `customerb123` |
| **Customer** | `customer_c` | `customerc123` |

---

## Admin Dashboard Access

```
http://localhost:5173
→ Enter: admin / admin123
→ Redirects to: http://localhost:5173/admin
```

**Features**:
- View restaurants
- Manage users
- Manage all bookings
- View menu items

---

## Owner Dashboard Access

```
http://localhost:5173
→ Enter: owner_a / owneradmin123
→ Redirects to: http://localhost:5173/owner
```

**Features**:
- Create restaurants
- Add menu items
- Confirm orders
- Complete orders

---

## Customer Dashboard Access

```
http://localhost:5173
→ Enter: customer_b / customerb123
→ Redirects to: http://localhost:5173/customer
```

**Features**:
- Browse restaurants
- View menus
- Add to cart
- Place orders
- Track status

---

## Useful Backend Commands

```bash
# Create superuser
python manage.py createsuperuser

# Seed demo data
python manage.py seed_users

# Run migrations
python manage.py migrate

# Create migration
python manage.py makemigrations

# Django shell
python manage.py shell

# System check
python manage.py check

# Access Django Admin
# http://127.0.0.1:8000/admin/
```

---

## Useful Frontend Commands

```bash
# Install dependencies
npm install

# Start dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Run linter
npm run lint

# Clear npm cache
npm cache clean --force
```

---

## API Endpoints

### Authentication
```
POST   /api/token/           - Get JWT token
POST   /api/token/refresh/   - Refresh token
```

### Restaurants
```
GET    /api/restaurants/
POST   /api/restaurants/
GET    /api/restaurants/{id}/
PUT    /api/restaurants/{id}/
DELETE /api/restaurants/{id}/
GET    /api/restaurants/my_restaurants/
```

### Menu Items
```
GET    /api/visiinias/
POST   /api/visiinias/
GET    /api/visiinias/{id}/
PUT    /api/visiinias/{id}/
DELETE /api/visiinias/{id}/
GET    /api/visiinias/by_restaurant/?restaurant_id=1
```

### Bookings
```
GET    /api/bookings/
POST   /api/bookings/
GET    /api/bookings/{id}/
GET    /api/bookings/my_bookings/
POST   /api/bookings/{id}/confirm/
POST   /api/bookings/{id}/complete/
POST   /api/bookings/{id}/cancel/
```

### Users
```
GET    /api/users/
GET    /api/users/{id}/
GET    /api/users/me/
GET    /api/profiles/
```

---

## Testing Workflow

### 1. Create Restaurant (as Owner)
```
Login: owner_a / owneradmin123
→ Click "+ Add Restaurant"
→ Enter name, address, phone
→ Click "Add"
```

### 2. Add Menu Items (as Owner)
```
→ Click "+ Add Menu Item"
→ Select restaurant
→ Enter name, price, description
→ Upload image
→ Click "Add"
```

### 3. Browse & Order (as Customer)
```
Login: customer_b / customerb123
→ Click "🏪 Browse"
→ Select restaurant
→ Click "Add to Cart" on items
→ Click "🛒 Cart"
→ Review order
→ Click "Place Order"
```

### 4. Confirm Order (as Owner)
```
Login: owner_a / owneradmin123
→ Click "📋 Orders"
→ Find pending order
→ Click "Confirm"
```

### 5. Complete Order (as Owner)
```
→ Click "Complete" on confirmed order
```

### 6. Track Status (as Customer)
```
Login: customer_b / customerb123
→ Click "📋 My Orders"
→ See "COMPLETED" status
```

---

## Browser DevTools Tips

### Check Network Traffic
```
F12 → Network tab → Refresh
→ Look for GET/POST requests to /api/
→ Check response status and headers
```

### Check Local Storage
```
F12 → Application/Storage → Local Storage
→ http://localhost:5173
→ View: access_token, refresh_token, user, role
```

### Console Debugging
```
F12 → Console
→ Check for JavaScript errors
→ Check CORS errors
→ See logged messages
```

---

## Common Errors & Solutions

### 404 Not Found on /api/token/
**Fix**: Make sure backend is running
```bash
python manage.py runserver
```

### CORS Error
**Fix**: Check Django CORS settings in settings.py
- Should allow `http://localhost:5173`

### Token Expired
**Fix**: Clear localStorage and re-login
```javascript
localStorage.clear()
```

### API Returns 401
**Fix**: Token is invalid/expired
- Re-login to get new token
- Check token in Authorization header

### Images not uploading
**Fix**: Ensure Pillow is installed
```bash
pip install Pillow
```

### Port 5173 already in use
**Fix**: Kill process or use different port
```bash
npx vite --port 3000
```

### Port 8000 already in use
**Fix**: Kill process or use different port
```bash
python manage.py runserver 8001
```

---

## File Locations

```
Backend files:
c:\Users\user\Desktop\kisinia_backend\core\
c:\Users\user\Desktop\kisinia_backend\kisinia_project\
c:\Users\user\Desktop\kisinia_backend\manage.py
c:\Users\user\Desktop\kisinia_backend\db.sqlite3

Frontend files:
c:\Users\user\Desktop\kisinia_backend\frontend\src\
c:\Users\user\Desktop\kisinia_backend\frontend\package.json
c:\Users\user\Desktop\kisinia_backend\frontend\vite.config.js

Documentation:
c:\Users\user\Desktop\kisinia_backend\README.md
c:\Users\user\Desktop\kisinia_backend\QUICK_START_FULLSTACK.md
c:\Users\user\Desktop\kisinia_backend\frontend\README_FRONTEND.md
```

---

## Directory Structure

```
kisinia_backend/
├── core/                    ← Django app
├── kisinia_project/         ← Django settings
├── frontend/                ← React Vite app
│   ├── src/
│   │   ├── api/
│   │   ├── pages/
│   │   ├── components/
│   │   └── App.jsx
│   └── package.json
├── manage.py
├── db.sqlite3
├── requirement.txt
├── README.md
├── QUICK_START_FULLSTACK.md
└── FRONTEND_IMPLEMENTATION_COMPLETE.md
```

---

## Visual Workflow

```
┌─────────────┐
│   Browser   │
│ :5173       │
└──────┬──────┘
       │
       │ React SPA
       │
┌──────▼──────────────┐
│  React App          │
│  - Login            │
│  - 3 Dashboards     │
│  - Shopping Cart    │
└──────┬──────────────┘
       │
       │ JWT Auth
       │ HTTP
       │
┌──────▼──────────────┐
│  Django Backend     │
│  :8000              │
│  - Auth endpoints   │
│  - API CRUD         │
│  - Data validation  │
└──────┬──────────────┘
       │
┌──────▼──────────────┐
│  SQLite Database    │
│  db.sqlite3         │
│  - Users            │
│  - Restaurants      │
│  - Bookings         │
│  - Menu Items       │
└─────────────────────┘
```

---

## Quick Test Suite

### Test 1: Authentication (2 min)
- [ ] Login fails with wrong password
- [ ] Login succeeds with correct password
- [ ] User redirected to correct dashboard
- [ ] Logout works

### Test 2: Admin Features (3 min)
- [ ] Can view restaurants
- [ ] Can view users
- [ ] Can view bookings
- [ ] Can view menu items

### Test 3: Owner Features (5 min)
- [ ] Can create restaurant
- [ ] Can add menu item
- [ ] Can see pending orders
- [ ] Can confirm order
- [ ] Can complete order

### Test 4: Customer Features (5 min)
- [ ] Can browse restaurants
- [ ] Can view menu
- [ ] Can add to cart
- [ ] Can place order
- [ ] Can see order status

### Test 5: Cross-Browser (5 min)
- [ ] Chrome/Edge ✓
- [ ] Firefox ✓
- [ ] Mobile view ✓

---

## Performance Tips

| Tip | Benefit |
|-----|---------|
| Use Firefox DevTools | Better performance profiling |
| Enable HMR | Faster development |
| Use Network throttling | Test slow connections |
| Clear cache regularly | Avoid stale files |
| Use Swagger UI | Test API without frontend |

---

## Keyboard Shortcuts

```
DevTools:
F12              - Toggle DevTools
Ctrl+Shift+J     - Console
Ctrl+Shift+I     - Inspect
Ctrl+Shift+K     - Console (Firefox)

Browser:
Ctrl+Shift+R     - Hard refresh
Ctrl+L           - Select address bar
Ctrl+Tab         - Next tab
Ctrl+Shift+T     - Reopen closed tab
```

---

## Important URLs

| Purpose | URL |
|---------|-----|
| Frontend Login | http://localhost:5173 |
| Admin Dashboard | http://localhost:5173/admin |
| Owner Dashboard | http://localhost:5173/owner |
| Customer Dashboard | http://localhost:5173/customer |
| Django Admin | http://127.0.0.1:8000/admin/ |
| API Root | http://127.0.0.1:8000/api/ |
| Swagger Docs | http://127.0.0.1:8000/swagger/ |
| ReDoc Docs | http://127.0.0.1:8000/redoc/ |

---

## Support

📖 **Full Documentation**:
- `QUICK_START_FULLSTACK.md` - Complete setup guide
- `README_FRONTEND.md` - Frontend details
- `README.md` - Backend details

🐛 **Issues?** Check:
1. Console for JavaScript errors
2. Network tab for API failures
3. Backend logs for server errors
4. Browser DevTools for state issues

---

**Happy coding! 🎉**
