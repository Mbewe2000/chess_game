from __future__ import annotations

from app.rules.check import is_in_check


def is_checkmate(color: str, board: list[list], game_state: dict) -> bool:
    if not is_in_check(color, board):
        return False

    from app.core import move_validator

    for board_row in board:
        for piece in board_row:
            if piece is None or piece.color != color:
                continue
            if move_validator.get_valid_moves(piece, board, game_state):
                return False

    return True
