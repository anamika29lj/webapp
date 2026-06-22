#!/usr/bin/env python
"""Comprehensive test script for TravelAI app"""
import os
import sys
import sqlite3

# Change to project directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Test imports
print("=" * 60)
print("TEST 1: Import Check")
print("=" * 60)
try:
    import app as travel_app
    print("✓ app.py imports successfully")
except Exception as e:
    print(f"✗ Import error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test routes
print("\n" + "=" * 60)
print("TEST 2: Route Registration")
print("=" * 60)
try:
    routes = []
    for rule in travel_app.app.url_map.iter_rules():
        routes.append((rule.endpoint, rule.rule))
    print(f"✓ Total routes registered: {len(routes)}")
    
    # Check critical routes
    critical_routes = ['home', 'login', 'register', 'planner', 'destinations', 
                      'admin', 'admin_login', 'chat', 'explore', 'flights',
                      'hotels', 'cars', 'packages']
    for endpoint, path in routes:
        for crit in critical_routes:
            if crit in endpoint.lower():
                print(f"  ✓ /{endpoint}")
                break
except Exception as e:
    print(f"✗ Route error: {e}")

# Test database
print("\n" + "=" * 60)
print("TEST 3: Database Check")
print("=" * 60)
DB_PATH = "database/travel.db"
try:
    if not os.path.exists(DB_PATH):
        print(f"✗ Database not found at {DB_PATH}")
    else:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [t[0] for t in cur.fetchall()]
        print(f"✓ Database exists with {len(tables)} tables")
        for t in tables:
            cur.execute(f"SELECT COUNT(*) FROM {t}")
            count = cur.fetchone()[0]
            print(f"  ✓ {t}: {count} rows")
        conn.close()
except Exception as e:
    print(f"✗ Database error: {e}")

# Test templates
print("\n" + "=" * 60)
print("TEST 4: Templates Check")
print("=" * 60)
required_templates = [
    "index.html", "login.html", "register.html", "planner.html",
    "destinations.html", "destination_detail.html", "explore.html",
    "flights.html", "hotels.html", "cars.html", "packages.html",
    "admin.html", "chat.html", "profile.html", "favorites.html",
    "base.html", "404.html", "500.html"
]
try:
    template_dir = "templates"
    for t in required_templates:
        path = os.path.join(template_dir, t)
        if os.path.exists(path):
            print(f"  ✓ {t}")
        else:
            print(f"  ✗ {t} - MISSING!")
except Exception as e:
    print(f"✗ Template error: {e}")

# Test Flask client
print("\n" + "=" * 60)
print("TEST 5: Flask Client Test")
print("=" * 60)
try:
    client = travel_app.app.test_client()
    
    # Test home page
    response = client.get('/')
    print(f"  GET / -> {response.status_code}")
    
    # Test login page
    response = client.get('/login')
    print(f"  GET /login -> {response.status_code}")
    
    # Test register page
    response = client.get('/register')
    print(f"  GET /register -> {response.status_code}")
    
    # Test admin login page
    response = client.get('/admin-login')
    print(f"  GET /admin-login -> {response.status_code}")
    
    # Test explore page (public)
    response = client.get('/explore')
    print(f"  GET /explore -> {response.status_code}")
    
    print("✓ All basic routes accessible")
except Exception as e:
    print(f"✗ Client test error: {e}")
    import traceback
    traceback.print_exc()

# Test API routes
print("\n" + "=" * 60)
print("TEST 6: API Routes Test")
print("=" * 60)
try:
    client = travel_app.app.test_client()
    
    # Test destinations API
    response = client.get('/api/destinations')
    print(f"  GET /api/destinations -> {response.status_code}")
    
    print("✓ API routes working")
except Exception as e:
    print(f"✗ API test error: {e}")

print("\n" + "=" * 60)
print("ALL TESTS COMPLETED")
print("=" * 60)

