from __future__ import annotations

from flask import jsonify, request
from flask_socketio import emit, join_room

from app import socketio
from app.core.game_store import create_game, get_game, list_games
from app.utils.exceptions import InvalidMoveError, NotYourTurnError

from . import api_bp


def _socketio_instance():
    return socketio


def _emit_move_error(message: str):
    sid = request.headers.get("X-Socket-Id")
    if sid:
        _socketio_instance().emit("move_error", {"error": message}, to=sid)


@socketio.on("join")
def handle_join(data):
    game_id = data.get("game_id") if isinstance(data, dict) else None
    if not game_id:
        emit("move_error", {"error": "game_id is required"})
        return
    join_room(game_id)
    emit("join", {"game_id": game_id})


@api_bp.post("/games")
def create_game_route():
    payload = request.get_json(silent=True) or {}
    white_player = payload.get("white_player")
    black_player = payload.get("black_player")

    if not white_player or not black_player:
        return jsonify({"error": "white_player and black_player are required"}), 400

    game = create_game(white_player=white_player, black_player=black_player)
    return jsonify({"game_id": game.game_state["game_id"], "game": game.to_dict()}), 201


@api_bp.get("/games")
def list_games_route():
    games = list_games(active_only=True)
    return (
        jsonify(
            {
                "games": [
                    {
                        "game_id": game.game_state["game_id"],
                        "white_player": game.game_state["white_player"],
                        "black_player": game.game_state["black_player"],
                        "status": game.game_state["status"],
                        "current_turn": game.game_state["current_turn"],
                    }
                    for game in games
                ]
            }
        ),
        200,
    )


@api_bp.post("/games/<game_id>/join")
def join_game_route(game_id: str):
    game = get_game(game_id)
    if game is None:
        return jsonify({"error": "Game not found"}), 404

    payload = request.get_json(silent=True) or {}
    player_name = payload.get("player_name")
    if not player_name:
        return jsonify({"error": "player_name is required"}), 400

    white_player = game.game_state["white_player"]
    black_player = game.game_state["black_player"]

    if player_name == white_player:
        color = "white"
    elif player_name == black_player:
        color = "black"
    else:
        return jsonify({"error": "Player name does not match this game"}), 400

    return jsonify({"game_id": game_id, "color": color, "game": game.to_dict()}), 200


@api_bp.get("/games/<game_id>")
def get_game_route(game_id: str):
    game = get_game(game_id)
    if game is None:
        return jsonify({"error": "Game not found"}), 404
    return jsonify(game.to_dict()), 200


@api_bp.get("/games/<game_id>/moves/<int:row>/<int:col>")
def get_valid_moves_route(game_id: str, row: int, col: int):
    game = get_game(game_id)
    if game is None:
        return jsonify({"error": "Game not found"}), 404

    try:
        valid_moves = game.get_valid_moves_for(row, col)
    except (InvalidMoveError, NotYourTurnError) as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"valid_moves": [[r, c] for r, c in valid_moves]}), 200


@api_bp.post("/games/<game_id>/move")
def make_move_route(game_id: str):
    game = get_game(game_id)
    if game is None:
        return jsonify({"error": "Game not found"}), 404

    if game.game_state.get("status") == "awaiting_promotion":
        return jsonify({"error": "Awaiting promotion choice"}), 409

    payload = request.get_json(silent=True) or {}
    from_pos = payload.get("from")
    to_pos = payload.get("to")
    promotion = payload.get("promotion")

    if (
        not isinstance(from_pos, list)
        or not isinstance(to_pos, list)
        or len(from_pos) != 2
        or len(to_pos) != 2
    ):
        return jsonify({"error": "from and to must be [row, col]"}), 400

    try:
        snapshot = game.make_move(tuple(from_pos), tuple(to_pos), promotion)
    except NotYourTurnError:
        _emit_move_error("Not your turn")
        return jsonify({"error": "Not your turn"}), 400
    except InvalidMoveError as exc:
        _emit_move_error(str(exc))
        return jsonify({"error": str(exc)}), 400
    except ValueError as exc:
        _emit_move_error(str(exc))
        return jsonify({"error": str(exc)}), 400

    _socketio_instance().emit("game_update", snapshot, to=game_id)
    return jsonify(snapshot), 200


@api_bp.post("/games/<game_id>/promote")
def promote_route(game_id: str):
    game = get_game(game_id)
    if game is None:
        return jsonify({"error": "Game not found"}), 404

    if game.game_state.get("status") != "awaiting_promotion":
        return jsonify({"error": "No promotion is pending"}), 400

    payload = request.get_json(silent=True) or {}
    choice = payload.get("choice")
    if choice is None:
        choice = "Q"

    try:
        snapshot = game.apply_promotion(choice)
    except (InvalidMoveError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

    _socketio_instance().emit("game_update", snapshot, to=game_id)
    return jsonify(snapshot), 200


@api_bp.post("/games/<game_id>/resign")
def resign_route(game_id: str):
    game = get_game(game_id)
    if game is None:
        return jsonify({"error": "Game not found"}), 404

    payload = request.get_json(silent=True) or {}
    player = payload.get("player")
    if not player:
        return jsonify({"error": "player is required"}), 400

    if player == game.game_state["white_player"]:
        winner = game.game_state["black_player"]
    elif player == game.game_state["black_player"]:
        winner = game.game_state["white_player"]
    else:
        return jsonify({"error": "Unknown player"}), 400

    game.game_state["status"] = "checkmate"
    game.game_state["winner"] = winner

    snapshot = game.to_dict()
    _socketio_instance().emit("game_update", snapshot, to=game_id)
    return jsonify(snapshot), 200
