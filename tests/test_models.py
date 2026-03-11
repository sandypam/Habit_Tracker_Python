from datetime import date, timedelta

from app.extensions import db
from app.models import Habit, HabitCompletion


def test_habit_can_be_archived(app, sample_habit):
    sample_habit.is_archived = True
    db.session.commit()

    updated = Habit.query.get(sample_habit.id)
    assert updated.is_archived is True


def test_completion_percentage_last_30_days(app, sample_habit):
    today = date.today()

    # complete 15 out of 30 days
    for i in range(15):
        completion = HabitCompletion(
            habit_id=sample_habit.id,
            completed_on=today - timedelta(days=i)
        )
        db.session.add(completion)

    db.session.commit()

    percent = sample_habit.completion_percentage_30_days()
    assert percent == 50


def test_current_streak(app, sample_habit):
    today = date.today()

    for i in range(5):
        db.session.add(HabitCompletion(
            habit_id=sample_habit.id,
            completed_on=today - timedelta(days=i)
        ))

    db.session.commit()

    assert sample_habit.current_streak() == 5