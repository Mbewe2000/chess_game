from __future__ import annotations

from app.pieces.base_piece import BasePiece


def get_en_passant_moves(pawn: BasePiece, board: list[list]) -> list[tuple[int, int]]:
    moves: list[tuple[int, int]] = []

    row, col = pawn.position
    if pawn.color == "white":
        required_row = 3
        direction = -1
    else:
        required_row = 4
        direction = 1

    if row != required_row:
        return moves

    for dc in (-1, 1):
        adjacent_col = col + dc
        if not (0 <= adjacent_col < 8):
            continue

        adjacent_piece = board[row][adjacent_col]
        if (
            adjacent_piece is None
            or adjacent_piece.symbol != "P"
            or adjacent_piece.color == pawn.color
            or not getattr(adjacent_piece, "just_double_moved", False)
        ):
            continue

        destination_row = row + direction
        destination_col = adjacent_col
        if 0 <= destination_row < 8 and board[destination_row][destination_col] is None:
            moves.append((destination_row, destination_col))

    return moves
