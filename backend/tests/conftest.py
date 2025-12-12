"""
Integration tests for Library Management System API

Run with: pytest tests/
"""
import pytest
from starlette.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

# Test database URL
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database dependency for testing"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function")
def client():
    """Create test client and database"""
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as test_client:
        yield test_client
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def admin_token(client):
    """Register admin user and return auth token"""
    response = client.post(
        "/auth/register",
        json={
            "email": "admin@test.com",
            "name": "Admin User",
            "password": "admin123",
            "role": "admin"
        }
    )
    assert response.status_code == 201
    return response.json()["access_token"]


@pytest.fixture(scope="function")
def user_token(client):
    """Register regular user and return auth token"""
    response = client.post(
        "/auth/register",
        json={
            "email": "user@test.com",
            "name": "Test User",
            "password": "user123"
        }
    )
    assert response.status_code == 201
    return response.json()["access_token"]


def test_health_check(client):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "Library Management System API" in response.json()["message"]
