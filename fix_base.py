with open('templates/base.html', 'r') as f:
    content = f.read()

# Replace the admin condition
content = content.replace("{% if user == 'admin' %}", "")
content = content.replace("{% endif %}", "")

# Replace the script section  
old_script = """{% if user %}
    <script>
        // User is logged in - no restriction needed
    </script>
    {% else %}
    <script>
        // User is not logged in - add click handlers
        document.addEventListener('DOMContentLoaded', function() {
            var restrictedLinks = ['/planner', '/destinations', '/trip-history', '/packing-list', '/profile'];
            var navLinks = documentman.querySelectorAll('.nav-link');
            navLinks.forEach(function(link) {
                var href = link.getAttribute('href');
                if (href && restrictedLinks.indexOf(href) !== -1) {
                    link.addEventListener('click', function(event) {
                        event.preventDefault();
                        alert('Please login first to access this feature.');
                        window.location.href = '/login';
                    });
                }
            });
        });
    </script>
    {% endif %}"""

new_script = """<script>
    setTimeout(function() {
        var flashMessages = document.getElementById('flash-messages');
        if (flashMessages) {
            flashMessages.style.display = 'none';
        }
    }, 5000);
</script>"""

content = content.replace(old_script, new_script)

with open('templates/base.html', 'w') as f:
    f.write(content)

print('Fixed!')
