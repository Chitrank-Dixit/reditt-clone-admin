"""Serializers for Comments app."""

from rest_framework import serializers
from .models import Comment, CommentVote


class CommentSerializer(serializers.ModelSerializer):
    """Serializer for Comment model with nested replies."""
    author = serializers.ReadOnlyField(source="author.username")
    post = serializers.ReadOnlyField(source="post.title")
    parent = serializers.PrimaryKeyRelatedField(queryset=Comment.objects.all(), allow_null=True, required=False)
    
    class Meta:
        model = Comment
        fields = [
            "id",
            "content",
            "author",
            "post",
            "parent",
            "is_hidden",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "author", "post", "created_at", "updated_at"]


class CommentVoteSerializer(serializers.ModelSerializer):
    """Serializer for CommentVote model."""
    user = serializers.ReadOnlyField(source="user.username")
    comment = serializers.ReadOnlyField(source="comment.id")
    
    class Meta:
        model = CommentVote
        fields = ["id", "user", "comment", "value", "created_at"]
        read_only_fields = ["id", "user", "comment", "created_at"]
