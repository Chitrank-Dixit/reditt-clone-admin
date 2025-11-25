"""Authentication app models.

Defines a custom User model extending AbstractUser with additional fields and admin flags.
"""

from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Custom user model with extra fields for admin panel.
    
    - `bio`: optional user biography.
    - `avatar`: optional profile image URL.
    - `is_admin`: flag for admin users (separate from is_staff/superuser).
    - `is_blocked`: indicates if the user is blocked from the platform.
    """
    bio = models.TextField(blank=True, null=True)
    avatar = models.URLField(blank=True, null=True)
    is_admin = models.BooleanField(default=False)
    is_blocked = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        permissions = [
            ("block_user", "Can block a user"),
            ("unblock_user", "Can unblock a user"),
        ]

    def __str__(self):
        return self.username
