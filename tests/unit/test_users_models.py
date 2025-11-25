"""Unit tests for users models and serializers."""

import pytest
from django.contrib.auth import get_user_model
from apps.users.models import UserProfile, UserFollow
from apps.users.serializers import UserProfileSerializer, UserFollowSerializer

User = get_user_model()

@pytest.mark.django_db
def test_user_profile_creation():
    user = User.objects.create_user(username="profileuser", password="pass")
    profile = UserProfile.objects.create(user=user, bio="Test bio")
    assert profile.user == user
    assert profile.bio == "Test bio"

@pytest.mark.django_db
def test_user_profile_serializer():
    user = User.objects.create_user(username="seruser", password="pass")
    profile = UserProfile.objects.create(user=user, bio="Bio")
    serializer = UserProfileSerializer(profile)
    data = serializer.data
    assert data["user"] == user.id
    assert data["bio"] == "Bio"

@pytest.mark.django_db
def test_user_follow_creation_and_serializer():
    follower = User.objects.create_user(username="follower", password="pass")
    following = User.objects.create_user(username="following", password="pass")
    follow = UserFollow.objects.create(follower=follower, following=following)
    assert follow.follower == follower
    assert follow.following == following
    serializer = UserFollowSerializer(follow)
    data = serializer.data
    assert data["follower"] == follower.id
    assert data["following"] == following.id
