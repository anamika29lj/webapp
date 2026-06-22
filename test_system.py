#!/usr/bin/env python
"""Test script to verify the TravelAI system works correctly"""
import sqlite3
import os
import sys

DB_PATH = "database/travel.db"

def test_database():
    """Test database connectivity and tables"""
    print("=" * 50)
    print("TESTING DATABASE")
    print("=" * 50)
    
    if not os.path.exists(DB_PATH):
        print("ERROR: Database file not found!")
        return False
    
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    
    # Get all tables
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cur.fetchall()
    print(f"\nTables found: {len(tables)}")
    for t in tables:
        print(f"  - {t[0]}")
    
    # Test destinations table
    try:
        cur.execute("SELECT COUNT(*) FROM destinations")
        count = cur.fetchone()[0]
        print(f"\nDestinations count: {count}")
    except Exception as e:
        print(f"ERROR with destinations: {e}")
    
    # Test users table
    try:
        cur.execute("SELECT COUNT(*) FROM users")
        count = cur.fetchone()[0]
        print(f"Users count: {count}")
    except Exception as e:
        print(f"ERROR with users: {e}")
    
    # Test hotels table
    try:
        cur.execute("SELECT COUNT(*) FROM hotels")
        count = cur.fetchone()[0]
        print(f"Hotels count: {count}")
    except Exception as e:
        print(f"ERROR with hotels: {e}")
    
    conn.close()
    return True

def test_app_imports():
    """Test if app.py can be imported"""
    print("\n" + "=" * 50)
    print("TESTING APP IMPORTS")
    print("=" * 50)
    
    try:
        # Add current directory to path
        sys.path.insert(0, os.getcwd())
        
        # Try importing Flask
        from flask import Flask
        print("Flask: OK")
        
        # Try importing other dependencies
        import werkzeug.security
        print("werkzeug: OK")
        
        import openai
        print("openai: OK")
        
        import itsdangerous
        print("itsdangerous: OK")
        
        return True
    except ImportError as e:
        print(f"Import error: {e}")
        return False

def test_app_routes():
    """Test if app routes can be loaded"""
    print("\n" + "=" * 50)
    print("TESTING APP ROUTES")
    print("=" * 50)
    
    try:
        sys.path.insert(0, os.getcwd())
        
        # Import the app
        import app as travel_app
        
        # Get all routes
        routes = []
        for rule in travel_app.app.url_map.iter_rules():
            routes.append(f"{rule.endpoint}: {rule.rule}")
        
        print(f"Total routes: {len(routes)}")
        print("\nMain routes:")
        for r in routes[:20]:
            print(f"  - {r}")
        
        return True
    except Exception as e:
        print(f"ERROR loading app: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_templates():
    """Test if templates exist"""
    print("\n" + "=" * 50)
    print("TESTING TEMPLATES")
    print("=" * 50)
    
    template_dir = "templates"
    if not os.path.exists(template_dir):
        print(f"ERROR: Templates directory not found!")
        return False
    
    templates = os.listdir(template_dir)
    print(f"Templates found: {len(templates)}")
    
    required_templates = [
        "index.html", "login.html", "register.html", "planner.html",
        "destinations.html", "destination_detail.html", "explore.html",
        "flights.html", "hotels.html", "cars.html", "packages.html"
    ]
    
    missing = []
    for t in required_templates:
        if t in templates:
            print(f"  ✓ {t}")
        else:
            print(f"  ✗ {t} - MISSING!")
            missing.append(t)
    
    return len(missing) == 0

if __name__ == "__main__":
    print("TravelAI System Test")
    print("=" * 50)
    
    results = []
    
    # Run tests
    results.append(("Database", test_database()))
    results.append(("App Imports", test_app_imports()))
    results.append(("Templates", test_templates()))
    results.append(("App Routes", test_app_routes()))
    
    print("\n" + "=" * 50)
    print("TEST RESULTS SUMMARY")
    print("=" * 50)
    
    all_passed = True
    for name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("ALL TESTS PASSED!")
    else:
        print("SOME TESTS FAILED - Please fix the issues above")
    print("=" * 50)

