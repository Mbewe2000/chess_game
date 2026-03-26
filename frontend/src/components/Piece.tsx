import { PIECE_UNICODE } from "@/lib/constants";
import type { Piece as PieceType } from "@/lib/types";

interface PieceProps {
  piece: PieceType;
}

export function Piece({ piece }: PieceProps) {
  const symbol = PIECE_UNICODE[piece.color][piece.symbol];

  return (
    <span
      className={[
        "text-4xl leading-none select-none cursor-pointer",
        piece.color === "white" ? "text-white [text-shadow:0_1px_0_#000]" : "text-black",
      ].join(" ")}
      aria-label={`${piece.color} ${piece.type}`}
    >
      {symbol}
    </span>
  );
}
