from __future__ import annotations

from app.core import move_validator
from app.core.board import Board
from app.rules.check import is_in_check
from app.rules.checkmate import is_checkmate
from app.rules.promotion import is_promotion_square, promote_pawn
from app.rules.stalemate import (
    is_draw_by_fifty_move_rule,
    is_draw_by_insufficient_material,
    is_stalemate,
)
from app.utils.exceptions import InvalidMoveError, NotYourTurnError


class Game:
    def __init__(self, game_id: str, white_player: str, black_player: str):
        self.board = Board()
        self.board.setup_initial_position()

        self.game_state: dict = {
            "game_id": game_id,
            "white_player": white_player,
            "black_player": black_player,
            "current_turn": "white",
            "status": "active",
            "winner": None,
            "halfmove_clock": 0,
            "fullmove_number": 1,
            "move_history": [],
            "last_move": None,
            "awaiting_promotion": False,
            "pending_promotion": None,
        }

    def _opponent(self, color: str) -> str:
        return "black" if color == "white" else "white"

    def _advance_turn(self):
        current = self.game_state["current_turn"]
        if current == "black":
            self.game_state["fullmove_number"] += 1
        self.game_state["current_turn"] = self._opponent(current)

    def _set_status_after_turn(self, moving_color: str):
        opponent_color = self._opponent(moving_color)
        board_grid = self.board.grid

        if is_checkmate(opponent_color, board_grid, self.game_state):
            self.game_state["status"] = "checkmate"
            self.game_state["winner"] = moving_color
            return

        if is_stalemate(opponent_color, board_grid, self.game_state):
            self.game_state["status"] = "stalemate"
            self.game_state["winner"] = None
            return

        if is_draw_by_insufficient_material(board_grid) or is_draw_by_fifty_move_rule(self.game_state):
            self.game_state["status"] = "draw"
            self.game_state["winner"] = None
            return

        if is_in_check(opponent_color, board_grid):
            self.game_state["status"] = "check"
        else:
            self.game_state["status"] = "active"
        self.game_state["winner"] = None

    def _reset_pawn_double_move_flags(self, except_piece):
        for piece in self.board.get_all_pieces():
            if piece.symbol != "P":
                continue
            if piece is except_piece and getattr(piece, "just_double_moved", False):
                continue
            piece.just_double_moved = False

    def make_move(
        self,
        from_pos: tuple[int, int],
        to_pos: tuple[int, int],
        promotion_choice: str | None = None,
    ) -> dict:
        if self.game_state["status"] == "awaiting_promotion":
            raise InvalidMoveError("Awaiting promotion choice")

        from_row, from_col = from_pos
        piece = self.board.get_piece(from_row, from_col)
        if piece is None:
            raise InvalidMoveError("No piece at source square")

        current_turn = self.game_state["current_turn"]
        if piece.color != current_turn:
            raise NotYourTurnError("Not your turn")

        valid_moves = move_validator.get_valid_moves(piece, self.board.grid, self.game_state)
        if to_pos not in valid_moves:
            raise InvalidMoveError("Invalid move")

        move_result = move_validator.apply_move(self.board.grid, from_pos, to_pos, promotion_choice)

        moved_piece = move_result["moved_piece"]
        self._reset_pawn_double_move_flags(moved_piece)

        if piece.symbol == "P" or move_result["captured"] is not None:
            self.game_state["halfmove_clock"] = 0
        else:
            self.game_state["halfmove_clock"] += 1

        self.game_state["last_move"] = {"from": from_pos, "to": to_pos}
        self.game_state["move_history"].append(
            {
                "from": from_pos,
                "to": to_pos,
                "piece": piece.symbol,
                "color": piece.color,
                "captured": move_result["captured"].symbol if move_result["captured"] is not None else None,
                "is_castling": move_result["is_castling"],
                "is_en_passant": move_result["is_en_passant"],
                "is_promotion": move_result["is_promotion"],
                "promotion_choice": promotion_choice,
            }
        )

        board_piece_after_move = self.board.get_piece(to_pos[0], to_pos[1])
        if (
            board_piece_after_move is not None
            and board_piece_after_move.symbol == "P"
            and is_promotion_square(board_piece_after_move)
            and promotion_choice is None
        ):
            self.game_state["status"] = "awaiting_promotion"
            self.game_state["awaiting_promotion"] = True
            self.game_state["pending_promotion"] = {
                "position": to_pos,
                "color": board_piece_after_move.color,
            }
            return self.to_dict()

        self.game_state["awaiting_promotion"] = False
        self.game_state["pending_promotion"] = None

        moving_color = piece.color
        self._set_status_after_turn(moving_color)

        if self.game_state["status"] in {"active", "check"}:
            self._advance_turn()

        return self.to_dict()

    def apply_promotion(self, choice: str) -> dict:
        if self.game_state["status"] != "awaiting_promotion":
            raise InvalidMoveError("No promotion is pending")

        pending = self.game_state.get("pending_promotion")
        if pending is None:
            raise InvalidMoveError("No promotion is pending")

        row, col = pending["position"]
        color = pending["color"]

        promoted_piece = promote_pawn(self.board.grid, (row, col), color, choice)
        self.board.set_piece(row, col, promoted_piece)

        if self.game_state["move_history"]:
            self.game_state["move_history"][-1]["is_promotion"] = True
            self.game_state["move_history"][-1]["promotion_choice"] = choice

        self.game_state["status"] = "active"
        self.game_state["awaiting_promotion"] = False
        self.game_state["pending_promotion"] = None

        moving_color = color
        self._set_status_after_turn(moving_color)

        if self.game_state["status"] in {"active", "check"}:
            self._advance_turn()

        return self.to_dict()

    def get_valid_moves_for(self, row: int, col: int) -> list[tuple[int, int]]:
        piece = self.board.get_piece(row, col)
        if piece is None:
            raise InvalidMoveError("No piece at that square")
        if piece.color != self.game_state["current_turn"]:
            raise NotYourTurnError("Not your turn")
        return move_validator.get_valid_moves(piece, self.board.grid, self.game_state)

    def to_dict(self) -> dict:
        return {
            **self.game_state,
            "board": self.board.to_dict(),
        }
