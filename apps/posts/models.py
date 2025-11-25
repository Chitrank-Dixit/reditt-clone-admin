"""Models for Posts app."""

from django.db import models
from django.conf import settings
from apps.subreddits.models import Subreddit


class Post(models.Model):
    """A post within a subreddit."""
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts"
    )
    subreddit = models.ForeignKey(Subreddit, on_delete=models.CASCADE, related_name="posts")
    is_hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        permissions = [
            ("hide_post", "Can hide a post"),
            ("unhide_post", "Can unhide a post"),
        ]

    def __str__(self):
        return self.title


class PostVote(models.Model):
    """Vote on a post (upvote/downvote)."""
    VOTE_CHOICES = ((1, "upvote"), (-1, "downvote"))
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="post_votes"
    )
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="votes")
    value = models.SmallIntegerField(choices=VOTE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "post")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} {self.get_value_display()} {self.post.title}"
