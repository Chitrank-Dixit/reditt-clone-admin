"""Unit tests for posts models and serializers."""

import pytest
from django.contrib.auth import get_user_model
from apps.posts.models import Post, PostVote
from apps.posts.serializers import PostSerializer, PostVoteSerializer
from apps.subreddits.models import Subreddit

User = get_user_model()

@pytest.mark.django_db
def test_post_creation_and_serializer():
    user = User.objects.create_user(username="poster", password="pass")
    subreddit = Subreddit.objects.create(name="subpost", creator=user)
    post = Post.objects.create(title="Test Post", content="Content", author=user, subreddit=subreddit)
    assert post.title == "Test Post"
    serializer = PostSerializer(post)
    data = serializer.data
    assert data["title"] == "Test Post"
    assert data["author"] == user.username
    assert data["subreddit"]["name"] == "subpost"

@pytest.mark.django_db
def test_post_vote_creation_and_serializer():
    user = User.objects.create_user(username="voter", password="pass")
    subreddit = Subreddit.objects.create(name="subvote", creator=user)
    post = Post.objects.create(title="Vote Post", author=user, subreddit=subreddit)
    vote = PostVote.objects.create(user=user, post=post, value=1)
    serializer = PostVoteSerializer(vote)
    data = serializer.data
    assert data["user"] == user.username
    assert data["post"] == post.title
    assert data["value"] == 1
