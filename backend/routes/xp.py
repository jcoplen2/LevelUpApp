from flask import Blueprint, request, jsonify
from db import db
from models import XP, Habit

#create blueprint
bp = Blueprint('xp', __name__)

#route to add XP to a habit
@bp.post("/add")
def add_xp():  
    data = request.get_json()
    habit_id = data.get('habit_id')
    points = data.get('points', 0)
    
    if not habit_id or points <= 0:
        return jsonify({"error": "Invalid input"}), 400
    
    xp_entry = XP.query.filter_by(habit_id=habit_id).first()
    if xp_entry:
        xp_entry.points += points
    else:
        xp_entry = XP(habit_id=habit_id, points=points)
        db.session.add(xp_entry)
    
    db.session.commit()
    return jsonify({"message": "XP added", "total_points": xp_entry.points}), 200

#route to get XP for a habit
@bp.get("/habit/<int:habit_id>")
def get_xp(habit_id):
    xp_entry = XP.query.filter_by(habit_id=habit_id).first()
    if not xp_entry:
        return jsonify({"message": "No XP found for this habit"}), 404
    return jsonify({"habit_id": habit_id, "points": xp_entry.points}), 200

#route to set XP for a habit
@bp.put("/habit/<int:habit_id>/set")
def set_xp(habit_id):
    data = request.get_json()
    points = data.get('points')
    
    if points is None or points < 0:
        return jsonify({"error": "Invalid points value"}), 400
    
    xp_entry = XP.query.filter_by(habit_id=habit_id).first()
    if xp_entry:
        xp_entry.points = points
    else:
        xp_entry = XP(habit_id=habit_id, points=points)
        db.session.add(xp_entry)
    
    db.session.commit()
    return jsonify({"message": "XP set", "total_points": xp_entry.points}), 200

#route to reset XP for a habit
@bp.delete("/habit/<int:habit_id>/reset")
def reset_xp(habit_id):
    xp_entry = XP.query.filter_by(habit_id=habit_id).first()
    if not xp_entry:
        return jsonify({"message": "No XP found for this habit"}), 404
    
    xp_entry.points = 0
    db.session.commit()
    return jsonify({"message": "XP reset", "total_points": xp_entry.points}), 200

#route to get total XP across all habits for a user
@bp.get("/user/<int:user_id>/total")
def get_total_xp(user_id):
    total_xp = db.session.query(db.func.sum(XP.points)).join(Habit).filter(Habit.user_id == user_id).scalar() or 0
    return jsonify({"user_id": user_id, "total_xp": total_xp}), 200
