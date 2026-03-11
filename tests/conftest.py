import os
import tempfile
import pytest

from app import create_app
from app.extensions import db
from app.models import User, Habit


@pytest.fixture
def app():
    db_fd, db_path = tempfile.mkstemp()

    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret-key",
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "WTF_CSRF_ENABLED": False,  # useful if you add Flask-WTF later
    })

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

    os.close(db_fd)
    os.unlink(db_path)


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def runner(app):
    return app.test_cli_runner()


@pytest.fixture
def test_user(app):
    from werkzeug.security import generate_password_hash

    user = User(
        username="testuser",
        email="test@example.com",
        password_hash=generate_password_hash("Password123")
    )
    db.session.add(user)
    db.session.commit()
    return user


@pytest.fixture
def logged_in_client(client, test_user):
    client.post("/auth/login", data={
        "email": "test@example.com",
        "password": "Password123"
    }, follow_redirects=True)
    return client


@pytest.fixture
def sample_habit(app, test_user):
    habit = Habit(
        user_id=test_user.id,
        name="Drink Water",
        description="8 glasses",
        category="health",
        color="#22c55e",
        is_archived=False,
        sort_order=1
    )
    db.session.add(habit)
    db.session.commit()
    return habit