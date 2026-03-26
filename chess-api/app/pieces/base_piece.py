from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Literal


class BasePiece(ABC):
    def __init__(self, color: Literal["white", "black"], position: tuple[int, int]):
        if color not in ("white", "black"):
            raise ValueError("color must be 'white' or 'black'")
        self.color: Literal["white", "black"] = color
        self.position: tuple[int, int] = position
        self.has_moved: bool = False

    @property
    @abstractmethod
    def symbol(self) -> str:
        pass

    @property
    @abstractmethod
    def value(self) -> int:
        pass

    @abstractmethod
    def get_legal_moves(self, board: list[list]) -> list[tuple[int, int]]:
        pass

    def to_dict(self) -> dict:
        return {
            "color": self.color,
            "type": self.__class__.__name__,
            "position": self.position,
            "has_moved": self.has_moved,
            "symbol": self.symbol,
        }

    def __repr__(self) -> str:
        return f"{self.color} {self.__class__.__name__} at {self.position}"
