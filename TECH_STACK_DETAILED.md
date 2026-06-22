# TravelAI Website - Complete Tech Stack & API Documentation

## 📌 ARCHITECTURE OVERVIEW

```
Frontend (HTML/CSS/JavaScript)
    ↓
Flask Web Server (Python Backend)
    ↓
SQLite Database
```

---

## 🔧 TECHNOLOGIES & LIBRARIES USED

### **Backend Dependencies**
- **Flask** - Web framework for HTTP routing (Python)
- **Werkzeug** - Security: password hashing/verification
  - `generate_password_hash()` - Bcrypt-based password encryption
  - `check_password_hash()` - Verify passwords on login
- **itsdangerous** - Email token generation (URLSafeTimedSerializer)
- **smtplib** - Email sending via SMTP
- **sqlite3** - Database connectivity
- **Python datetime** - Timestamp management

### **Frontend Stack**
- **HTML5** - Markup
- **CSS3** - Styling (dark theme with teal accents)
- **Vanilla JavaScript** - No frameworks
  - **Fetch API** - AJAX HTTP requests (JSON)
  - **DOM Manipulation** - Dynamic content updates
  - **LocalStorage** - Client-side data persistence

### **Database**
- **SQLite3** - File-based relational DB (`travel.db`)
- **Foreign Keys** - Relational integrity enabled
- **Row Factory** - Query results as dictionaries

---

## 🌐 COMPLETE API ENDPOINT LIST

### **Authentication Routes**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET/POST | `/register` | User registration with email verification | No |
| GET/POST | `/login` | User login with credentials | No |
| GET | `/logout` | Logout user, clear session | No |
| GET | `/verify/<token>` | Email verification link | No |

**Security**: Passwords hashed with Werkzeug, tokens expire in 1 hour

---

### **User Profile API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET/POST | `/profile` | View/update user profile and email | ✅ Login |

**Actions**: Update email, send confirmation email

---

### **Destination APIs**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET | `/destinations` | Browse all destinations with search | ✅ Login |
| GET | `/destination/<int:dest_id>` | View destination details, hotels, activities, tips | ✅ Login |
| GET | `/api/destinations` | Get all destinations as JSON | No |
| GET | `/api/hotels/<int:dest_id>` | Get hotels by destination with price filters | No |
| GET | `/api/activities/<int:dest_id>` | Get activities by destination | No |
| GET | `/api/food/<int:dest_id>` | Get must-try food items by destination | No |
| GET | `/api/transport/<int:dest_id>` | Get transport options (trains, buses, flights) | No |
| GET | `/api/emergency/<int:dest_id>` | Get emergency contact numbers | No |

**Features**: 
- Price filtering (min/max hotel rates)
- Budget-based hotel recommendations
- Sorted by rating and cost

---

### **Trip Planning API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| POST | `/api/suggest-trip` | AI-powered trip recommendations based on budget/duration/interest | ✅ Login |

**Input Parameters**:
- `budget` - Total trip budget (integer)
- `duration` - Days (integer)
- `interest` - Category (mountain, beach, culture, adventure, religious)

**Output**: 
- Top 5 destinations with estimated costs
- Marks if within budget
- Shows daily cost & attractions

---

### **Favorites API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET | `/favorites` | View all favorited destinations | ✅ Login |
| GET | `/api/favorites` | Get favorites as JSON | ✅ Login |
| POST | `/api/favorites/<int:dest_id>` | Add destination to favorites | ✅ Login |
| DELETE | `/api/favorites/<int:dest_id>` | Remove from favorites | ✅ Login |
| GET | `/api/favorites/check/<int:dest_id>` | Check if destination is favorited | ✅ Login |

**Features**:
- Prevents duplicate favorites (UNIQUE constraint)
- Check favorite status before showing button
- Fast CRUD operations

---

### **Itinerary API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET | `/api/itinerary/<int:dest_id>` | Get user's itinerary for destination | ✅ Login |
| POST | `/api/itinerary/<int:dest_id>` | Add activity to itinerary | ✅ Login |
| DELETE | `/api/itinerary/<int:dest_id>/<int:activity_id>` | Remove activity from itinerary | ✅ Login |

**Data Structure**:
- Day number
- Activity name
- Activity time
- Activity description

---

### **Trip History API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET | `/trip-history` | View past and upcoming trips | ✅ Login |
| POST | `/api/trip-history` | Add trip to history (after visiting) | ✅ Login |
| DELETE | `/api/trip-history/<int:trip_id>` | Remove trip from history | ✅ Login |

**Features**:
- Tracks visited destinations with dates
- Stores personal notes about trips
- Orders by visit date (descending)

---

### **Packing List API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET | `/packing-list` | View all packing lists | ✅ Login |
| POST | `/api/packing-list` | Generate packing list by trip type | ✅ Login |
| DELETE | `/api/packing-list/<int:list_id>` | Delete packing list | ✅ Login |
| POST | `/api/packing-list/<int:list_id>/custom` | Add custom items to packing list | ✅ Login |

**Trip Types with Pre-built Lists**:
1. **general** - Clothes, toiletries, medications, charger, camera, sunglasses, hat, shoes
2. **adventure** - Hiking boots, rain jacket, first aid, flashlight, water bottle, trekking poles
3. **beach** - Swimsuit, sunscreen, beach towel, flip flops, sunglasses, snorkeling gear
4. **business** - Laptop, business cards, formal clothes, notebook, power bank
5. **family** - Clothes for all, toys, snacks, stroller, diapers, first aid kit

---

### **Review API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET | `/api/reviews/<int:dest_id>` | Get all reviews for destination | No |
| POST | `/api/reviews/<int:dest_id>` | Add review with rating & text | ✅ Login |

**Data**:
- Rating (1-5 stars)
- Review text
- Username attached
- Timestamp

---

### **Blog API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET | `/blog` | View all blog posts | No |
| GET | `/blog/<int:post_id>` | View single blog post | No |
| POST | `/api/blog` | Create new blog post | ✅ Login |
| DELETE | `/api/blog/<int:post_id>` | Delete own blog post | ✅ Login |

**Features**:
- File upload support for images
- Category tags (Travel Guide, Tips, Story, Destination, Adventure)
- Only author can delete their posts
- Stores image URL or uploaded file path

---

### **Price Alerts API**

| Method | Endpoint | Purpose | Auth Required |
|--------|----------|---------|----------------|
| GET | `/api/price-alerts` | Get active price alerts | ✅ Login |
| POST | `/api/price-alerts` | Set target price for destination | ✅ Login |

**Features**:
- Track destination price drops
- Can have multiple alerts per user
- Toggle active/inactive status

---

### **Error Handlers**

| Status | Route | Response |
|--------|-------|----------|
| 404 | `/404` | Custom 404 page |
| 500 | `/500` | Custom error page |

---

## 🗄️ DATABASE SCHEMA

### **Tables (11 total)**

1. **users** - Username, email, password hash, created_at, is_verified
2. **destinations** - 52 Indian destinations with details
3. **hotels** - Hotels linked to destinations with pricing
4. **activities** - Activities by destination with categories
5. **travel_tips** - Tips for each destination
6. **food_cuisine** - Must-try foods by destination
7. **reviews** - User reviews with ratings
8. **favorites** - User's favorite destinations (UNIQUE constraint)
9. **trip_history** - Past/future trips with dates & notes
10. **price_alerts** - Price drop notifications
11. **packing_lists** - Custom packing lists with items
12. **blog_posts** - User-generated blog content
13. **itineraries** - Day-by-day activity planning
14. **emergency_contacts** - Emergency numbers per destination
15. **transport** - Transport options (trains, buses, flights)

---

## 🔐 Security Features

### **Authentication**
- Session-based login (`session["user"]` & `session["user_email"]`)
- Password hashing with Werkzeug (Bcrypt)
- Login required decorator for protected routes

### **Email Verification**
- Token-based email verification on signup
- Tokens expire in 1 hour
- Uses `itsdangerous.URLSafeTimedSerializer`
- SMTP support (currently disabled, can be enabled with Gmail credentials)

### **Database Security**
- Foreign keys enabled (PRAGMA foreign_keys = ON)
- Parameterized SQL queries (prevents SQL injection)
- Row factory for safe data access

### **Authorization**
- Users can only delete own blog posts
- Users can only delete own trip history
- Users can only delete own favorites
- Price alerts are user-specific

---

## 📧 Email System

### **Configuration**
- SMTP server: `smtp.gmail.com`
- Port: 587 (TLS)
- Currently disabled (`EMAIL_ENABLED = False`)
- Can be enabled with Gmail app password

### **Email Types**
1. **Registration** - Verification link (HTML format)
2. **Profile Update** - Confirmation email
3. **Password Reset** - Recovery link (if implemented)

### **Token Generation**
- Uses `URLSafeTimedSerializer`
- Salt: `'email-confirm'`
- Max age: 3600 seconds (1 hour)

---

## 🎨 Frontend Features

### **JavaScript Functionality**
- Modal dialogs (create post, forms)
- Fetch API for async requests
- Form validation
- Dynamic DOM updates
- Event handling (click, submit, delete)

### **Styling**
- Dark theme (background: #1c1c1c)
- Teal accents (#007a80, #00d4dd)
- Responsive grid layouts
- Hover animations
- Card-based UI

---

## 🚀 Configuration

### **Secret Key**: 
```
"travel_ai_secure_2026_india"
```

### **Paths**:
- Database: `database/travel.db`
- Uploads: `static/uploads/`
- Templates: `templates/`
- Static files: `static/`

### **Server Settings**:
- Host: `0.0.0.0` (accessible from network)
- Port: `8000`
- Debug: `True` (in development)

---

## 📊 Data Flow Example: Trip Planning

```
User Browser (JavaScript)
    ↓ POST /api/suggest-trip (budget, duration, interest)
    ↓
Flask Backend (app.py)
    ↓ Query destinations by category
    ↓ SQLite Database
    ↓ Filter by budget, calculate costs
    ↓ Sort by rating & within-budget
    ↓
API Response (JSON - Top 5 destinations)
    ↓
JavaScript renders results
    ↓ User clicks destination
    ↓ POST /api/favorites/<dest_id>
    ↓ Updates database
    ↓ Success message
```

---

## 🛠️ External APIs Used

**NONE** - This is a completely self-contained application with no external API dependencies.

However, it does use:
- **Placeholder Image Service**: `https://via.placeholder.com/` (fallback for missing images)
- **Unsplash API**: `https://source.unsplash.com/500x300/?` (for random travel photos, free tier)

---

## 📱 File Upload System

### **Blog Image Upload**
- Stores in: `static/uploads/`
- Filename format: `{timestamp}_{original_filename}`
- Supports file selection or direct URL

### **Packing List Custom Items**
- Stored as comma-separated string in database
- Can be extended by user

---

## ⚙️ Special Features

1. **Trip Budget Tracking** - Stores in session
2. **Interest Categories** - Maps user preferences to destination categories
3. **Cost Estimation** - Daily cost × Duration + accommodation estimate
4. **Placeholder Handling** - Fallback images if URLs fail
5. **Auto-scroll to Results** - UX enhancement
6. **Category to DB Mapping** - "adventure" → "natural" matching

---

## 📝 Notes

- **No Admin Panel** - System administration via Python scripts
- **Email Optional** - Works without SMTP configuration
- **Single User Sessions** - No concurrent session handling
- **SQLite Limitations** - Not ideal for high concurrency, suitable for < 100 concurrent users
- **Pre-populated Data** - 52 destinations, 7 hotels included in schema.sql

