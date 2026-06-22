#!/usr/bin/env python
"""Test Flask routes using the test client"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.getcwd())

from app import app

def test_routes():
    """Test various routes using Flask test client"""
    client = app.test_client()
    
    print("=" * 50)
    print("TESTING FLASK ROUTES")
    print("=" * 50)
    
    # Test home page
    print("\n1. Testing Home Page (/)")
    response = client.get('/')
    print(f"   Status: {response.status_code}")
    print(f"   Content-Type: {response.content_type}")
    print(f"   Length: {len(response.data)} bytes")
    
    # Test login page
    print("\n2. Testing Login Page (/login)")
    response = client.get('/login')
    print(f"   Status: {response.status_code}")
    
    # Test register page
    print("\n3. Testing Register Page (/register)")
    response = client.get('/register')
    print(f"   Status: {response.status_code}")
    
    # Test explore page
    print("\n4. Testing Explore Page (/explore)")
    response = client.get('/explore')
    print(f"   Status: {response.status_code}")
    
    # Test API destinations (public)
    print("\n5. Testing API: /api/destinations")
    response = client.get('/api/destinations')
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        import json
        data = json.loads(response.data)
        print(f"   Destinations count: {len(data)}")
        if data:
            print(f"   Sample: {data[0]['name']}, {data[0]['state']}")
    
    # Test flights page
    print("\n6. Testing Flights Page (/flights)")
    response = client.get('/flights')
    print(f"   Status: {response.status_code}")
    
    # Test hotels page
    print("\n7. Testing Hotels Page (/hotels)")
    response = client.get('/hotels')
    print(f"   Status: {response.status_code}")
    
    # Test cars page
    print("\n8. Testing Cars Page (/cars)")
    response = client.get('/cars')
    print(f"   Status: {response.status_code}")
    
    # Test packages page
    print("\n9. Testing Packages Page (/packages)")
    response = client.get('/packages')
    print(f"   Status: {response.status_code}")
    
    # Test blog page
    print("\n10. Testing Blog Page (/blog)")
    response = client.get('/blog')
    print(f"   Status: {response.status_code}")
    
    # Test destinations page (requires login, should redirect)
    print("\n11. Testing Destinations Page (/destinations) - requires login")
    response = client.get('/destinations')
    print(f"   Status: {response.status_code} (should be 302 redirect to login)")
    
    # Test planner page (requires login)
    print("\n12. Testing Planner Page (/planner) - requires login")
    response = client.get('/planner')
    print(f"   Status: {response.status_code} (should be 302 redirect to login)")
    
    print("\n" + "=" * 50)
    print("ALL ROUTE TESTS COMPLETED!")
    print("=" * 50)

if __name__ == "__main__":
    test_routes()

