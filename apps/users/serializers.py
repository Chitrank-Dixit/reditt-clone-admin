"""Serializers for users app."""

from rest_framework import serializers
from apps.authentication.models import User
from .models import UserFollow, UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for UserProfile model."""
    
    follower_count = serializers.ReadOnlyField()
    following_count = serializers.ReadOnlyField()
    
    class Meta:
        model = UserProfile
        fields = [
            "id",
            "user",
            "website",
            "location",
            "birth_date",
            "phone_number",
            "twitter_handle",
            "github_username",
            "linkedin_url",
            "is_profile_public",
            "show_email",
            "follower_count",
            "following_count",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]


class UserDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer for User model with profile."""
    
    profile = UserProfileSerializer(read_only=True)
    follower_count = serializers.SerializerMethodField()
    following_count = serializers.SerializerMethodField()
    is_following = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "bio",
            "avatar",
            "is_admin",
            "is_blocked",
            "profile",
            "follower_count",
            "following_count",
            "is_following",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "is_blocked", "created_at", "updated_at"]
    
    def get_follower_count(self, obj):
        """Get follower count."""
        return obj.followers.count()
    
    def get_following_count(self, obj):
        """Get following count."""
        return obj.following.count()
    
    def get_is_following(self, obj):
        """Check if current user is following this user."""
        request = self.context.get("request")
        if request and request.user.is_authenticated:
            return UserFollow.objects.filter(
                follower=request.user,
                following=obj
            ).exists()
        return False


class UserFollowSerializer(serializers.ModelSerializer):
    """Serializer for UserFollow model."""
    
    follower_username = serializers.CharField(source="follower.username", read_only=True)
    following_username = serializers.CharField(source="following.username", read_only=True)
    
    class Meta:
        model = UserFollow
        fields = [
            "id",
            "follower",
            "following",
            "follower_username",
            "following_username",
            "created_at",
        ]
        read_only_fields = ["id", "follower", "created_at"]
    
    def validate(self, data):
        """Validate follow relationship."""
        follower = self.context["request"].user
        following = data.get("following")
        
        if follower == following:
            raise serializers.ValidationError("You cannot follow yourself")
        
        if UserFollow.objects.filter(follower=follower, following=following).exists():
            raise serializers.ValidationError("You are already following this user")
        
        return data


class BlockUserSerializer(serializers.Serializer):
    """Serializer for blocking/unblocking users."""
    
    user_id = serializers.IntegerField()
    block = serializers.BooleanField(default=True)
    
    def validate_user_id(self, value):
        """Validate user exists."""
        try:
            User.objects.get(id=value)
        except User.DoesNotExist:
            raise serializers.ValidationError("User does not exist")
        return value
