import os
from pathlib import Path

# --- Base Directory ---
BASE_DIR = Path(__file__).resolve().parent.parent

# --- Security ---
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'django-insecure-x^t%b-ftq+wf^basl88^t7&pxpn@j)@!c6o(&+5m!^o8h8w0ui')
DEBUG = os.environ.get('DJANGO_DEBUG', 'True') == 'True'
ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', '*').split(',')

# --- Installed Apps ---
INSTALLED_APPS = [
    'jazzmin',  # Jazzmin admin theme
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'backend',  # your app
]

# --- Jazzmin Configuration ---
JAZZMIN_SETTINGS = {
    "site_title": "EventVerse Admin",
    "site_header": "EventVerse Dashboard",
    "site_brand": "EventVerse",
    "welcome_sign": "Welcome to EventVerse Admin Panel 👋",
    "copyright": "© 2025 EventVerse",

    # Brand logo (make sure this file exists inside backend/static/events/logo.png)
    "site_logo": "events/Logo.png",

    # Theme colors - Single color scheme (Blue theme)
    "primary_color": "#007bff",  # Primary blue
    "secondary_color": "#6c757d",  # Gray for secondary
    "accent_color": "#0056b3",  # Darker blue for accent

    # Top menu - Enhanced with more links
    "topmenu_links": [
        {"name": "Home", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "Dashboard", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"app": "backend"},  # Changed to 'backend' as per INSTALLED_APPS
        {"name": "EventVerse Website", "url": "/", "new_window": True},
        {"name": "Support", "url": "https://github.com/farridav/django-jazzmin", "new_window": True},
    ],

    # Sidebar - Enhanced
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": ["auth.group"],
    "order_with_respect_to": ["auth", "backend"],  # Order apps in sidebar

    # Icons - Expanded for better visual appeal
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user-shield",
        "auth.Group": "fas fa-users",
        "backend.EventCategory": "fas fa-tags",
        "backend.Event": "fas fa-calendar-alt",
        "backend.Registration": "fas fa-user-check",
        "backend.participants": "fas fa-users",
    },

    # UI tweaks - Enhanced for attractiveness
    "show_ui_builder": False,
    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {"auth.user": "collapsible"},
    "related_modal_active": True,  # Enable related modals for better UX
    "custom_css": "events/admin_custom.css",  # Add custom CSS for extra styling
    "custom_js": None,
    "use_google_fonts_cdn": True,  # Use Google Fonts for better typography
    "show_version": True,  # Show Django version
    "version": "1.0.0",
    "language_chooser": False,  # Disabled to avoid NoReverseMatch error
}

JAZZMIN_UI_TWEAKS = {
    "theme": "flatly",  # Changed to a lighter, more attractive theme
    "dark_mode_theme": "darkly",
    "navbar": "navbar-light bg-light",  # Lighter navbar for contrast
    "sidebar": "sidebar-light-primary",  # Lighter sidebar
    "footer_fixed": True,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": False,
    "accent": "accent-primary",
    "navbar_fixed": False,
    "layout_boxed": False,
    "sidebar_fixed": True,
    "sidebar_mini": False,
    "sidebar_collapse": False,
    "no_navbar_border": False,
}

# --- Middleware ---
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# --- URL Config ---
ROOT_URLCONF = 'event_management.urls'

# --- Templates ---
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # global templates folder
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# --- WSGI Application ---
WSGI_APPLICATION = 'event_management.wsgi.application'

# --- Database Configuration ---
import dj_database_url

DATABASES = {
    'default': dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
        ssl_require=True if os.environ.get('DATABASE_URL') else False
    )
}

# --- MySQL (for production / optional) ---
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': 'event_db',
#         'USER': 'root',
#         'PASSWORD': '',
#         'HOST': '127.0.0.1',
#         'PORT': '3306',
#         'OPTIONS': {
#             'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
#         },
#     }
# }

# --- Password Validators ---
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# --- Localization ---
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

# --- Static Files ---
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'backend' / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# WhiteNoise settings for production static files compression and caching (Django 4.2+)
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

# Media files (uploads)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'


# --- Default Auto Field ---
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- Redirects ---
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'home'
