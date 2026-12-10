# Ex.06 Restuarant Website
## Date: 03-12-2026


## AIM:
To develop a static Resturant website to display the menu and services provided by the resturant.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in the given URL.

## PROGRAM:

    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>{% block title %}Spice Courtyard{% endblock %}</title>
      <link rel="stylesheet" href="{% static 'restaurant/css/style.css' %}">
    </head>
    <body>
      <header class="site-header">
    <div class="container">
      <h1 class="brand">Spice Courtyard</h1>
      <p class="tagline">Wood-Fired South Indian Kitchen &bull; Mylapore, Chennai</p>
    </div>
      </header>

      <nav class="site-nav" aria-label="Main navigation">
    <div class="container nav-links">
      <a href="{% url 'restaurant:home' %}" class="{% if active_page == 'home' %}active{% endif %}">Home</a>
      <a href="{% url 'restaurant:menu' %}" class="{% if active_page == 'menu' %}active{% endif %}">Menu</a>
      <a href="{% url 'restaurant:administration' %}" class="{% if active_page == 'administration' %}active{% endif %}">Administration</a>
      <a href="{% url 'restaurant:contact' %}" class="{% if active_page == 'contact' %}active{% endif %}">Contact Us</a>
    </div>
      </nav>

      <main class="container main-content">
   
      </main>

      <footer class="site-footer">
    <div class="container">
      <p>&copy; 2026 Spice Courtyard &bull; Designed by [Your Name]</p>
    </div>
      </footer>

      <script src="{% static 'restaurant/js/script.js' %}"></script>
    </body>
    </html>


## OUTPUT:
<img width="1917" height="1045" alt="Screenshot 2026-12-09 213516" src="https://github.com/user-attachments/assets/fbdc69c2-c2fe-4e4a-b30a-6a6b770c9c53" />


## RESULT:
The program for designing software company website using HTML and CSS is completed successfully.
