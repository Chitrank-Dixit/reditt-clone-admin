"""Admin configuration for users app."""

from django.contrib import admin
from .models import UserFollow, UserProfile


@admin.register(UserFollow)
class UserFollowAdmin(admin.ModelAdmin):
    """Admin interface for UserFollow model."""
    
    list_display = ["follower", "following", "created_at"]
    list_filter = ["created_at"]
    search_fields = ["follower__username", "following__username"]
    ordering = ["-created_at"]
    raw_id_fields = ["follower", "following"]


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """Admin interface for UserProfile model."""
    
    list_display = ["user", "location", "is_profile_public", "created_at"]
    list_filter = ["is_profile_public", "show_email", "created_at"]
    search_fields = ["user__username", "user__email", "location"]
    ordering = ["-created_at"]
    raw_id_fields = ["user"]
    
    fieldsets = [
        ("User", {"fields": ["user"]}),
        ("Personal Info", {"fields": ["website", "location", "birth_date", "phone_number"]}),
        ("Social Media", {"fields": ["twitter_handle", "github_username", "linkedin_url"]}),
        ("Privacy", {"fields": ["is_profile_public", "show_email"]}),
        ("Timestamps", {"fields": ["created_at", "updated_at"]}),
    ]
    
    readonly_fields = ["created_at", "updated_at"]
