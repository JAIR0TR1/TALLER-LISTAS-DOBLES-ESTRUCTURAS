"""
routes.py
Flask API Routes — Controller Layer.
All REST endpoints consumed by the frontend.
"""

from flask import Blueprint, jsonify, request
from backend.game_tracker import GameTracker

api = Blueprint("api", __name__)

# Shared application-level tracker instance
tracker = GameTracker()


# ── GET /api/state ── full snapshot ──────────────
@api.route("/api/state", methods=["GET"])
def get_state():
    return jsonify(tracker.get_state())


# ── POST /api/view ── jump to match by index ─────
@api.route("/api/view", methods=["POST"])
def view_match():
    data = request.get_json()
    index = int(data.get("index", 0))
    match = tracker.view_match(index)
    if match:
        return jsonify({
            "success": True,
            "current": match,
            "current_index": tracker.get_current_index(),
            "has_prev": tracker.get_current_index() > 0,
            "has_next": tracker.get_current_index() < tracker.get_total() - 1,
        })
    return jsonify({"success": False, "error": "Invalid index"}), 400


# ── POST /api/next ── navigate forward ───────────
@api.route("/api/next", methods=["POST"])
def next_match():
    match = tracker.next_match()
    if match:
        idx = tracker.get_current_index()
        return jsonify({
            "success": True,
            "current": match,
            "current_index": idx,
            "has_prev": idx > 0,
            "has_next": idx < tracker.get_total() - 1,
        })
    return jsonify({"success": False, "error": "Already at last match"}), 400


# ── POST /api/prev ── navigate backward ──────────
@api.route("/api/prev", methods=["POST"])
def prev_match():
    match = tracker.prev_match()
    if match:
        idx = tracker.get_current_index()
        return jsonify({
            "success": True,
            "current": match,
            "current_index": idx,
            "has_prev": idx > 0,
            "has_next": idx < tracker.get_total() - 1,
        })
    return jsonify({"success": False, "error": "Already at first match"}), 400


# ── POST /api/match/add ── append new match ───────
@api.route("/api/match/add", methods=["POST"])
def add_match():
    data = request.get_json()
    match = tracker.add_match(data)
    return jsonify({"success": True, "match": match, "state": tracker.get_state()})


# ── POST /api/match/prepend ── prepend match ──────
@api.route("/api/match/prepend", methods=["POST"])
def prepend_match():
    data = request.get_json()
    match = tracker.prepend_match(data)
    return jsonify({"success": True, "match": match, "state": tracker.get_state()})


# ── POST /api/match/insert ── insert at index ─────
@api.route("/api/match/insert", methods=["POST"])
def insert_match():
    data = request.get_json()
    index = int(data.get("index", 0))
    match = tracker.insert_match(index, data)
    return jsonify({"success": True, "match": match, "state": tracker.get_state()})


# ── DELETE /api/match/<index> ── remove match ─────
@api.route("/api/match/<int:index>", methods=["DELETE"])
def remove_match(index):
    removed = tracker.remove_match(index)
    if removed is not None:
        return jsonify({"success": True, "removed": removed, "state": tracker.get_state()})
    return jsonify({"success": False, "error": "Could not remove"}), 400


# ── GET /api/search?q=game ── search by game name ─
@api.route("/api/search", methods=["GET"])
def search_match():
    query = request.args.get("q", "")
    index = tracker.search(query)
    if index >= 0:
        match = tracker.get_all()[index]
        tracker.view_match(index)
        return jsonify({"success": True, "index": index, "match": match, "state": tracker.get_state()})
    return jsonify({"success": False, "error": "Not found"}), 404


# ── GET /api/stats ── aggregate statistics ─────────
@api.route("/api/stats", methods=["GET"])
def get_stats():
    return jsonify(tracker.get_stats())
