from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Habit, HabitCheckin, Reminder

habits_bp = Blueprint('habits', __name__, url_prefix='/habits')


@habits_bp.route('/')
@login_required
def index():
    active_habits = Habit.query.filter_by(user_id=current_user.id, archived=False).order_by(Habit.position, Habit.created_at).all()
    archived_habits = Habit.query.filter_by(user_id=current_user.id, archived=True).order_by(Habit.created_at.desc()).all()
    return render_template('habits/index.html', active_habits=active_habits, archived_habits=archived_habits)


@habits_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        habit = Habit(
            user_id=current_user.id,
            name=request.form.get('name', '').strip(),
            description=request.form.get('description', '').strip(),
            category=request.form.get('category', '').strip() or None,
            color=request.form.get('color', 'emerald'),
            position=Habit.query.filter_by(user_id=current_user.id).count(),
        )
        if not habit.name:
            flash('Habit name is required.', 'error')
            return render_template('habits/create.html')
        db.session.add(habit)
        db.session.flush()

        frequency = request.form.get('frequency', 'daily')
        reminder = Reminder(
            habit_id=habit.id,
            frequency=frequency,
            weekdays=','.join(request.form.getlist('weekdays')),
            every_x_days=int(request.form.get('every_x_days')) if request.form.get('every_x_days') else None,
            time_of_day=request.form.get('time_of_day', '09:00'),
        )
        db.session.add(reminder)
        db.session.commit()
        flash('Habit created.', 'success')
        return redirect(url_for('habits.index'))
    return render_template('habits/create.html')


@habits_bp.route('/<int:habit_id>')
@login_required
def detail(habit_id):
    habit = Habit.query.filter_by(id=habit_id, user_id=current_user.id).first_or_404()
    return render_template('habits/detail.html', habit=habit, heatmap=habit.heatmap_data())


@habits_bp.route('/<int:habit_id>/toggle', methods=['POST'])
@login_required
def toggle(habit_id):
    habit = Habit.query.filter_by(id=habit_id, user_id=current_user.id).first_or_404()
    target_date = date.fromisoformat(request.form.get('date', date.today().isoformat()))
    checkin = HabitCheckin.query.filter_by(habit_id=habit.id, completed_on=target_date).first()
    if checkin:
        db.session.delete(checkin)
        completed = False
    else:
        db.session.add(HabitCheckin(habit_id=habit.id, completed_on=target_date))
        completed = True
    db.session.commit()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({
            'completed': completed,
            'current_streak': habit.current_streak(),
            'longest_streak': habit.longest_streak(),
            'completion_percentage': habit.completion_percentage(),
        })
    return redirect(request.referrer or url_for('main.dashboard'))


@habits_bp.route('/<int:habit_id>/archive', methods=['POST'])
@login_required
def archive(habit_id):
    habit = Habit.query.filter_by(id=habit_id, user_id=current_user.id).first_or_404()
    habit.archived = True
    db.session.commit()
    flash('Habit archived.', 'success')
    return redirect(url_for('habits.index'))


@habits_bp.route('/<int:habit_id>/restore', methods=['POST'])
@login_required
def restore(habit_id):
    habit = Habit.query.filter_by(id=habit_id, user_id=current_user.id).first_or_404()
    habit.archived = False
    db.session.commit()
    flash('Habit restored.', 'success')
    return redirect(url_for('habits.index'))


@habits_bp.route('/reorder', methods=['POST'])
@login_required
def reorder():
    order = request.json.get('order', [])
    for index, habit_id in enumerate(order):
        habit = Habit.query.filter_by(id=habit_id, user_id=current_user.id).first()
        if habit:
            habit.position = index
    db.session.commit()
    return jsonify({'ok': True})
