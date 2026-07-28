# ruff: noqa: F403, F405

from .base import *

DEBUG = True
SECRET_KEY = env(
    "DJANGO_SECRET_KEY",
    default="unsafe-local-development-only-key",
)
ALLOWED_HOSTS = env_list(
    "DJANGO_ALLOWED_HOSTS",
    default="localhost,127.0.0.1,[::1]",
)

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
