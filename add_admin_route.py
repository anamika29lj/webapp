# Read the app.py file
with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# The new route to add
new_code = '''# ============== ADMIN LOGIN ==============
@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():
    """Admin login page"""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        
        # Check against admin credentials
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=?", (username,))
        user = cur.fetchone()
        conn.close()
        
        if user and check_password_hash(user["password"], password):
            # Set admin session
            session["user"] = username
            session["user_email"] = user["email"] if user["email"] else ""
            session["is_admin"] = True
            return redirect(url_for("admin"))
        else:
            return render_template("admin_login.html", error="Invalid admin credentials!")
    
    return render_template("admin_login.html")

'''

# Find and replace
old_text = "# ============== ADMIN PANEL ==============\n@app.route(\"/admin\")"
new_text = new_code + old_text

content = content.replace(old_text, new_text)

# Write back
with open('app.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Admin login route added!")
