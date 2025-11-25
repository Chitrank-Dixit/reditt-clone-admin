"""Models for users app."""

from django.db import models
from django.conf import settings


class UserFollow(models.Model):
    """
    Model for user follow relationships.
    
    Allows users to follow other users.
    """
    
    follower = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="following",
        help_text="User who is following"
    )
    following = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="followers",
        help_text="User being followed"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = "user_follows"
        unique_together = ["follower", "following"]
        ordering = ["-created_at"]
        verbose_name = "User Follow"
        verbose_name_plural = "User Follows"
    
    def __str__(self):
        return f"{self.follower.username} follows {self.following.username}"
    
    def clean(self):
        """Validate that user cannot follow themselves."""
        from django.core.exceptions import ValidationError
        if self.follower == self.following:
            raise ValidationError("Users cannot follow themselves")
    
    def save(self, *args, **kwargs):
        """Override save to call clean."""
        self.clean()
        super().save(*args, **kwargs)


class UserProfile(models.Model):
    """
    Extended user profile information.
    
    Additional profile data beyond the User model.
    """
    
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        help_text="Associated user"
    )
    website = models.URLField(max_length=200, blank=True, help_text="Personal website")
    location = models.CharField(max_length=100, blank=True, help_text="User location")
    birth_date = models.DateField(null=True, blank=True, help_text="Date of birth")
    phone_number = models.CharField(max_length=20, blank=True, help_text="Phone number")
    
    # Social media links
    twitter_handle = models.CharField(max_length=50, blank=True, help_text="Twitter handle")
    github_username = models.CharField(max_length=50, blank=True, help_text="GitHub username")
    linkedin_url = models.URLField(max_length=200, blank=True, help_text="LinkedIn profile URL")
    
    # Privacy settings
    is_profile_public = models.BooleanField(default=True, help_text="Make profile public")
    show_email = models.BooleanField(default=False, help_text="Show email on profile")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = "user_profiles"
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
    
    def __str__(self):
        return f"Profile of {self.user.username}"
    
    @property
    def follower_count(self):
        """Get count of followers."""
        return self.user.followers.count()
    
    @property
    def following_count(self):
        """Get count of users being followed."""
        return self.user.following.count()
