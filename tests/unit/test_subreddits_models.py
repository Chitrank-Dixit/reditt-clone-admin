"""Unit tests for subreddits models and serializers."""

import pytest
from django.contrib.auth import get_user_model
from apps.subreddits.models import Subreddit, SubredditMember
from apps.subreddits.serializers import SubredditSerializer, SubredditMemberSerializer

User = get_user_model()

@pytest.mark.django_db
def test_subreddit_creation_and_serializer():
    creator = User.objects.create_user(username="creator", password="pass")
    subreddit = Subreddit.objects.create(name="testsub", description="A test subreddit", creator=creator)
    assert subreddit.name == "testsub"
    assert subreddit.creator == creator
    serializer = SubredditSerializer(subreddit)
    data = serializer.data
    assert data["name"] == "testsub"
    assert data["creator"] == creator.username

@pytest.mark.django_db
def test_subreddit_member_creation_and_serializer():
    user = User.objects.create_user(username="member", password="pass")
    creator = User.objects.create_user(username="creator2", password="pass")
    subreddit = Subreddit.objects.create(name="sub2", creator=creator)
    member = SubredditMember.objects.create(user=user, subreddit=subreddit)
    serializer = SubredditMemberSerializer(member)
    data = serializer.data
    assert data["user"] == user.username
    assert data["subreddit"] == subreddit.name
