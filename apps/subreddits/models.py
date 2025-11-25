"""Models for Subreddits app."""

from django.db import models
from django.conf import settings


class Subreddit(models.Model):
    """A subreddit (community) model."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    creator = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="created_subreddits"
    )
    is_hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        permissions = [
            ("hide_subreddit", "Can hide a subreddit"),
            ("unhide_subreddit", "Can unhide a subreddit"),
        ]

    def __str__(self):
        return self.name


class SubredditMember(models.Model):
    """Membership linking users to subreddits (join/leave)."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subreddit_memberships"
    )
    subreddit = models.ForeignKey(Subreddit, on_delete=models.CASCADE, related_name="members")
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "subreddit")
        ordering = ["-joined_at"]

    def __str__(self):
        return f"{self.user.username} → {self.subreddit.name}"
