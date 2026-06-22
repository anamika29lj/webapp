from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from functools import wraps
from itsdangerous import URLSafeTimedSerializer

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or ""

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "travel.db")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Email configuration - UPDATE THESE WITH YOUR REAL VALUES
EMAIL_ENABLED = os.environ.get("EMAIL_ENABLED", "false").lower() == "true"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USER = "your_email@gmail.com"  # Replace with your Gmail
EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD", "")

# Token serializer for email verification
serializer = URLSafeTimedSerializer(app.secret_key)

def send_email(to_email, subject, body):
    """Send email to user"""
    if not EMAIL_ENABLED:
        print(f"Email would be sent to {to_email}: {subject}")
        return True
    
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_USER
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'html'))
        
        server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASSWORD)
        server.sendmail(EMAIL_USER, to_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def generate_verification_token(email):
    """Generate verification token for email"""
    return serializer.dumps(email, salt='email-confirm')

def verify_token(token, expiration=3600):
    """Verify email verification token"""
    try:
        email = serializer.loads(token, salt='email-confirm', max_age=expiration)
        return email
    except Exception:
        return None

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            flash('Please login first to access this feature.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ============== HOME ==============
@app.route("/")
def home():
    user = session.get("user")
    if user:
        return redirect(url_for("planner"))
    return redirect(url_for("login"))

# ============== EMAIL VERIFICATION ==============
@app.route("/verify/<token>")
def verify_email(token):
    email = verify_token(token)
    if email:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("UPDATE users SET is_verified=1 WHERE email=?", (email,))
        conn.commit()
        conn.close()
        flash('Email verified successfully! You can now login.', 'success')
        return redirect(url_for('login'))
    else:
        flash('Verification link is invalid or expired.', 'error')
        return redirect(url_for('login'))

# ============== DESTINATIONS (Login Required) ==============
@app.route("/destinations")
@login_required
def destinations():
    conn = get_db()
    cur = conn.cursor()
    search = request.args.get("search", "")
    
    if search:
        search_term = f"%{search}%"
        cur.execute("SELECT * FROM destinations WHERE name LIKE ? OR description LIKE ? OR state LIKE ? ORDER BY rating DESC", 
                   (search_term, search_term, search_term))
    else:
        cur.execute("SELECT * FROM destinations ORDER BY rating DESC")
    
    destinations = cur.fetchall()
    conn.close()
    
    user = session.get("user")
    user_email = session.get("user_email", "")
    return render_template("destinations.html", user=user, destinations=destinations, search=search, user_email=user_email)

# ============== DESTINATION DETAIL ==============
@app.route("/destination/<int:dest_id>")
@login_required
def destination_detail(dest_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM destinations WHERE id=?", (dest_id,))
    destination = cur.fetchone()
    if not destination:
        conn.close()
        return "Destination not found", 404
    
    user_budget = session.get('trip_budget', 0)
    cur.execute("SELECT * FROM hotels WHERE destination_id=? ORDER BY price_per_night", (dest_id,))
    hotels = cur.fetchall()
    cur.execute("SELECT * FROM activities WHERE destination_id=? ORDER BY cost", (dest_id,))
    activities = cur.fetchall()
    cur.execute("SELECT * FROM travel_tips WHERE destination_id=?", (dest_id,))
    tips = cur.fetchall()
    cur.execute("SELECT * FROM destinations WHERE category=? AND id!=? LIMIT 4", (destination['category'], dest_id))
    similar = cur.fetchall()
    conn.close()
    
    user = session.get("user")
    user_email = session.get("user_email", "")
    return render_template("destination_detail.html", user=user, destination=destination,
                         hotels=hotels, activities=activities, tips=tips, similar=similar,
                         user_budget=user_budget, user_email=user_email)

# ============== PLANNER (Login Required) ==============
@app.route("/planner")
@login_required
def planner():
    user = session.get("user")
    user_email = session.get("user_email", "")
    return render_template("planner.html", user=user, user_email=user_email)

@app.route("/api/suggest-trip", methods=["POST"])
@login_required
def suggest_trip():
    data = request.json
    budget = data.get("budget", 10000)
    duration = data.get("duration", 3)
    interest = data.get("interest", "mountain")
    
    conn = get_db()
    cur = conn.cursor()
    interest_lower = interest.lower()
    category_map = {"adventure": "natural"}
    db_category = category_map.get(interest_lower, interest_lower)
    
    cur.execute("""SELECT * FROM destinations WHERE LOWER(category) = ? OR LOWER(category) LIKE ? ORDER BY rating DESC LIMIT 10""", 
               (db_category, f"%{db_category}%"))
    suggestions = cur.fetchall()
    conn.close()
    
    recommendations = []
    for dest in suggestions:
        total = dest['cost_per_day'] * duration + 5000
        recommendations.append({
            'id': dest['id'], 'name': dest['name'], 'state': dest['state'],
            'category': dest['category'], 'rating': dest['rating'], 'image_url': dest['image_url'],
            'best_season': dest['best_season'], 'temperature': dest['temperature'],
            'daily_cost': dest['cost_per_day'], 'estimated_cost': total,
            'within_budget': total <= budget, 'description': dest['description'][:100] + '...',
            'attractions': dest['attractions'][:80] + '...'
        })
    
    recommendations.sort(key=lambda x: (not x['within_budget'], -x['rating']))
    session['trip_budget'] = budget
    session['trip_duration'] = duration
    return jsonify({'status': 'success', 'recommendations': recommendations[:5], 'message': f'Found {len(recommendations[:5])} destinations!'})

# ============== API ENDPOINTS ==============
@app.route("/api/destinations")
def api_destinations():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, name, state, category, rating, image_url FROM destinations ORDER BY name")
    destinations = cur.fetchall()
    conn.close()
    return jsonify([dict(d) for d in destinations])

@app.route("/api/hotels/<int:dest_id>")
def get_hotels(dest_id):
    conn = get_db()
    cur = conn.cursor()
    min_price = request.args.get("min", 0, type=int)
    max_price = request.args.get("max", 100000, type=int)
    budget = request.args.get("budget", 0, type=int)
    if budget > 0 and max_price >= 100000:
        max_price = int(budget * 0.3)
    cur.execute("SELECT * FROM hotels WHERE destination_id=? AND price_per_night BETWEEN ? AND ? ORDER BY price_per_night ASC, rating DESC",
               (dest_id, min_price, max_price))
    hotels = cur.fetchall()
    conn.close()
    return jsonify([dict(h) for h in hotels])

@app.route("/api/activities/<int:dest_id>")
def get_activities(dest_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM activities WHERE destination_id=? ORDER BY cost", (dest_id,))
    activities = cur.fetchall()
    conn.close()
    return jsonify([dict(a) for a in activities])

@app.route("/api/emergency/<int:dest_id>")
def get_emergency(dest_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM emergency_contacts WHERE destination_id=?", (dest_id,))
    contacts = cur.fetchall()
    conn.close()
    return jsonify([dict(c) for c in contacts])

@app.route("/api/transport/<int:dest_id>")
def get_transport(dest_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM transport WHERE destination_id=?", (dest_id,))
    transport = cur.fetchall()
    conn.close()
    return jsonify([dict(t) for t in transport])

@app.route("/api/food/<int:dest_id>")
def get_food(dest_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM food_cuisine WHERE destination_id=? AND must_try=1", (dest_id,))
    food = cur.fetchall()
    conn.close()
    return jsonify([dict(f) for f in food])

@app.route("/api/reviews/<int:dest_id>")
def get_reviews(dest_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT r.*, u.username FROM reviews r LEFT JOIN users u ON r.user_id = u.id WHERE r.destination_id=? ORDER BY r.created_at DESC", (dest_id,))
    reviews = cur.fetchall()
    conn.close()
    return jsonify([dict(r) for r in reviews])

@app.route("/api/reviews/<int:dest_id>", methods=["POST"])
@login_required
def add_review(dest_id):
    user = session.get("user")
    data = request.json
    rating = data.get("rating", 5)
    review_text = data.get("review_text", "")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("INSERT INTO reviews (destination_id, user_id, username, rating, review_text) VALUES (?, ?, ?, ?, ?)",
               (dest_id, user_id, user, rating, review_text))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Review added!"})

# ============== AUTH ==============
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")
        
        if not username or not email or not password:
            return render_template("register.html", error="All fields required!")
        
        if password != confirm:
            return render_template("register.html", error="Passwords don't match!")
        
        if len(password) < 6:
            return render_template("register.html", error="Password must be at least 6+ characters!")
        
        try:
            conn = get_db()
            cur = conn.cursor()
            # Add is_verified column default 0
            cur.execute("INSERT INTO users (username, email, password, is_verified) VALUES (?, ?, ?, 0)",
                       (username, email, generate_password_hash(password)))
            conn.commit()
            
            # Send verification email
            token = generate_verification_token(email)
            verify_url = url_for('verify_email', token=token, _external=True)
            
            email_subject = "Verify your Email - TravelAI"
            email_body = f"""
            <html>
            <body style="font-family: Arial, sans-serif; padding: 20px;">
                <h2 style="color: #1a998c;">Welcome to TravelAI, {username}!</h2>
                <p>Thank you for registering. Please verify your email to activate your account.</p>
                <p><a href="{verify_url}" style="background: #1a998c; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px;">Verify Email</a></p>
                <p>Or copy this link: {verify_url}</p>
                <p>This link expires in 1 hour.</p>
                <br>
                <p>Best Regards,<br>The TravelAI Team</p>
            </body>
            </html>
            """
            send_email(email, email_subject, email_body)
            conn.close()
            
            flash('Registration successful! Please check your email to verify your account.', 'success')
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            return render_template("register.html", error="Username or Email already exists!")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=?", (username,))
        user = cur.fetchone()
        conn.close()
        
        if user and check_password_hash(user["password"], password):
            # Email verification check DISABLED - all users can login without verification
            # user_dict = dict(user)
            # is_verified = user_dict.get("is_verified", 1)
            # if is_verified == 0:
            #     return render_template("login.html", error="Please verify your email first. Check your inbox!")
            
            session["user"] = username
            session["user_email"] = user["email"] if user["email"] else ""
            return redirect(url_for("planner"))
        return render_template("login.html", error="Invalid credentials!")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    session.pop("user_email", None)
    return redirect(url_for("home"))

# ============== FAVORITES (Login Required) ==============
@app.route("/favorites")
@login_required
def favorites_page():
    user = session.get("user")
    user_email = session.get("user_email", "")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return redirect(url_for("login"))
    user_id = user_row[0]
    cur.execute("SELECT d.*, f.id as fav_id FROM favorites f JOIN destinations d ON f.destination_id = d.id WHERE f.user_id = ?", (user_id,))
    favorites = cur.fetchall()
    conn.close()
    return render_template("favorites.html", user=user, favorites=favorites, user_email=user_email)

@app.route("/api/favorites", methods=["GET"])
@login_required
def get_favorites():
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("SELECT d.*, f.id as fav_id FROM favorites f JOIN destinations d ON f.destination_id = d.id WHERE f.user_id = ?", (user_id,))
    favorites = cur.fetchall()
    conn.close()
    return jsonify([dict(f) for f in favorites])

@app.route("/api/favorites/<int:dest_id>", methods=["POST"])
@login_required
def add_favorite(dest_id):
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, email FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    user_email = user_row[1] if user_row[1] else ""
    cur.execute("SELECT id, name FROM destinations WHERE id=?", (dest_id,))
    dest = cur.fetchone()
    if not dest:
        conn.close()
        return jsonify({"error": "Destination not found"}), 404
    cur.execute("SELECT id FROM favorites WHERE user_id=? AND destination_id=?", (user_id, dest_id))
    if cur.fetchone():
        conn.close()
        return jsonify({"status": "info", "message": "Already in favorites", "already_favorited": True})
    try:
        cur.execute("INSERT INTO favorites (user_id, destination_id) VALUES (?, ?)", (user_id, dest_id))
        conn.commit()
        conn.close()
        return jsonify({"status": "success", "message": "Added to favorites!", "already_favorited": False})
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({"status": "info", "message": "Already in favorites"})

@app.route("/api/favorites/<int:dest_id>", methods=["DELETE"])
@login_required
def remove_favorite(dest_id):
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("DELETE FROM favorites WHERE user_id=? AND destination_id=?", (user_id, dest_id))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Removed from favorites!"})

@app.route("/api/favorites/check/<int:dest_id>", methods=["GET"])
@login_required
def check_favorite(dest_id):
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"is_favorite": False})
    user_id = user_row[0]
    cur.execute("SELECT id FROM favorites WHERE user_id=? AND destination_id=?", (user_id, dest_id))
    is_favorite = cur.fetchone() is not None
    conn.close()
    return jsonify({"is_favorite": is_favorite})

# ============== ITINERARY (Login Required) ==============
@app.route("/api/itinerary/<int:dest_id>")
@login_required
def get_itinerary(dest_id):
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("SELECT * FROM itineraries WHERE user_id=? AND destination_id=? ORDER BY day_number, activity_time", (user_id, dest_id))
    itinerary = cur.fetchall()
    conn.close()
    return jsonify([dict(i) for i in itinerary])

@app.route("/api/itinerary/<int:dest_id>", methods=["POST"])
@login_required
def add_itinerary(dest_id):
    user = session.get("user")
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("INSERT INTO itineraries (user_id, destination_id, day_number, activity_name, activity_time, activity_description) VALUES (?, ?, ?, ?, ?, ?)",
               (user_id, dest_id, data.get("day_number", 1), data.get("activity_name", ""), data.get("activity_time", ""), data.get("activity_description", "")))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Activity added!"})

@app.route("/api/itinerary/<int:dest_id>/<int:activity_id>", methods=["DELETE"])
@login_required
def delete_itinerary(dest_id, activity_id):
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("DELETE FROM itineraries WHERE id=? AND user_id=?", (activity_id, user_id))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Activity removed!"})

# ============== TRIP HISTORY (Login Required) ==============
@app.route("/trip-history")
@login_required
def trip_history():
    user = session.get("user")
    user_email = session.get("user_email", "")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return redirect(url_for("login"))
    user_id = user_row[0]
    today = datetime.now().strftime("%Y-%m-%d")
    cur.execute("SELECT th.*, d.name, d.state, d.image_url, d.rating FROM trip_history th JOIN destinations d ON th.destination_id = d.id WHERE th.user_id = ? AND th.visit_date <= ? ORDER BY th.visit_date DESC", (user_id, today))
    trips = cur.fetchall()
    conn.close()
    return render_template("trip_history.html", user=user, trips=trips, user_email=user_email)

@app.route("/api/trip-history", methods=["POST"])
@login_required
def add_trip_history():
    user = session.get("user")
    data = request.json
    
    # Validate input
    if not data.get("destination_id") or not data.get("visit_date"):
        return jsonify({"error": "Destination and date are required"}), 400
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    
    try:
        cur.execute("INSERT INTO trip_history (user_id, destination_id, visit_date, notes) VALUES (?, ?, ?, ?)",
                   (user_id, data.get("destination_id"), data.get("visit_date"), data.get("notes", "")))
        conn.commit()
        conn.close()
        return jsonify({"status": "success", "message": "Trip added to history!"})
    except Exception as e:
        conn.close()
        return jsonify({"error": str(e)}), 500

@app.route("/api/trip-history/<int:trip_id>", methods=["DELETE"])
@login_required
def delete_trip_history(trip_id):
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("DELETE FROM trip_history WHERE id=? AND user_id=?", (trip_id, user_id))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Trip deleted!"})

# ============== PACKING LIST (Login Required) ==============
@app.route("/packing-list")
@login_required
def packing_list():
    user = session.get("user")
    user_email = session.get("user_email", "")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return redirect(url_for("login"))
    user_id = user_row[0]
    cur.execute("SELECT pl.*, d.name as dest_name FROM packing_lists pl LEFT JOIN destinations d ON pl.destination_id = d.id WHERE pl.user_id = ? ORDER BY pl.created_at DESC", (user_id,))
    packing_lists = cur.fetchall()
    conn.close()
    return render_template("packing_list.html", user=user, packing_lists=packing_lists, user_email=user_email)

@app.route("/api/packing-list", methods=["POST"])
@login_required
def generate_packing_list():
    user = session.get("user")
    data = request.json
    dest_id = data.get("destination_id")
    trip_type = data.get("trip_type", "general")
    
    packing_items = {
        "general": ["Clothes", "Toiletries", "Medications", "Phone charger", "Camera", "Sunglasses", "Hat", "Shoes"],
        "adventure": ["Hiking boots", "Rain jacket", "First aid kit", "Flashlight", "Water bottle", "Backpack", "Trekking poles", "Sunscreen"],
        "beach": ["Swimsuit", "Sunscreen", "Beach towel", "Flip flops", "Sunglasses", "Beach bag", "Hat", "Snorkeling gear"],
        "business": ["Laptop", "Business cards", "Formal clothes", "Notebook", "Pen", "Phone charger", "Power bank"],
        "family": ["Clothes for all", "Toys/games for kids", "Snacks", "Stroller", "Diapers/wipes", "First aid kit", "Camera"],
    }
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    items = ",".join(packing_items.get(trip_type, packing_items["general"]))
    cur.execute("INSERT INTO packing_lists (user_id, destination_id, trip_type, items) VALUES (?, ?, ?, ?)",
               (user_id, dest_id, trip_type, items))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Packing list generated!", "items": packing_items.get(trip_type, packing_items["general"])})

@app.route("/api/packing-list/<int:list_id>", methods=["DELETE"])
@login_required
def delete_packing_list(list_id):
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("DELETE FROM packing_lists WHERE id=? AND user_id=?", (list_id, user_id))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Packing list deleted!"})

@app.route("/api/packing-list/<int:list_id>/custom", methods=["POST"])
def add_custom_item(list_id):
    user = session.get("user")
    if not user:
        return jsonify({"error": "Please login first"}), 401
    data = request.json
    new_item = data.get("item", "")
    if not new_item:
        return jsonify({"error": "Item is required"}), 400
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, custom_items FROM packing_lists WHERE id=? AND user_id=(SELECT id FROM users WHERE username=?)", (list_id, user))
    row = cur.fetchone()
    if not row:
        conn.close()
        return jsonify({"error": "List not found"}), 404
    current_items = row[1] or ""
    updated_items = current_items + "," + new_item if current_items else new_item
    cur.execute("UPDATE packing_lists SET custom_items=? WHERE id=?", (updated_items, list_id))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Item added!"})

# ============== BLOG ==============
@app.route("/blog")
def blog():
    user = session.get("user")
    user_email = session.get("user_email", "")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM blog_posts ORDER BY created_at DESC")
    posts = cur.fetchall()
    conn.close()
    return render_template("blog.html", user=user, posts=posts, user_email=user_email)

@app.route("/blog/<int:post_id>")
def blog_post(post_id):
    user = session.get("user")
    user_email = session.get("user_email", "")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM blog_posts WHERE id=?", (post_id,))
    post = cur.fetchone()
    conn.close()
    if not post:
        return "Post not found", 404
    return render_template("blog_post.html", user=user, post=post, user_email=user_email)

@app.route("/api/blog", methods=["POST"])
@login_required
def create_blog_post():
    user = session.get("user")
    if request.content_type and 'multipart/form-data' in request.content_type:
        title = request.form.get("title", "")
        category = request.form.get("category", "Travel")
        content = request.form.get("content", "")
        image_url = ""
        if 'image' in request.files:
            file = request.files['image']
            if file.filename:
                filename = f"{datetime.now().timestamp()}_{file.filename}"
                file.save(os.path.join(UPLOAD_FOLDER, filename))
                image_url = f"/static/uploads/{filename}"
        if not image_url and request.form.get("image_url"):
            image_url = request.form.get("image_url")
    else:
        data = request.json or {}
        title = data.get("title", "")
        category = data.get("category", "Travel")
        content = data.get("content", "")
        image_url = data.get("image_url", "")
    
    if not title or not content:
        return jsonify({"error": "Title and content are required"}), 400
    
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("INSERT INTO blog_posts (user_id, author, title, category, content, image_url) VALUES (?, ?, ?, ?, ?, ?)",
               (user_id, user, title, category, content, image_url))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Blog post created!", "success": True})

@app.route("/api/blog/<int:post_id>", methods=["DELETE"])
@login_required
def delete_blog_post(post_id):
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("SELECT user_id FROM blog_posts WHERE id=?", (post_id,))
    post = cur.fetchone()
    if not post:
        conn.close()
        return jsonify({"error": "Post not found"}), 404
    if post[0] != user_id:
        conn.close()
        return jsonify({"error": "You can only delete your own posts"}), 403
    cur.execute("DELETE FROM blog_posts WHERE id=?", (post_id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Post deleted!"})

# ============== PROFILE (Login Required) ==============
@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    user = session.get("user")
    user_email = session.get("user_email", "")
    conn = get_db()
    cur = conn.cursor()
    
    if request.method == "POST":
        new_email = request.form.get("email", "").strip()
        
        if new_email:
            cur.execute("UPDATE users SET email=? WHERE username=?", (new_email, user))
            session["user_email"] = new_email
            conn.commit()
            
            # Send confirmation email
            email_subject = "Profile Updated - TravelAI"
            email_body = f"<h2>Hi {user},</h2><p>Your profile has been updated successfully!</p>"
            send_email(new_email, email_subject, email_body)
        
        conn.close()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for("profile"))
    
    cur.execute("SELECT id, username, email, created_at FROM users WHERE username=?", (user,))
    user_data = cur.fetchone()
    conn.close()
    return render_template("profile.html", user=user, user_data=user_data, user_email=user_email)

# ============== PRICE ALERTS (Login Required) ==============
@app.route("/api/price-alerts", methods=["GET"])
@login_required
def get_price_alerts():
    user = session.get("user")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("SELECT pa.*, d.name, d.state, d.cost_per_day, d.image_url FROM price_alerts pa JOIN destinations d ON pa.destination_id = d.id WHERE pa.user_id = ? AND pa.is_active = 1", (user_id,))
    alerts = cur.fetchall()
    conn.close()
    return jsonify([dict(a) for a in alerts])

@app.route("/api/price-alerts", methods=["POST"])
@login_required
def add_price_alert():
    user = session.get("user")
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE username=?", (user,))
    user_row = cur.fetchone()
    if not user_row:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    user_id = user_row[0]
    cur.execute("INSERT INTO price_alerts (user_id, destination_id, target_price) VALUES (?, ?, ?)",
               (user_id, data.get("destination_id"), data.get("target_price")))
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "Price alert added!"})

# ============== ERROR HANDLERS ==============
@app.errorhandler(404)
def error_404(e):
    return render_template("404.html"), 404

@app.errorhandler(500)
def error_500(e):
    return render_template("500.html"), 500

# ============== RUN ==============
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000)
