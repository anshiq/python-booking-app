import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_admin_movie_missing_fields():
    response = client.post("/admin/movie", json={})
    assert response.status_code == 422  # Validation error


def test_user_signup_missing_fields():
    response = client.post("/user/signup", json={})
    assert response.status_code == 422  # Validation error


def test_admin_theatre_missing_fields():
    response = client.post("/admin/theatre", json={})
    assert response.status_code == 422


def test_admin_screen_missing_fields():
    response = client.post("/admin/screen", json={})
    assert response.status_code == 422


def test_admin_show_missing_fields():
    response = client.post("/admin/show", json={})
    assert response.status_code == 422
