"""Subreddits app configuration."""

from django.apps import AppConfig


class SubredditsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.subreddits"
    verbose_name = "Subreddits"
