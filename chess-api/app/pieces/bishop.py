from __future__ import annotations

from app.pieces.base_piece import BasePiece


class Bishop(BasePiece):
    @property
    def symbol(self) -> str:
        return "B"

    @property
    def value(self) -> int:
        return 3

    def get_legal_moves(self, board: list[list]) -> list[tuple[int, int]]:
        legal_moves: list[tuple[int, int]] = []
        row, col = self.position

        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

        for dr, dc in directions:
            r = row + dr
            c = col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                target = board[r][c]
                if target is None:
                    legal_moves.append((r, c))
                else:
                    if target.color != self.color:
                        legal_moves.append((r, c))
                    break
                r += dr
                c += dc

        return legal_moves
