"use client";

import { resign } from "@/lib/api";
import type { GameState } from "@/lib/types";
import { useGameStore } from "@/store/gameStore";

interface GameStatusProps {
  gameState: GameState;
}

function statusText(status: GameState["status"]) {
  if (status === "check") return "CHECK";
  if (status === "checkmate") return "CHECKMATE";
  if (status === "stalemate") return "STALEMATE";
  if (status === "draw") return "DRAW";
  if (status === "awaiting_promotion") return "AWAITING PROMOTION";
  return "ACTIVE";
}

export function GameStatus({ gameState }: GameStatusProps) {
  const gameId = useGameStore((s) => s.game_id);
  const updateGame = useGameStore((s) => s.updateGame);

  async function handleResign() {
    if (!gameId) return;
    const currentPlayer =
      gameState.current_turn === "white"
        ? gameState.white_player
        : gameState.black_player;

    const confirmed = window.confirm("CONFIRM RESIGN?");
    if (!confirmed) return;

    const snapshot = await resign(gameId, currentPlayer).catch(() => null);
    if (snapshot) {
      updateGame(snapshot);
    }
  }

  return (
    <section className="flex flex-col gap-3 border border-white bg-gray-900 p-4">
      <h2 className="text-sm uppercase tracking-widest">GAME STATUS</h2>
      <p className="text-xs uppercase tracking-widest">
        {gameState.current_turn.toUpperCase()} TO MOVE
      </p>
      <p className="text-xs uppercase tracking-widest">{statusText(gameState.status)}</p>

      <div className="border border-white p-3 text-xs uppercase tracking-widest">
        <p>♔ {gameState.white_player}</p>
        <p>♚ {gameState.black_player}</p>
      </div>

      <button
        type="button"
        onClick={handleResign}
        className="border border-black bg-white px-3 py-2 text-xs tracking-widest text-black transition-colors hover:bg-black hover:text-white"
      >
        RESIGN
      </button>
    </section>
  );
}
