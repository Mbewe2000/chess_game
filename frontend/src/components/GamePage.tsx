"use client";

import { useMemo } from "react";

import { Board } from "@/components/Board";
import { EndGameNotice } from "@/components/EndGameNotice";
import { GameStatus } from "@/components/GameStatus";
import { MoveHistory } from "@/components/MoveHistory";
import { PromotionModal } from "@/components/PromotionModal";
import { useChessGame } from "@/hooks/useChessGame";
import { useGameStore } from "@/store/gameStore";

export function GamePage() {
  const { board, gameState, selectedSquare, validMoves, handleSquareClick } =
    useChessGame();
  const localPlayerColor = useGameStore((s) => s.localPlayerColor);
  const gameId = useGameStore((s) => s.game_id);
  const updateGame = useGameStore((s) => s.updateGame);
  const clearGame = useGameStore((s) => s.clearGame);

  const showEndNotice = useMemo(() => gameState?.status === "checkmate", [gameState]);

  if (!gameState || !gameId) {
    return null;
  }

  return (
    <main className="mx-auto flex w-full max-w-7xl flex-col gap-6 p-4 lg:flex-row">
      <Board
        board={board}
        gameState={gameState}
        localPlayerColor={localPlayerColor}
        selectedSquare={selectedSquare}
        validMoves={validMoves}
        onSquareClick={handleSquareClick}
      />

      <div className="grid flex-1 gap-4">
        <GameStatus gameState={gameState} />
        <MoveHistory moves={gameState.move_history} />
      </div>

      {gameState.status === "awaiting_promotion" && gameState.pending_promotion ? (
        <PromotionModal
          gameId={gameId}
          color={gameState.pending_promotion.color}
          onPromoted={updateGame}
        />
      ) : null}

      {showEndNotice ? (
        <EndGameNotice winner={gameState.winner} onGoToStart={clearGame} />
      ) : null}
    </main>
  );
}
