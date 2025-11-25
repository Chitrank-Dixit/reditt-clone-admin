"""Serializers for Posts app."""

from rest_framework import serializers
from .models import Post, PostVote
from apps.subreddits.serializers import SubredditSerializer


class PostSerializer(serializers.ModelSerializer):
    """Serializer for Post model."""
    author = serializers.ReadOnlyField(source="author.username")
    subreddit = SubredditSerializer(read_only=True)
    subreddit_id = serializers.PrimaryKeyRelatedField(
        queryset=Subreddit.objects.all(), write_only=True, source="subreddit"
    )
    
    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "content",
            "author",
            "subreddit",
            "subreddit_id",
            "is_hidden",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "author", "created_at", "updated_at"]


class PostVoteSerializer(serializers.ModelSerializer):
    """Serializer for PostVote model."""
    user = serializers.ReadOnlyField(source="user.username")
    post = serializers.ReadOnlyField(source="post.title")
    
    class Meta:
        model = PostVote
        fields = ["id", "user", "post", "value", "created_at"]
        read_only_fields = ["id", "user", "post", "created_at"]
