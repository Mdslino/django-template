# ruff: noqa: F403, F405

from decouple import config
from django.core.exceptions import ImproperlyConfigured

from .base import *

DEBUG = False

if SECRET_KEY == 'django-insecure-development-only-change-me':
    raise ImproperlyConfigured('SECRET_KEY must be set in production.')

if ALLOWED_HOSTS == ['localhost', '127.0.0.1', '0.0.0.0']:
    raise ImproperlyConfigured('ALLOWED_HOSTS must be set in production.')

SECURE_SSL_REDIRECT = config('SECURE_SSL_REDIRECT', default=True, cast=bool)
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_HSTS_SECONDS = config('SECURE_HSTS_SECONDS', default=60, cast=int)
SECURE_HSTS_INCLUDE_SUBDOMAINS = config(
    'SECURE_HSTS_INCLUDE_SUBDOMAINS',
    default=True,
    cast=bool,
)
SECURE_HSTS_PRELOAD = config('SECURE_HSTS_PRELOAD', default=True, cast=bool)
SECURE_CONTENT_TYPE_NOSNIFF = True
SESSION_COOKIE_SECURE = config(
    'SESSION_COOKIE_SECURE',
    default=True,
    cast=bool,
)
CSRF_COOKIE_SECURE = config('CSRF_COOKIE_SECURE', default=True, cast=bool)
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = False
X_FRAME_OPTIONS = 'DENY'

INTERNAL_IPS = ['127.0.0.1']
