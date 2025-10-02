from flask import Blueprint, request, jsonify
from db import db
from models import Habit

#create blueprint
bp = Blueprint('habits', __name__)

#route to create a new habit
@bp.post("")
def create_habit():
    data = request.get_json()
    new_habit = Habit(title=data['title'], user_id=data['user_id'])
    db.session.add(new_habit)
    db.session.commit()
    return jsonify({"message": "Habit created", "habit": {"id": new_habit.id, "title": new_habit.title}}), 201

#route to log habit completion
@bp.post("/<int:habit_id>/complete")
def log_habit(habit_id):
    habit = Habit.query.get(habit_id)
    if not habit:
        return jsonify({"message": "Habit not found"}), 404
    # Here you would log the completion (e.g., create a HabitLog entry)
    return jsonify({"message": f"Habit {habit.title} marked as completed"}), 200

#route to get all habits for a user
@bp.get("/user/<int:user_id>")
def get_habits(user_id):
    habits = Habit.query.filter_by(user_id=user_id).all()
    habits_list = [{"id": habit.id, "title": habit.title} for habit in habits]
    return jsonify({"habits": habits_list}), 200

#route to delete a habit
@bp.delete("/<int:habit_id>")
def delete_habit(habit_id):
    habit = Habit.query.get(habit_id)
    if not habit:
        return jsonify({"message": "Habit not found"}), 404
    db.session.delete(habit)
    db.session.commit()
    return jsonify({"message": "Habit deleted"}), 200

#route to update a habit
@bp.put("/<int:habit_id>")
def update_habit(habit_id):
    data = request.get_json()
    habit = Habit.query.get(habit_id)
    if not habit:
        return jsonify({"message": "Habit not found"}), 404
    habit.title = data.get('title', habit.title)
    db.session.commit()
    return jsonify({"message": "Habit updated", "habit": {"id": habit.id, "title": habit.title}}), 200

