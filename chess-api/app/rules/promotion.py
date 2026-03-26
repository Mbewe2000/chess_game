from __future__ import annotations

from typing import Literal

from app.pieces.base_piece import BasePiece
from app.pieces.bishop import Bishop
from app.pieces.knight import Knight
from app.pieces.queen import Queen
from app.pieces.rook import Rook


def is_promotion_square(pawn: BasePiece) -> bool:
    row, _ = pawn.position
    return (pawn.color == "white" and row == 0) or (pawn.color == "black" and row == 7)


def promote_pawn(
    board: list[list],
    position: tuple[int, int],
    color: str,
    choice: Literal["Q", "R", "B", "N"] = "Q",
) -> BasePiece:
    del board

    piece_classes: dict[str, type[BasePiece]] = {
        "Q": Queen,
        "R": Rook,
        "B": Bishop,
        "N": Knight,
    }

    if choice not in piece_classes:
        raise ValueError("Invalid promotion choice. Must be one of: 'Q', 'R', 'B', 'N'.")

    promoted_piece = piece_classes[choice](color, position)
    promoted_piece.has_moved = True
    return promoted_piece
