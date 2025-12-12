"""
Tests for authentication endpoints
"""
import pytest


def test_register_user(client):
    """Test user registration"""
    response = client.post(
        "/auth/register",
        json={
            "email": "newuser@test.com",
            "name": "New User",
            "password": "password123"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_register_duplicate_email(client):
    """Test registration with duplicate email fails"""
    # First registration
    client.post(
        "/auth/register",
        json={
            "email": "duplicate@test.com",
            "name": "User One",
            "password": "password123"
        }
    )
    
    # Second registration with same email
    response = client.post(
        "/auth/register",
        json={
            "email": "duplicate@test.com",
            "name": "User Two",
            "password": "password456"
        }
    )
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"].lower()


def test_login_success(client):
    """Test successful login"""
    # Register user
    client.post(
        "/auth/register",
        json={
            "email": "login@test.com",
            "name": "Login User",
            "password": "password123"
        }
    )
    
    # Login
    response = client.post(
        "/auth/login",
        json={
            "email": "login@test.com",
            "password": "password123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    """Test login with wrong password fails"""
    # Register user
    client.post(
        "/auth/register",
        json={
            "email": "wrongpwd@test.com",
            "name": "Test User",
            "password": "correct123"
        }
    )
    
    # Login with wrong password
    response = client.post(
        "/auth/login",
        json={
            "email": "wrongpwd@test.com",
            "password": "wrong123"
        }
    )
    assert response.status_code == 401


def test_login_nonexistent_user(client):
    """Test login with non-existent user fails"""
    response = client.post(
        "/auth/login",
        json={
            "email": "notexist@test.com",
            "password": "password123"
        }
    )
    assert response.status_code == 401


def test_get_current_user(client, user_token):
    """Test getting current user info"""
    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "user@test.com"
    assert data["name"] == "Test User"
    assert data["role"] == "user"


def test_unauthorized_access(client):
    """Test accessing protected endpoint without token fails"""
    response = client.get("/users/me")
    assert response.status_code == 403
