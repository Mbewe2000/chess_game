import { create } from "zustand";
import { createJSONStorage, persist } from "zustand/middleware";

import type { GameState, PieceColor, Square } from "@/lib/types";

interface GameStore {
  game_id: string | null;
  gameState: GameState | null;
  board: Square[][];
  players: { white: string; black: string } | null;
  localPlayerColor: PieceColor | null;
  setGame: (payload: {
    game_id: string;
    gameState: GameState;
    players: { white: string; black: string };
    localPlayerColor: PieceColor;
  }) => void;
  updateGame: (gameState: GameState) => void;
  clearGame: () => void;
}

const emptyBoard = Array.from({ length: 8 }, () =>
  Array.from({ length: 8 }, () => null as Square),
);

export const useGameStore = create<GameStore>()(
  persist(
    (set) => ({
      game_id: null,
      gameState: null,
      board: emptyBoard,
      players: null,
      localPlayerColor: null,
      setGame: ({ game_id, gameState, players, localPlayerColor }) =>
        set({
          game_id,
          gameState,
          board: gameState.board,
          players,
          localPlayerColor,
        }),
      updateGame: (gameState) =>
        set((state) => ({
          gameState,
          board: gameState.board,
          players: state.players,
          localPlayerColor: state.localPlayerColor,
          game_id: state.game_id,
        })),
      clearGame: () =>
        set({
          game_id: null,
          gameState: null,
          board: emptyBoard,
          players: null,
          localPlayerColor: null,
        }),
    }),
    {
      name: "chess-game-store",
      storage: createJSONStorage(() => localStorage),
    },
  ),
);
