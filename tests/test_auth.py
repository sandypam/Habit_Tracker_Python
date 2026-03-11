from app.extensions import db
from app.models import User


def test_register_user(client, app):
    response = client.post("/auth/register", data={
        "username": "sandra",
        "email": "sandra@example.com",
        "password": "Password123",
        "confirm_password": "Password123"
    }, follow_redirects=True)

    assert response.status_code == 200

    with app.app_context():
        user = User.query.filter_by(email="sandra@example.com").first()
        assert user is not None
        assert user.username == "sandra"


def test_login_success(client, test_user):
    response = client.post("/auth/login", data={
        "email": "test@example.com",
        "password": "Password123"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Dashboard" in response.data or b"Today's Habits" in response.data


def test_login_failure(client, test_user):
    response = client.post("/auth/login", data={
        "email": "test@example.com",
        "password": "wrongpassword"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Invalid" in response.data or b"incorrect" in response.data.lower()


def test_protected_route_requires_login(client):
    response = client.get("/dashboard", follow_redirects=True)

    assert response.status_code == 200
    assert b"Login" in response.data