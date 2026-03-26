export type PieceColor = "white" | "black";
export type GameStatus =
  | "active"
  | "check"
  | "checkmate"
  | "stalemate"
  | "draw"
  | "awaiting_promotion";

export interface Piece {
  color: PieceColor;
  type: string;
  position: [number, number];
  has_moved: boolean;
  symbol: "K" | "Q" | "R" | "B" | "N" | "P";
}

export type Square = Piece | null;

export interface MoveResult {
  from: [number, number];
  to: [number, number];
  piece: string;
  color: PieceColor;
  captured: string | null;
  is_castling: boolean;
  is_en_passant: boolean;
  is_promotion: boolean;
  promotion_choice: "Q" | "R" | "B" | "N" | null;
}

export interface GameState {
  game_id: string;
  white_player: string;
  black_player: string;
  current_turn: PieceColor;
  status: GameStatus;
  winner: string | null;
  halfmove_clock: number;
  fullmove_number: number;
  move_history: MoveResult[];
  last_move: { from: [number, number]; to: [number, number] } | null;
  awaiting_promotion: boolean;
  pending_promotion: { position: [number, number]; color: PieceColor } | null;
  board: Square[][];
}

export interface PlayerSetup {
  playerOne: string;
  playerTwo: string;
  playerOneColor: PieceColor;
}

export interface CreateGameResponse {
  game_id: string;
  game: GameState;
}

export interface ActiveGameSummary {
  game_id: string;
  white_player: string;
  black_player: string;
  status: GameStatus;
  current_turn: PieceColor;
}

export interface JoinGameResponse {
  game_id: string;
  color: PieceColor;
  game: GameState;
}
