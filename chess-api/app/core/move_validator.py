from __future__ import annotations

import copy

from app.rules.castling import get_castling_moves
from app.rules.check import is_in_check
from app.rules.en_passant import get_en_passant_moves
from app.rules.promotion import is_promotion_square, promote_pawn


def get_valid_moves(piece, board: list[list], game_state: dict) -> list[tuple[int, int]]:
    del game_state

    candidates = list(piece.get_legal_moves(board))

    if piece.symbol == "P":
        candidates.extend(get_en_passant_moves(piece, board))
    elif piece.symbol == "K":
        candidates.extend(get_castling_moves(piece, board))

    unique_candidates = list(dict.fromkeys(candidates))

    valid_moves: list[tuple[int, int]] = []
    from_pos = piece.position

    for move in unique_candidates:
        sim_board = copy.deepcopy(board)
        apply_move(sim_board, from_pos, move)
        if not is_in_check(piece.color, sim_board):
            valid_moves.append(move)

    return valid_moves


def apply_move(
    board: list[list],
    from_pos: tuple[int, int],
    to_pos: tuple[int, int],
    promotion_choice: str | None = None,
) -> dict:
    from_row, from_col = from_pos
    to_row, to_col = to_pos

    moving_piece = board[from_row][from_col]
    captured_piece = board[to_row][to_col]

    is_castling = False
    is_en_passant = False
    is_promotion = False

    if moving_piece is None:
        raise ValueError("No piece at from_pos")

    if moving_piece.symbol == "P":
        moving_piece.just_double_moved = False
        if from_col != to_col and captured_piece is None:
            captured_piece = board[from_row][to_col]
            board[from_row][to_col] = None
            is_en_passant = True

    board[to_row][to_col] = moving_piece
    board[from_row][from_col] = None
    moving_piece.position = (to_row, to_col)
    moving_piece.has_moved = True

    if moving_piece.symbol == "K" and abs(to_col - from_col) == 2:
        is_castling = True
        rook_from_col = 7 if to_col > from_col else 0
        rook_to_col = 5 if to_col > from_col else 3
        rook = board[to_row][rook_from_col]
        board[to_row][rook_to_col] = rook
        board[to_row][rook_from_col] = None
        if rook is not None:
            rook.position = (to_row, rook_to_col)
            rook.has_moved = True

    if moving_piece.symbol == "P" and abs(to_row - from_row) == 2:
        moving_piece.just_double_moved = True

    if moving_piece.symbol == "P" and is_promotion_square(moving_piece) and promotion_choice is not None:
        promoted = promote_pawn(board, (to_row, to_col), moving_piece.color, promotion_choice)
        board[to_row][to_col] = promoted
        moving_piece = promoted
        is_promotion = True

    return {
        "captured": captured_piece,
        "is_castling": is_castling,
        "is_en_passant": is_en_passant,
        "is_promotion": is_promotion,
        "moved_piece": moving_piece,
    }
