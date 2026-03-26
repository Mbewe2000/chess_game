from __future__ import annotations

from typing import Literal

from app.pieces.base_piece import BasePiece


class King(BasePiece):
    def __init__(self, color: Literal["white", "black"], position: tuple[int, int]):
        super().__init__(color, position)
        self.is_in_check: bool = False

    @property
    def symbol(self) -> str:
        return "K"

    @property
    def value(self) -> int:
        return 0

    def get_legal_moves(self, board: list[list]) -> list[tuple[int, int]]:
        legal_moves: list[tuple[int, int]] = []
        row, col = self.position

        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue

                r = row + dr
                c = col + dc
                if not (0 <= r < 8 and 0 <= c < 8):
                    continue

                target = board[r][c]
                if target is None or target.color != self.color:
                    legal_moves.append((r, c))

        return legal_moves
