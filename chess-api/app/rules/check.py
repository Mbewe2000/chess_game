from __future__ import annotations

from app.pieces.base_piece import BasePiece
from app.utils.attack_utils import is_square_attacked


def is_in_check(color: str, board: list[list]) -> bool:
    king_position: tuple[int, int] | None = None

    for row_idx, board_row in enumerate(board):
        for col_idx, piece in enumerate(board_row):
            if piece is not None and piece.color == color and piece.symbol == "K":
                king_position = (row_idx, col_idx)
                break
        if king_position is not None:
            break

    if king_position is None:
        return False

    opponent_color = "black" if color == "white" else "white"
    return is_square_attacked(king_position[0], king_position[1], opponent_color, board)


def get_checking_pieces(color: str, board: list[list]) -> list[BasePiece]:
    checking_pieces: list[BasePiece] = []
    king_position: tuple[int, int] | None = None

    for row_idx, board_row in enumerate(board):
        for col_idx, piece in enumerate(board_row):
            if piece is not None and piece.color == color and piece.symbol == "K":
                king_position = (row_idx, col_idx)
                break
        if king_position is not None:
            break

    if king_position is None:
        return checking_pieces

    opponent_color = "black" if color == "white" else "white"

    for board_row in board:
        for piece in board_row:
            if piece is None or piece.color != opponent_color:
                continue
            if king_position in piece.get_legal_moves(board):
                checking_pieces.append(piece)

    return checking_pieces
