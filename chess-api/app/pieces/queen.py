from __future__ import annotations

from app.pieces.base_piece import BasePiece


def _ray_cast(
    board: list[list],
    start: tuple[int, int],
    color: str,
    directions: list[tuple[int, int]],
) -> list[tuple[int, int]]:
    legal_moves: list[tuple[int, int]] = []
    start_row, start_col = start

    for dr, dc in directions:
        r = start_row + dr
        c = start_col + dc
        while 0 <= r < 8 and 0 <= c < 8:
            target = board[r][c]
            if target is None:
                legal_moves.append((r, c))
            else:
                if target.color != color:
                    legal_moves.append((r, c))
                break
            r += dr
            c += dc

    return legal_moves


class Queen(BasePiece):
    @property
    def symbol(self) -> str:
        return "Q"

    @property
    def value(self) -> int:
        return 9

    def get_legal_moves(self, board: list[list]) -> list[tuple[int, int]]:
        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1),
            (-1, -1),
            (-1, 1),
            (1, -1),
            (1, 1),
        ]
        return _ray_cast(board, self.position, self.color, directions)
