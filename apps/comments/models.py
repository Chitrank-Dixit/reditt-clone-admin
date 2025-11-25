"""Models for Comments app."""

from django.db import models
from django.conf import settings
from apps.posts.models import Post


class Comment(models.Model):
    """A comment on a post, optionally nested under another comment."""
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments"
    )
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    parent = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.CASCADE, related_name="replies"
    )
    is_hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        permissions = [
            ("hide_comment", "Can hide a comment"),
            ("unhide_comment", "Can unhide a comment"),
        ]

    def __str__(self):
        return f"Comment by {self.author.username} on {self.post.title}" 


class CommentVote(models.Model):
    """Vote on a comment (upvote/downvote)."""
    VOTE_CHOICES = ((1, "upvote"), (-1, "downvote"))
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comment_votes"
    )
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name="votes")
    value = models.SmallIntegerField(choices=VOTE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "comment")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} {self.get_value_display()} on comment {self.comment.id}"
