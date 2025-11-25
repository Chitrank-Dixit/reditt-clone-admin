"""Integration tests for authentication API endpoints."""

import pytest
from django.urls import reverse
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_register_and_login():
    client = APIClient()
    register_url = reverse('auth-register')
    login_url = reverse('auth-login')

    # Register a new user
    register_data = {
        "username": "inttestuser",
        "email": "inttest@example.com",
        "password": "strongpass123",
        "password_confirm": "strongpass123",
    }
    response = client.post(register_url, register_data, format="json")
    assert response.status_code == 201
    assert response.data["username"] == "inttestuser"

    # Login with the newly created user
    login_data = {"username": "inttestuser", "password": "strongpass123"}
    response = client.post(login_url, login_data, format="json")
    assert response.status_code == 200
    # Expect token or user data; adjust based on serializer
    assert "username" in response.data
