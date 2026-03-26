from __future__ import annotations

from app.utils.attack_utils import is_square_attacked


def get_castling_moves(king, board: list[list]) -> list[tuple[int, int]]:
    castling_moves: list[tuple[int, int]] = []

    if king is None or king.symbol != "K" or king.has_moved:
        return castling_moves

    row, col = king.position
    if col != 4:
        return castling_moves

    enemy_color = "black" if king.color == "white" else "white"

    if is_square_attacked(row, col, enemy_color, board):
        return castling_moves

    kingside_rook = board[row][7]
    if (
        kingside_rook is not None
        and kingside_rook.symbol == "R"
        and kingside_rook.color == king.color
        and not kingside_rook.has_moved
        and board[row][5] is None
        and board[row][6] is None
        and not is_square_attacked(row, 5, enemy_color, board)
        and not is_square_attacked(row, 6, enemy_color, board)
    ):
        castling_moves.append((row, 6))

    queenside_rook = board[row][0]
    if (
        queenside_rook is not None
        and queenside_rook.symbol == "R"
        and queenside_rook.color == king.color
        and not queenside_rook.has_moved
        and board[row][1] is None
        and board[row][2] is None
        and board[row][3] is None
        and not is_square_attacked(row, 3, enemy_color, board)
        and not is_square_attacked(row, 2, enemy_color, board)
    ):
        castling_moves.append((row, 2))

    return castling_moves
