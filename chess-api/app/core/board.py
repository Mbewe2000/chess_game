from __future__ import annotations

import copy
from typing import Optional

from app.pieces.base_piece import BasePiece
from app.pieces.bishop import Bishop
from app.pieces.king import King
from app.pieces.knight import Knight
from app.pieces.pawn import Pawn
from app.pieces.queen import Queen
from app.pieces.rook import Rook


class Board:
    def __init__(self):
        self.grid: list[list[Optional[BasePiece]]] = [[None for _ in range(8)] for _ in range(8)]

    def setup_initial_position(self):
        self.grid = [[None for _ in range(8)] for _ in range(8)]

        back_rank = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]

        for col, piece_cls in enumerate(back_rank):
            self.grid[0][col] = piece_cls("black", (0, col))
            self.grid[7][col] = piece_cls("white", (7, col))

        for col in range(8):
            self.grid[1][col] = Pawn("black", (1, col))
            self.grid[6][col] = Pawn("white", (6, col))

    def get_piece(self, row: int, col: int) -> Optional[BasePiece]:
        return self.grid[row][col]

    def set_piece(self, row: int, col: int, piece: Optional[BasePiece]):
        self.grid[row][col] = piece
        if piece is not None:
            piece.position = (row, col)

    def get_all_pieces(self, color: str | None = None) -> list[BasePiece]:
        pieces: list[BasePiece] = []
        for board_row in self.grid:
            for piece in board_row:
                if piece is None:
                    continue
                if color is None or piece.color == color:
                    pieces.append(piece)
        return pieces

    def to_dict(self) -> list[list[dict | None]]:
        return [[piece.to_dict() if piece is not None else None for piece in row] for row in self.grid]

    def copy(self) -> Board:
        cloned = Board()
        cloned.grid = copy.deepcopy(self.grid)
        return cloned

    def find_king(self, color: str) -> tuple[int, int]:
        for row_idx, board_row in enumerate(self.grid):
            for col_idx, piece in enumerate(board_row):
                if piece is not None and piece.color == color and piece.symbol == "K":
                    return (row_idx, col_idx)
        raise ValueError(f"King not found for color: {color}")
