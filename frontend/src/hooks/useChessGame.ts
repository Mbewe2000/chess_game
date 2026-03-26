"use client";

import { useEffect, useMemo, useState } from "react";
import { io, type Socket } from "socket.io-client";

import { API_BASE_URL } from "@/lib/constants";
import { getValidMoves, makeMove } from "@/lib/api";
import { useGameStore } from "@/store/gameStore";

let socket: Socket | null = null;

export function useChessGame() {
  const gameId = useGameStore((s) => s.game_id);
  const gameState = useGameStore((s) => s.gameState);
  const board = useGameStore((s) => s.board);
  const localPlayerColor = useGameStore((s) => s.localPlayerColor);
  const updateGame = useGameStore((s) => s.updateGame);

  const [selectedSquare, setSelectedSquare] = useState<[number, number] | null>(
    null,
  );
  const [validMoves, setValidMoves] = useState<[number, number][]>([]);

  useEffect(() => {
    if (!gameId) {
      return;
    }

    if (!socket) {
      socket = io(API_BASE_URL, { transports: ["websocket", "polling"] });
    }

    socket.emit("join", { game_id: gameId });

    const onUpdate = (snapshot: typeof gameState) => {
      if (snapshot) {
        updateGame(snapshot);
      }
      setSelectedSquare(null);
      setValidMoves([]);
    };

    socket.on("game_update", onUpdate);

    return () => {
      socket?.off("game_update", onUpdate);
    };
  }, [gameId, updateGame, gameState]);

  const validMoveSet = useMemo(
    () => new Set(validMoves.map(([r, c]) => `${r},${c}`)),
    [validMoves],
  );

  async function handleSquareClick(row: number, col: number) {
    if (!gameId || !gameState) {
      return;
    }

    const clickedPiece = board[row]?.[col];
    const selected = selectedSquare;

    if (!selected) {
      if (!clickedPiece) {
        return;
      }

      const canSelectByTurn = clickedPiece.color === gameState.current_turn;
      const canSelectByPlayer = clickedPiece.color === localPlayerColor;

      if (!canSelectByTurn || !canSelectByPlayer) {
        return;
      }

      const moves = await getValidMoves(gameId, row, col).catch(() => []);
      setSelectedSquare([row, col]);
      setValidMoves(moves);
      return;
    }

    if (selected[0] === row && selected[1] === col) {
      setSelectedSquare(null);
      setValidMoves([]);
      return;
    }

    const key = `${row},${col}`;
    if (validMoveSet.has(key)) {
      const snapshot = await makeMove(gameId, selected, [row, col]).catch(
        () => null,
      );
      if (snapshot) {
        updateGame(snapshot);
      }
      setSelectedSquare(null);
      setValidMoves([]);
      return;
    }

    if (
      clickedPiece &&
      clickedPiece.color === gameState.current_turn &&
      clickedPiece.color === localPlayerColor
    ) {
      const moves = await getValidMoves(gameId, row, col).catch(() => []);
      setSelectedSquare([row, col]);
      setValidMoves(moves);
      return;
    }

    setSelectedSquare(null);
    setValidMoves([]);
  }

  return {
    board,
    gameState,
    selectedSquare,
    validMoves,
    handleSquareClick,
  };
}
