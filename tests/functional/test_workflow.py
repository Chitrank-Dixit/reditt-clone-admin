"""Functional tests for core Reddit admin panel workflows."""

import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def create_user():
    def _create(username, password="pass123", is_admin=False):
        user = User.objects.create_user(username=username, password=password, is_admin=is_admin)
        return user
    return _create

@pytest.fixture
def auth_token(api_client, create_user):
    def _login(username, password="pass123"):
        user = create_user(username, password)
        # Assuming token endpoint returns token; using force_authenticate for simplicity
        api_client.force_authenticate(user=user)
        return user
    return _login

def test_full_workflow(api_client, auth_token):
    # Register and authenticate a regular user
    user = auth_token("alice")

    # Create a subreddit
    subreddit_url = reverse('subreddit-list')  # Assuming router basename 'subreddit'
    resp = api_client.post(subreddit_url, {"name": "testsub", "description": "Test subreddit"}, format="json")
    assert resp.status_code == 201
    subreddit_id = resp.data["id"]

    # Create a post in the subreddit
    post_url = reverse('post-list')
    resp = api_client.post(post_url, {
        "title": "Test Post",
        "content": "Hello World",
        "subreddit": subreddit_id,
    }, format="json")
    assert resp.status_code == 201
    post_id = resp.data["id"]

    # Add a comment to the post
    comment_url = reverse('comment-list')
    resp = api_client.post(comment_url, {
        "content": "Nice post!",
        "post": post_id,
    }, format="json")
    assert resp.status_code == 201
    comment_id = resp.data["id"]

    # Reply to the comment (nested comment)
    resp = api_client.post(comment_url, {
        "content": "Thanks!",
        "post": post_id,
        "parent": comment_id,
    }, format="json")
    assert resp.status_code == 201

    # Follow another user (create second user)
    other_user = User.objects.create_user(username="bob", password="pass123")
    follow_url = reverse('user-follow', args=[other_user.id])
    resp = api_client.post(follow_url)
    assert resp.status_code == 200

    # Admin hides the post
    admin = User.objects.create_user(username="admin", password="adminpass", is_admin=True, is_staff=True, is_superuser=True)
    api_client.force_authenticate(user=admin)
    hide_url = reverse('post-hide', args=[post_id])
    resp = api_client.post(hide_url)
    assert resp.status_code == 200
    # Verify post is hidden
    resp = api_client.get(reverse('post-detail', args=[post_id]))
    assert resp.status_code == 200
    assert resp.data["is_hidden"] is True
