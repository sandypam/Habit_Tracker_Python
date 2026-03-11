from datetime import date, timedelta
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Habit, HabitCheckin

stats_bp = Blueprint('stats', __name__, url_prefix='/stats')


@stats_bp.route('/')
@login_required
def overview():
    habits = Habit.query.filter_by(user_id=current_user.id, archived=False).all()

    trend_labels = []
    trend_data = []
    for i in range(11, -1, -1):
        day = date.today() - timedelta(days=i)
        trend_labels.append(day.strftime('%b %d'))
        trend_data.append(
            HabitCheckin.query.join(Habit).filter(
                Habit.user_id == current_user.id,
                HabitCheckin.completed_on == day,
            ).count()
        )

    best_habits = sorted(
        [{'name': h.name, 'value': h.completion_percentage()} for h in habits],
        key=lambda x: x['value'],
        reverse=True,
    )[:5]

    weekly_summary = []
    for i in range(7, -1, -1):
        end = date.today() - timedelta(days=date.today().weekday()) - timedelta(weeks=i) + timedelta(days=6)
        start = end - timedelta(days=6)
        count = HabitCheckin.query.join(Habit).filter(
            Habit.user_id == current_user.id,
            HabitCheckin.completed_on >= start,
            HabitCheckin.completed_on <= end,
        ).count()
        weekly_summary.append({'label': start.strftime('%b %d'), 'value': count})

    monthly_summary = []
    current_month_start = date.today().replace(day=1)
    for _ in range(5, -1, -1):
        month_start = current_month_start
        for __ in range(_):
            month_start = (month_start - timedelta(days=1)).replace(day=1)
        next_month = (month_start.replace(day=28) + timedelta(days=4)).replace(day=1)
        count = HabitCheckin.query.join(Habit).filter(
            Habit.user_id == current_user.id,
            HabitCheckin.completed_on >= month_start,
            HabitCheckin.completed_on < next_month,
        ).count()
        monthly_summary.append({'label': month_start.strftime('%b %Y'), 'value': count})

    return render_template(
        'stats/overview.html',
        trend_labels=trend_labels,
        trend_data=trend_data,
        best_habits=best_habits,
        weekly_summary=weekly_summary,
        monthly_summary=monthly_summary,
    )
