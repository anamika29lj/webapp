import sys
sys.path.insert(0, '.')
from app import app

client = app.test_client()

# Test all main routes
tests = [
    ('/', 'Home'),
    ('/login', 'Login'),
    ('/register', 'Register'),
    ('/explore', 'Explore'),
    ('/flights', 'Flights'),
    ('/hotels', 'Hotels'),
    ('/cars', 'Cars'),
    ('/packages', 'Packages'),
    ('/blog', 'Blog'),
    ('/api/destinations', 'API Destinations'),
    ('/destinations', 'Destinations (requires login)'),
    ('/planner', 'Planner (requires login)'),
]

print("="*50)
print("ROUTE TESTS")
print("="*50)

all_pass = True
for path, name in tests:
    resp = client.get(path)
    status = "OK" if resp.status_code in [200, 302] else "FAIL"
    if resp.status_code not in [200, 302]:
        all_pass = False
    print(f"{name:30} {resp.status_code} {status}")

print("="*50)
if all_pass:
    print("ALL TESTS PASSED!")
else:
    print("SOME TESTS FAILED!")
print("="*50)

