"""Unit tests for authentication models and serializers."""

import pytest
from django.contrib.auth import get_user_model
from apps.authentication.models import User
from apps.authentication.serializers import UserSerializer, UserRegistrationSerializer

@pytest.mark.django_db
def test_user_creation():
    User = get_user_model()
    user = User.objects.create_user(username="testuser", email="test@example.com", password="password123")
    assert user.username == "testuser"
    assert user.email == "test@example.com"
    assert user.check_password("password123")

@pytest.mark.django_db
def test_user_serializer():
    User = get_user_model()
    user = User.objects.create_user(username="serializer", email="s@example.com", password="pass")
    serializer = UserSerializer(user)
    data = serializer.data
    assert data["username"] == "serializer"
    assert data["email"] == "s@example.com"
    # read‑only fields should be present
    assert "id" in data

@pytest.mark.django_db
def test_user_registration_serializer():
    data = {
        "username": "newuser",
        "email": "new@example.com",
        "password": "strongpass",
        "password_confirm": "strongpass",
    }
    serializer = UserRegistrationSerializer(data=data)
    assert serializer.is_valid()
    user = serializer.save()
    assert user.username == "newuser"
    assert user.check_password("strongpass")
