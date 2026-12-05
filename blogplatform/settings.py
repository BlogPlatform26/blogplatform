"""
Django settings for blogplatform project.

Ova verzija čita tajne podatke iz .env datoteke ili iz environment varijabli.
Prije online objave obavezno postavi DEBUG=False i popuni prave vrijednosti u .env.
"""

from pathlib import Path
import os


# ==========================================================
# PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent


# ==========================================================
# .env LOADER
# ==========================================================
# Ovo je jednostavan loader da ne moraš odmah instalirati dodatne pakete.
# U root projekta stavi .env datoteku:
# blogplatform/.env

def load_env_file(path):
    if not path.exists():
        return

    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()

        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")

        # Ne pregazi vrijednost ako je već postavljena na serveru.
        os.environ.setdefault(key, value)


load_env_file(BASE_DIR / ".env")


def env_bool(name, default=False):
    value = os.environ.get(name)

    if value is None:
        return default

    return value.strip().lower() in ("1", "true", "yes", "on")


def env_list(name, default=""):
    value = os.environ.get(name, default)

    if not value:
        return []

    return [item.strip() for item in value.split(",") if item.strip()]


def env_int(name, default):
    value = os.environ.get(name)

    if value is None or value == "":
        return default

    try:
        return int(value)
    except ValueError:
        return default


# ==========================================================
# BASIC SECURITY
# ==========================================================

DEBUG = env_bool("DEBUG", default=True)

SECRET_KEY = os.environ.get("SECRET_KEY")

if not SECRET_KEY:
    if DEBUG:
        # Samo za lokalni razvoj ako još nisi napravio .env.
        # Za produkciju ovo se NE SMIJE koristiti.
        SECRET_KEY = "django-insecure-local-development-key-change-me"
    else:
        raise RuntimeError("SECRET_KEY nije postavljen. Dodaj SECRET_KEY u .env ili environment varijable.")

ALLOWED_HOSTS = env_list("ALLOWED_HOSTS", default="127.0.0.1,localhost")

CSRF_TRUSTED_ORIGINS = env_list("CSRF_TRUSTED_ORIGINS")

SITE_URL = os.environ.get("SITE_URL", "http://127.0.0.1:8000")


# ==========================================================
# APPLICATIONS
# ==========================================================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "storages",

    "blog",
    "django_ckeditor_5",
]


MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "blogplatform.csp.ContentSecurityPolicyMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "blog.middleware.AccountStatusMiddleware",
    "blog.middleware.RankingAutoUpdateMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


ROOT_URLCONF = "blogplatform.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "blog.context_processors.notifications_data",
            ],
        },
    },
]

WSGI_APPLICATION = "blogplatform.wsgi.application"


# ==========================================================
# DATABASE
# ==========================================================
# Lokalno, bez DATABASE_URL, projekt ostaje na SQLite bazi:
#   db.sqlite3
#
# Na hostingu, ako postaviš DATABASE_URL, projekt može koristiti PostgreSQL.
# Primjer:
#   DATABASE_URL=postgresql://korisnik:lozinka@host:5432/naziv_baze
#
# Važno:
# - lokalno ne moraš ništa mijenjati
# - PostgreSQL pakete treba instalirati tek kad stvarno koristiš DATABASE_URL
def get_database_config():
    database_url = os.environ.get("DATABASE_URL", "").strip()

    if database_url:
        try:
            import dj_database_url
        except ImportError as exc:
            raise RuntimeError(
                "DATABASE_URL je postavljen, ali paket dj-database-url nije instaliran. "
                "Za PostgreSQL hosting instaliraj: python -m pip install dj-database-url psycopg[binary]"
            ) from exc

        return {
            "default": dj_database_url.parse(
                database_url,
                conn_max_age=env_int("DATABASE_CONN_MAX_AGE", 600),
                ssl_require=env_bool("DATABASE_SSL_REQUIRE", default=not DEBUG),
            )
        }

    return {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / os.environ.get("SQLITE_DB_NAME", "db.sqlite3"),
        }
    }


DATABASES = get_database_config()

# ==========================================================
# PASSWORD HASHING / VALIDATION
# ==========================================================

# Argon2 je jači algoritam za spremanje lozinki.
# Potrebno je instalirati paket: pip install argon2-cffi
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
    "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
    "django.contrib.auth.hashers.ScryptPasswordHasher",
]

PASSWORD_MIN_LENGTH = env_int("PASSWORD_MIN_LENGTH", 10)

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {
            "min_length": PASSWORD_MIN_LENGTH,
        },
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# ==========================================================
# CKEDITOR
# ==========================================================

CKEDITOR_5_CUSTOM_CSS = "blog/css/ckeditor5-custom.css"

CKEDITOR_5_CONFIGS = {'default': {'toolbar': {'items': ['heading',
                                   '|',
                                   'fontFamily',
                                   'fontSize',
                                   'fontColor',
                                   'fontBackgroundColor',
                                   '|',
                                   'bold',
                                   'italic',
                                   'underline',
                                   'strikethrough',
                                   'removeFormat',
                                   '|',
                                   'alignment',
                                   '|',
                                   'bulletedList',
                                   'numberedList',
                                   'outdent',
                                   'indent',
                                   '|',
                                   'link',
                                   'blockQuote',
                                   '|',
                                   'undo',
                                   'redo'],
                         'shouldNotGroupWhenFull': True},
             'heading': {'options': [{'model': 'paragraph', 'title': 'Obican tekst', 'class': 'ck-heading_paragraph'},
                                     {'model': 'heading2',
                                      'view': 'h2',
                                      'title': 'Naslov',
                                      'class': 'ck-heading_heading2'},
                                     {'model': 'heading3',
                                      'view': 'h3',
                                      'title': 'Podnaslov',
                                      'class': 'ck-heading_heading3'},
                                     {'model': 'heading4',
                                      'view': 'h4',
                                      'title': 'Manji podnaslov',
                                      'class': 'ck-heading_heading4'}]},
             'fontFamily': {'options': ['Arial, Helvetica, sans-serif',
                                        'Georgia, serif',
                                        'Times New Roman, Times, serif',
                                        'Verdana, Geneva, sans-serif',
                                        'Trebuchet MS, Helvetica, sans-serif',
                                        'Courier New, Courier, monospace'],
                            'supportAllValues': True},
             'fontSize': {'options': ['12px', '14px', '15px', '16px', '18px', '20px', '24px', '28px', '32px'],
                          'supportAllValues': True},
             'fontColor': {'columns': 6,
                           'colors': [{'color': 'hsl(0, 0%, 0%)', 'label': 'Crna'},
                                      {'color': 'hsl(0, 0%, 35%)', 'label': 'Siva'},
                                      {'color': 'hsl(0, 75%, 45%)', 'label': 'Crvena'},
                                      {'color': 'hsl(30, 90%, 45%)', 'label': 'Naran?asta'},
                                      {'color': 'hsl(45, 90%, 40%)', 'label': '?uta'},
                                      {'color': 'hsl(120, 45%, 35%)', 'label': 'Zelena'},
                                      {'color': 'hsl(200, 80%, 40%)', 'label': 'Plava'},
                                      {'color': 'hsl(260, 70%, 50%)', 'label': 'Ljubi?asta'},
                                      {'color': 'hsl(330, 70%, 45%)', 'label': 'Roza'},
                                      {'color': 'hsl(20, 50%, 35%)', 'label': 'Sme?a'}]},
             'fontBackgroundColor': {'columns': 6,
                                     'colors': [{'color': 'hsl(0, 0%, 100%)', 'label': 'Bijela'},
                                                {'color': 'hsl(0, 0%, 90%)', 'label': 'Svijetlo siva'},
                                                {'color': 'hsl(0, 100%, 90%)', 'label': 'Svijetlo crvena'},
                                                {'color': 'hsl(40, 100%, 88%)', 'label': 'Svijetlo ?uta'},
                                                {'color': 'hsl(120, 60%, 88%)', 'label': 'Svijetlo zelena'},
                                                {'color': 'hsl(200, 90%, 90%)', 'label': 'Svijetlo plava'},
                                                {'color': 'hsl(260, 90%, 92%)', 'label': 'Svijetlo ljubi?asta'},
                                                {'color': 'hsl(330, 90%, 92%)', 'label': 'Svijetlo roza'}]},
             'alignment': {'options': ['left', 'center', 'right', 'justify']},
             'list': {'properties': {'styles': True, 'startIndex': True, 'reversed': True}},
             'link': {'addTargetToExternalLinks': True, 'defaultProtocol': 'https://'},
             'htmlSupport': {'allow': [{'name': 'p', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'span', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'div', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'h2', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'h3', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'h4', 'styles': True, 'classes': True, 'attributes': True}]},
             'lineHeight': {'options': [1, 1.15, 1.5, 2, 2.5, 3]}},
 'minimal': {'toolbar': {'items': ['heading',
                                   '|',
                                   'fontFamily',
                                   'fontSize',
                                   'fontColor',
                                   'fontBackgroundColor',
                                   '|',
                                   'bold',
                                   'italic',
                                   'underline',
                                   'strikethrough',
                                   'removeFormat',
                                   '|',
                                   'alignment',
                                   '|',
                                   'bulletedList',
                                   'numberedList',
                                   'outdent',
                                   'indent',
                                   '|',
                                   'link',
                                   'blockQuote',
                                   '|',
                                   'undo',
                                   'redo'],
                         'shouldNotGroupWhenFull': True},
             'heading': {'options': [{'model': 'paragraph', 'title': 'Obican tekst', 'class': 'ck-heading_paragraph'},
                                     {'model': 'heading2',
                                      'view': 'h2',
                                      'title': 'Naslov',
                                      'class': 'ck-heading_heading2'},
                                     {'model': 'heading3',
                                      'view': 'h3',
                                      'title': 'Podnaslov',
                                      'class': 'ck-heading_heading3'},
                                     {'model': 'heading4',
                                      'view': 'h4',
                                      'title': 'Manji podnaslov',
                                      'class': 'ck-heading_heading4'}]},
             'fontFamily': {'options': ['Arial, Helvetica, sans-serif',
                                        'Georgia, serif',
                                        'Times New Roman, Times, serif',
                                        'Verdana, Geneva, sans-serif',
                                        'Trebuchet MS, Helvetica, sans-serif',
                                        'Courier New, Courier, monospace'],
                            'supportAllValues': True},
             'fontSize': {'options': ['12px', '14px', '15px', '16px', '18px', '20px', '24px', '28px', '32px'],
                          'supportAllValues': True},
             'fontColor': {'columns': 6,
                           'colors': [{'color': 'hsl(0, 0%, 0%)', 'label': 'Crna'},
                                      {'color': 'hsl(0, 0%, 35%)', 'label': 'Siva'},
                                      {'color': 'hsl(0, 75%, 45%)', 'label': 'Crvena'},
                                      {'color': 'hsl(30, 90%, 45%)', 'label': 'Naran?asta'},
                                      {'color': 'hsl(45, 90%, 40%)', 'label': '?uta'},
                                      {'color': 'hsl(120, 45%, 35%)', 'label': 'Zelena'},
                                      {'color': 'hsl(200, 80%, 40%)', 'label': 'Plava'},
                                      {'color': 'hsl(260, 70%, 50%)', 'label': 'Ljubi?asta'},
                                      {'color': 'hsl(330, 70%, 45%)', 'label': 'Roza'},
                                      {'color': 'hsl(20, 50%, 35%)', 'label': 'Sme?a'}]},
             'fontBackgroundColor': {'columns': 6,
                                     'colors': [{'color': 'hsl(0, 0%, 100%)', 'label': 'Bijela'},
                                                {'color': 'hsl(0, 0%, 90%)', 'label': 'Svijetlo siva'},
                                                {'color': 'hsl(0, 100%, 90%)', 'label': 'Svijetlo crvena'},
                                                {'color': 'hsl(40, 100%, 88%)', 'label': 'Svijetlo ?uta'},
                                                {'color': 'hsl(120, 60%, 88%)', 'label': 'Svijetlo zelena'},
                                                {'color': 'hsl(200, 90%, 90%)', 'label': 'Svijetlo plava'},
                                                {'color': 'hsl(260, 90%, 92%)', 'label': 'Svijetlo ljubi?asta'},
                                                {'color': 'hsl(330, 90%, 92%)', 'label': 'Svijetlo roza'}]},
             'alignment': {'options': ['left', 'center', 'right', 'justify']},
             'list': {'properties': {'styles': True, 'startIndex': True, 'reversed': True}},
             'link': {'addTargetToExternalLinks': True, 'defaultProtocol': 'https://'},
             'htmlSupport': {'allow': [{'name': 'p', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'span', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'div', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'h2', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'h3', 'styles': True, 'classes': True, 'attributes': True},
                                       {'name': 'h4', 'styles': True, 'classes': True, 'attributes': True}]},
             'lineHeight': {'options': [1, 1.15, 1.5, 2, 2.5, 3]}}}

CKEDITOR_5_FILE_UPLOAD_PERMISSION = "staff"

# ==========================================================
# INTERNATIONALIZATION
# ==========================================================

LANGUAGE_CODE = "hr"

TIME_ZONE = "Europe/Zagreb"

USE_I18N = True

USE_TZ = True


# ==========================================================
# LOGIN / LOGOUT
# ==========================================================

LOGIN_URL = "/login/"
LOGOUT_REDIRECT_URL = "/"
LOGIN_REDIRECT_URL = "/"

PASSWORD_RESET_TIMEOUT = env_int("PASSWORD_RESET_TIMEOUT", 3600)

# Zaštita login forme od brute-force pokušaja.
# Zadano: 5 krivih pokušaja u 10 minuta, zatim blokada 10 minuta.
LOGIN_MAX_ATTEMPTS = env_int("LOGIN_MAX_ATTEMPTS", 5)
LOGIN_RATE_LIMIT_WINDOW_SECONDS = env_int("LOGIN_RATE_LIMIT_WINDOW_SECONDS", 600)
LOGIN_LOCKOUT_SECONDS = env_int("LOGIN_LOCKOUT_SECONDS", 600)

# Ograničenje registracije protiv spama/botova.
# Zadano: 5 pokušaja registracije u 1 sat, zatim blokada 1 sat.
REGISTRATION_MAX_ATTEMPTS = env_int("REGISTRATION_MAX_ATTEMPTS", 5)
REGISTRATION_RATE_LIMIT_WINDOW_SECONDS = env_int("REGISTRATION_RATE_LIMIT_WINDOW_SECONDS", 3600)
REGISTRATION_LOCKOUT_SECONDS = env_int("REGISTRATION_LOCKOUT_SECONDS", 3600)

# Ograničenje ponovnog slanja aktivacijskog/potvrdnog emaila.
# Zadano: 3 ponovna slanja u 15 minuta, zatim blokada 15 minuta.
RESEND_EMAIL_MAX_ATTEMPTS = env_int("RESEND_EMAIL_MAX_ATTEMPTS", 3)
RESEND_EMAIL_RATE_LIMIT_WINDOW_SECONDS = env_int("RESEND_EMAIL_RATE_LIMIT_WINDOW_SECONDS", 900)
RESEND_EMAIL_LOCKOUT_SECONDS = env_int("RESEND_EMAIL_LOCKOUT_SECONDS", 900)

# Ograničenje komentara protiv spama.
# Zadano: 5 komentara u 1 minutu, zatim blokada 5 minuta.
COMMENT_MAX_ATTEMPTS = env_int("COMMENT_MAX_ATTEMPTS", 5)
COMMENT_RATE_LIMIT_WINDOW_SECONDS = env_int("COMMENT_RATE_LIMIT_WINDOW_SECONDS", 60)
COMMENT_LOCKOUT_SECONDS = env_int("COMMENT_LOCKOUT_SECONDS", 300)
COMMENT_DUPLICATE_WINDOW_SECONDS = env_int("COMMENT_DUPLICATE_WINDOW_SECONDS", 120)
COMMENT_LOCKOUT_LEVEL_SECONDS = os.environ.get(
    "COMMENT_LOCKOUT_LEVEL_SECONDS",
    "300,1800,7200,86400,259200,604800",
)
COMMENT_VIOLATION_RESET_SECONDS = env_int("COMMENT_VIOLATION_RESET_SECONDS", 604800)

# Cloudflare Turnstile za zaštitu registracije od botova.
# Lokalno može ostati False. U produkciji stavi True i popuni ključeve.
TURNSTILE_ENABLED = env_bool("TURNSTILE_ENABLED", False)
TURNSTILE_SITE_KEY = os.environ.get("TURNSTILE_SITE_KEY", "")
TURNSTILE_SECRET_KEY = os.environ.get("TURNSTILE_SECRET_KEY", "")


# ==========================================================
# EMAIL
# ==========================================================

EMAIL_BACKEND = os.environ.get(
    "EMAIL_BACKEND",
    "django.core.mail.backends.smtp.EmailBackend",
)

EMAIL_HOST = os.environ.get("EMAIL_HOST", "smtp.gmail.com")
EMAIL_PORT = env_int("EMAIL_PORT", 587)
EMAIL_USE_TLS = env_bool("EMAIL_USE_TLS", default=True)

EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "")

EMAIL_TIMEOUT = env_int("EMAIL_TIMEOUT", 30)

DEFAULT_FROM_EMAIL = os.environ.get(
    "DEFAULT_FROM_EMAIL",
    EMAIL_HOST_USER or "webmaster@localhost",
)

SERVER_EMAIL = os.environ.get("SERVER_EMAIL", DEFAULT_FROM_EMAIL)

BUG_REPORT_EMAIL = os.environ.get(
    "BUG_REPORT_EMAIL",
    DEFAULT_FROM_EMAIL,
)


# ==========================================================
# STATIC / MEDIA
# ==========================================================

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

USE_SPACES = env_bool("USE_SPACES", default=False)

if USE_SPACES:
    AWS_ACCESS_KEY_ID = os.environ.get("SPACES_ACCESS_KEY_ID", "")
    AWS_SECRET_ACCESS_KEY = os.environ.get("SPACES_SECRET_ACCESS_KEY", "")
    AWS_STORAGE_BUCKET_NAME = os.environ.get("SPACES_BUCKET_NAME", "")
    AWS_S3_REGION_NAME = os.environ.get("SPACES_REGION", "fra1")
    AWS_S3_ENDPOINT_URL = os.environ.get(
        "SPACES_ENDPOINT_URL",
        f"https://{AWS_S3_REGION_NAME}.digitaloceanspaces.com",
    )

    AWS_S3_CUSTOM_DOMAIN = os.environ.get(
        "SPACES_CUSTOM_DOMAIN",
        f"{AWS_STORAGE_BUCKET_NAME}.{AWS_S3_REGION_NAME}.digitaloceanspaces.com",
    )

    AWS_DEFAULT_ACL = "public-read"
    AWS_QUERYSTRING_AUTH = False
    AWS_S3_FILE_OVERWRITE = False

    MEDIA_URL = f"https://{AWS_S3_CUSTOM_DOMAIN}/"

    STORAGES = {
        "default": {
            "BACKEND": "storages.backends.s3.S3Storage",
        },
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    }


# ==========================================================
# UPLOAD LIMITS
# ==========================================================
# Ovo ne mijenja tvoj validator od 2 MB za slike, nego dodatno štiti zahtjeve.

DATA_UPLOAD_MAX_MEMORY_SIZE = env_int("DATA_UPLOAD_MAX_MEMORY_SIZE", 5 * 1024 * 1024)
FILE_UPLOAD_MAX_MEMORY_SIZE = env_int("FILE_UPLOAD_MAX_MEMORY_SIZE", 5 * 1024 * 1024)
MAX_VIDEO_UPLOAD_SIZE_MB = env_int("MAX_VIDEO_UPLOAD_SIZE_MB", 25)


# ==========================================================
# SECURITY SETTINGS
# ==========================================================

IS_PRODUCTION = not DEBUG

# Cookie zaštita
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = os.environ.get("SESSION_COOKIE_SAMESITE", "Lax")
CSRF_COOKIE_SAMESITE = os.environ.get("CSRF_COOKIE_SAMESITE", "Lax")

# JavaScriptu obično ne treba čitati CSRF cookie jer koristiš Django forme.
# Ako kasnije radiš fetch/AJAX, ovo možda treba prilagoditi.
CSRF_COOKIE_HTTPONLY = env_bool("CSRF_COOKIE_HTTPONLY", default=False)

# Header zaštita
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = os.environ.get(
    "SECURE_REFERRER_POLICY",
    "strict-origin-when-cross-origin",
)

X_FRAME_OPTIONS = os.environ.get(
    "X_FRAME_OPTIONS",
    "DENY" if IS_PRODUCTION else "SAMEORIGIN",
)

# ==========================================================
# CONTENT SECURITY POLICY (CSP)
# ==========================================================
# Prvo koristimo report-only način. To znači da browser samo prijavi
# što bi CSP blokirao, ali stranica se ne bi trebala pokvariti.
# Kasnije, kad sve testiramo, CSP_REPORT_ONLY se može postaviti na False.
CSP_ENABLED = env_bool("CSP_ENABLED", default=True)
CSP_REPORT_ONLY = env_bool("CSP_REPORT_ONLY", default=True)

CSP_DIRECTIVES = {
    "default-src": ["'self'"],
    "script-src": [
        "'self'",
        "'unsafe-inline'",
        "'unsafe-eval'",
        "https://cdn.jsdelivr.net",
        "https://cdnjs.cloudflare.com",
        "https://unpkg.com",
        "https://challenges.cloudflare.com",
    ],
    "style-src": [
        "'self'",
        "'unsafe-inline'",
        "https://cdn.jsdelivr.net",
        "https://cdnjs.cloudflare.com",
        "https://unpkg.com",
        "https://fonts.googleapis.com",
    ],
    "img-src": ["'self'", "data:", "blob:", "https:"],
    "font-src": [
        "'self'",
        "data:",
        "https://cdn.jsdelivr.net",
        "https://cdnjs.cloudflare.com",
        "https://fonts.gstatic.com",
    ],
    "connect-src": ["'self'", "https://challenges.cloudflare.com"],
    "media-src": ["'self'", "data:", "blob:"],
    "frame-src": ["'self'", "https://challenges.cloudflare.com"],
    "worker-src": ["'self'", "blob:"],
    "object-src": ["'none'"],
    "base-uri": ["'self'"],
    "form-action": ["'self'"],
    "frame-ancestors": ["'self'"],
}

if USE_SPACES:
    CSP_DIRECTIVES["media-src"].append(f"https://{AWS_S3_CUSTOM_DOMAIN}")

# HTTPS produkcijske postavke
if IS_PRODUCTION:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

    SECURE_SSL_REDIRECT = env_bool("SECURE_SSL_REDIRECT", default=True)

    SECURE_HSTS_SECONDS = env_int("SECURE_HSTS_SECONDS", 31536000)
    SECURE_HSTS_INCLUDE_SUBDOMAINS = env_bool("SECURE_HSTS_INCLUDE_SUBDOMAINS", default=True)
    SECURE_HSTS_PRELOAD = env_bool("SECURE_HSTS_PRELOAD", default=True)

    # Uključi samo ako hosting/proxy šalje X-Forwarded-Proto header.
    if env_bool("USE_X_FORWARDED_PROTO", default=False):
        SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

else:
    SESSION_COOKIE_SECURE = False
    CSRF_COOKIE_SECURE = False

    SECURE_SSL_REDIRECT = False

    SECURE_HSTS_SECONDS = 0
    SECURE_HSTS_INCLUDE_SUBDOMAINS = False
    SECURE_HSTS_PRELOAD = False


# ==========================================================
# DEFAULTS
# ==========================================================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
