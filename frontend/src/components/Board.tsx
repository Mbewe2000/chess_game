import { Fragment } from "react";

import type { GameState, Square as SquareType } from "@/lib/types";

import { Square } from "@/components/Square";

interface BoardProps {
  board: SquareType[][];
  gameState: GameState | null;
  localPlayerColor: "white" | "black" | null;
  selectedSquare: [number, number] | null;
  validMoves: [number, number][];
  onSquareClick: (row: number, col: number) => void;
}

const files = ["a", "b", "c", "d", "e", "f", "g", "h"];

export function Board({
  board,
  gameState,
  localPlayerColor,
  selectedSquare,
  validMoves,
  onSquareClick,
}: BoardProps) {
  const validMoveSet = new Set(validMoves.map(([r, c]) => `${r},${c}`));
  const rows = localPlayerColor === "black" ? [7, 6, 5, 4, 3, 2, 1, 0] : [0, 1, 2, 3, 4, 5, 6, 7];
  const cols = localPlayerColor === "black" ? [7, 6, 5, 4, 3, 2, 1, 0] : [0, 1, 2, 3, 4, 5, 6, 7];
  const lastMove = gameState?.last_move ?? null;

  return (
    <div className="flex flex-col">
      <div className="grid grid-cols-[auto_repeat(8,minmax(0,1fr))] items-center">
        <div />
        {cols.map((col) => (
          <div
            key={`file-${col}`}
            className="text-center text-xs uppercase tracking-widest text-white"
          >
            {files[col]}
          </div>
        ))}

        {rows.map((row) => (
          <Fragment key={`row-${row}`}>
            <div
              key={`rank-${row}`}
              className="text-center text-xs uppercase tracking-widest text-white"
            >
              {8 - row}
            </div>
            {cols.map((col) => {
              const piece = board[row]?.[col] ?? null;
              const isLight = (row + col) % 2 === 0;
              const isSelected =
                selectedSquare?.[0] === row && selectedSquare?.[1] === col;
              const isValidMove = validMoveSet.has(`${row},${col}`);
              const isLastMove =
                !!lastMove &&
                ((lastMove.from[0] === row && lastMove.from[1] === col) ||
                  (lastMove.to[0] === row && lastMove.to[1] === col));
              const isInCheck =
                !!gameState &&
                gameState.status === "check" &&
                piece?.symbol === "K" &&
                piece.color === gameState.current_turn;

              return (
                <Square
                  key={`${row}-${col}`}
                  piece={piece}
                  isLight={isLight}
                  isSelected={isSelected}
                  isValidMove={isValidMove}
                  isLastMove={isLastMove}
                  isInCheck={isInCheck}
                  onClick={() => onSquareClick(row, col)}
                />
              );
            })}
          </Fragment>
        ))}
      </div>
    </div>
  );
}
