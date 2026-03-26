from __future__ import annotations

from app.rules.check import is_in_check


_MINOR_MATERIAL = {"K", "B", "N"}


def is_stalemate(color: str, board: list[list], game_state: dict) -> bool:
    if is_in_check(color, board):
        return False

    from app.core import move_validator

    for board_row in board:
        for piece in board_row:
            if piece is None or piece.color != color:
                continue
            if move_validator.get_valid_moves(piece, board, game_state):
                return False

    return True


def is_draw_by_insufficient_material(board: list[list]) -> bool:
    pieces: list[tuple[object, tuple[int, int]]] = []

    for row_idx, board_row in enumerate(board):
        for col_idx, piece in enumerate(board_row):
            if piece is not None:
                pieces.append((piece, (row_idx, col_idx)))

    non_kings = [(piece, pos) for piece, pos in pieces if piece.symbol != "K"]

    if not non_kings:
        return True

    if len(non_kings) == 1:
        return non_kings[0][0].symbol in {"B", "N"}

    if len(non_kings) == 2:
        (piece_a, pos_a), (piece_b, pos_b) = non_kings
        if piece_a.symbol == "B" and piece_b.symbol == "B":
            if piece_a.color == piece_b.color:
                return False
            square_a_is_light = (pos_a[0] + pos_a[1]) % 2 == 0
            square_b_is_light = (pos_b[0] + pos_b[1]) % 2 == 0
            return square_a_is_light == square_b_is_light

    return False


def is_draw_by_fifty_move_rule(game_state: dict) -> bool:
    return game_state.get("halfmove_clock", 0) >= 100
