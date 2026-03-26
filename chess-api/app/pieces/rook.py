from __future__ import annotations

from app.pieces.base_piece import BasePiece


class Rook(BasePiece):
    @property
    def symbol(self) -> str:
        return "R"

    @property
    def value(self) -> int:
        return 5

    def get_legal_moves(self, board: list[list]) -> list[tuple[int, int]]:
        legal_moves: list[tuple[int, int]] = []
        row, col = self.position

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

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
