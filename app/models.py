from __future__ import annotations
from datetime import date, timedelta
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from .extensions import db


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    habits = db.relationship('Habit', backref='user', lazy=True, cascade='all, delete-orphan')

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)


class Habit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(50))
    color = db.Column(db.String(20), default='emerald')
    archived = db.Column(db.Boolean, default=False)
    position = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    reminders = db.relationship('Reminder', backref='habit', lazy=True, cascade='all, delete-orphan')
    checkins = db.relationship('HabitCheckin', backref='habit', lazy=True, cascade='all, delete-orphan')

    def is_completed_on(self, day: date) -> bool:
        return HabitCheckin.query.filter_by(habit_id=self.id, completed_on=day).first() is not None

    def current_streak(self) -> int:
        streak = 0
        cursor = date.today()
        if not self.is_completed_on(cursor):
            cursor = cursor - timedelta(days=1)
        while self.is_completed_on(cursor):
            streak += 1
            cursor -= timedelta(days=1)
        return streak

    def longest_streak(self) -> int:
        completed_days = sorted([c.completed_on for c in self.checkins])
        if not completed_days:
            return 0
        longest = 1
        current = 1
        for i in range(1, len(completed_days)):
            if completed_days[i] == completed_days[i - 1] + timedelta(days=1):
                current += 1
                longest = max(longest, current)
            elif completed_days[i] != completed_days[i - 1]:
                current = 1
        return longest

    def completion_percentage(self, days: int = 30) -> int:
        start = date.today() - timedelta(days=days - 1)
        completed = HabitCheckin.query.filter(
            HabitCheckin.habit_id == self.id,
            HabitCheckin.completed_on >= start,
            HabitCheckin.completed_on <= date.today(),
        ).count()
        return round((completed / days) * 100) if days else 0

    def heatmap_data(self, days: int = 140):
        start = date.today() - timedelta(days=days - 1)
        completed = {
            c.completed_on.isoformat(): 1
            for c in HabitCheckin.query.filter(
                HabitCheckin.habit_id == self.id,
                HabitCheckin.completed_on >= start,
            ).all()
        }
        data = []
        for offset in range(days):
            d = start + timedelta(days=offset)
            data.append({
                'date': d.isoformat(),
                'count': completed.get(d.isoformat(), 0)
            })
        return data

    def weekly_counts(self, weeks: int = 8):
        today = date.today()
        buckets = []
        for w in range(weeks - 1, -1, -1):
            end = today - timedelta(days=today.weekday()) - timedelta(weeks=w) + timedelta(days=6)
            start = end - timedelta(days=6)
            count = HabitCheckin.query.filter(
                HabitCheckin.habit_id == self.id,
                HabitCheckin.completed_on >= start,
                HabitCheckin.completed_on <= end,
            ).count()
            buckets.append({'label': start.strftime('%b %d'), 'count': count})
        return buckets


class HabitCheckin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    habit_id = db.Column(db.Integer, db.ForeignKey('habit.id'), nullable=False, index=True)
    completed_on = db.Column(db.Date, nullable=False, index=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    __table_args__ = (
        db.UniqueConstraint('habit_id', 'completed_on', name='uq_habit_completed_day'),
    )


class Reminder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    habit_id = db.Column(db.Integer, db.ForeignKey('habit.id'), nullable=False)
    frequency = db.Column(db.String(20), nullable=False, default='daily')
    weekdays = db.Column(db.String(30), default='')
    every_x_days = db.Column(db.Integer, nullable=True)
    time_of_day = db.Column(db.String(10), default='09:00')
    enabled = db.Column(db.Boolean, default=True)

class HabitCompletion(db.Model):
    __tablename__ = "habit_completions"

    id = db.Column(db.Integer, primary_key=True)
    habit_id = db.Column(db.Integer, db.ForeignKey("habit.id"), nullable=False)
    completed_on = db.Column(db.Date, nullable=False, default=date.today)

    habit = db.relationship("Habit", backref="completions")
