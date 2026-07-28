from django.apps import AppConfig


class CoreConfig(AppConfig):
    """Configuration for the shared foundation application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
