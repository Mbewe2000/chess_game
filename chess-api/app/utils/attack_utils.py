from __future__ import annotations


def is_square_attacked(row: int, col: int, by_color: str, board: list[list]) -> bool:
    for board_row in board:
        for piece in board_row:
            if piece is None or piece.color != by_color:
                continue
            if (row, col) in piece.get_legal_moves(board):
                return True
    return False
