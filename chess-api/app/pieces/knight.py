from __future__ import annotations

from app.pieces.base_piece import BasePiece


class Knight(BasePiece):
    @property
    def symbol(self) -> str:
        return "N"

    @property
    def value(self) -> int:
        return 3

    def get_legal_moves(self, board: list[list]) -> list[tuple[int, int]]:
        legal_moves: list[tuple[int, int]] = []
        row, col = self.position

        offsets = [
            (2, 1),
            (2, -1),
            (-2, 1),
            (-2, -1),
            (1, 2),
            (1, -2),
            (-1, 2),
            (-1, -2),
        ]

        for dr, dc in offsets:
            r = row + dr
            c = col + dc
            if not (0 <= r < 8 and 0 <= c < 8):
                continue
            target = board[r][c]
            if target is None or target.color != self.color:
                legal_moves.append((r, c))

        return legal_moves
