from __future__ import annotations

from uuid import uuid4

from app.core.game import Game

_games: dict[str, Game] = {}


def get_game(game_id: str) -> Game | None:
	return _games.get(game_id)


def create_game(white_player: str, black_player: str) -> Game:
	game_id = str(uuid4())
	game = Game(game_id=game_id, white_player=white_player, black_player=black_player)
	_games[game_id] = game
	return game


def list_games(active_only: bool = True) -> list[Game]:
	games = list(_games.values())
	if not active_only:
		return games
	active_statuses = {"active", "check", "awaiting_promotion"}
	return [game for game in games if game.game_state.get("status") in active_statuses]


def delete_game(game_id: str):
	_games.pop(game_id, None)
