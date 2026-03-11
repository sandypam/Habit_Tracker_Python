from datetime import date, timedelta
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Habit, HabitCheckin

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def home():
    return render_template('main/home.html')


@main_bp.route('/dashboard')
@login_required
def dashboard():
    today = date.today()
    active_habits = Habit.query.filter_by(user_id=current_user.id, archived=False).order_by(Habit.position, Habit.created_at).all()
    completed_today = sum(1 for habit in active_habits if habit.is_completed_on(today))
    progress = round((completed_today / len(active_habits)) * 100) if active_habits else 0

    week_start = today - timedelta(days=today.weekday())
    weekly_overview = []
    for i in range(7):
        day = week_start + timedelta(days=i)
        count = HabitCheckin.query.join(Habit).filter(
            Habit.user_id == current_user.id,
            Habit.archived == False,
            HabitCheckin.completed_on == day,
        ).count()
        weekly_overview.append({'label': day.strftime('%a'), 'count': count})

    return render_template(
        'main/dashboard.html',
        habits=active_habits,
        progress=progress,
        completed_today=completed_today,
        total_habits=len(active_habits),
        weekly_overview=weekly_overview,
        today=today,
    )
