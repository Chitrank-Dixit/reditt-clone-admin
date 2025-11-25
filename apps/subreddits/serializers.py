"""Serializers for Subreddits app."""

from rest_framework import serializers
from .models import Subreddit, SubredditMember


class SubredditSerializer(serializers.ModelSerializer):
    """Serializer for Subreddit model."""
    creator = serializers.ReadOnlyField(source="creator.username")
    
    class Meta:
        model = Subreddit
        fields = [
            "id",
            "name",
            "description",
            "creator",
            "is_hidden",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "creator", "created_at", "updated_at"]


class SubredditMemberSerializer(serializers.ModelSerializer):
    """Serializer for SubredditMember model."""
    user = serializers.ReadOnlyField(source="user.username")
    subreddit = serializers.ReadOnlyField(source="subreddit.name")
    
    class Meta:
        model = SubredditMember
        fields = ["id", "user", "subreddit", "joined_at"]
        read_only_fields = ["id", "user", "subreddit", "joined_at"]
