from app.extensions import db
from app.models import Habit, HabitCompletion


def test_create_habit(logged_in_client, app):
    response = logged_in_client.post("/habits/create", data={
        "name": "Read",
        "description": "Read 20 minutes",
        "category": "learning",
        "color": "#3b82f6"
    }, follow_redirects=True)

    assert response.status_code == 200

    with app.app_context():
        habit = Habit.query.filter_by(name="Read").first()
        assert habit is not None
        assert habit.category == "learning"


def test_archive_habit(logged_in_client, app, sample_habit):
    response = logged_in_client.post(f"/habits/{sample_habit.id}/archive", follow_redirects=True)
    assert response.status_code == 200

    with app.app_context():
        habit = Habit.query.get(sample_habit.id)
        assert habit.is_archived is True


def test_check_off_habit_for_today(logged_in_client, app, sample_habit):
    response = logged_in_client.post(f"/habits/{sample_habit.id}/check", follow_redirects=True)
    assert response.status_code == 200

    with app.app_context():
        completion = HabitCompletion.query.filter_by(habit_id=sample_habit.id).first()
        assert completion is not None


def test_cannot_duplicate_check_same_day(logged_in_client, app, sample_habit):
    logged_in_client.post(f"/habits/{sample_habit.id}/check", follow_redirects=True)
    logged_in_client.post(f"/habits/{sample_habit.id}/check", follow_redirects=True)

    with app.app_context():
        completions = HabitCompletion.query.filter_by(habit_id=sample_habit.id).all()
        assert len(completions) == 1