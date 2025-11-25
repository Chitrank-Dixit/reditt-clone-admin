"""Integration tests for user API endpoints."""

import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.fixture
def auth_client(db):
    client = APIClient()
    user = User.objects.create_user(username="testuser", password="pass")
    # Assuming token auth not set up, we can use session auth via login
    client.force_authenticate(user=user)
    return client

@pytest.mark.django_db
def test_user_detail_and_update(auth_client):
    # Get current user details
    url = reverse('user-detail', args=[auth_client.handler._force_user.id])
    response = auth_client.get(url)
    assert response.status_code == 200
    assert response.data["username"] == "testuser"

    # Update profile (e.g., bio)
    update_url = reverse('userprofile-me')
    response = auth_client.patch(update_url, {"bio": "Updated bio"}, format="json")
    assert response.status_code == 200
    assert response.data["bio"] == "Updated bio"
