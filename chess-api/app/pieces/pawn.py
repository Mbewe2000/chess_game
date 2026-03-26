from __future__ import annotations

from typing import Literal

from app.pieces.base_piece import BasePiece


class Pawn(BasePiece):
    def __init__(self, color: Literal["white", "black"], position: tuple[int, int]):
        super().__init__(color, position)
        self.just_double_moved: bool = False

    @property
    def symbol(self) -> str:
        return "P"

    @property
    def value(self) -> int:
        return 1

    def get_legal_moves(self, board: list[list]) -> list[tuple[int, int]]:
        legal_moves: list[tuple[int, int]] = []
        row, col = self.position
        direction = -1 if self.color == "white" else 1

        one_forward_row = row + direction
        if 0 <= one_forward_row < 8 and board[one_forward_row][col] is None:
            legal_moves.append((one_forward_row, col))

            two_forward_row = row + (2 * direction)
            if (
                not self.has_moved
                and 0 <= two_forward_row < 8
                and board[two_forward_row][col] is None
            ):
                legal_moves.append((two_forward_row, col))

        for dc in (-1, 1):
            capture_row = row + direction
            capture_col = col + dc
            if not (0 <= capture_row < 8 and 0 <= capture_col < 8):
                continue
            target = board[capture_row][capture_col]
            if target is not None and target.color != self.color:
                legal_moves.append((capture_row, capture_col))

        return legal_moves
