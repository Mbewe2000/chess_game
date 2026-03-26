import type { Piece as PieceType } from "@/lib/types";

import { Piece } from "@/components/Piece";

interface SquareProps {
  piece: PieceType | null;
  isLight: boolean;
  isSelected: boolean;
  isValidMove: boolean;
  isLastMove: boolean;
  isInCheck: boolean;
  onClick: () => void;
}

export function Square({
  piece,
  isLight,
  isSelected,
  isValidMove,
  isLastMove,
  isInCheck,
  onClick,
}: SquareProps) {
  const base = isLight ? "bg-mist-500" : "bg-mist-800";
  const selected = isSelected
    ? isLight
      ? "bg-mist-800 ring-2 ring-inset ring-white z-10"
      : "bg-mist-500 ring-2 ring-inset ring-black z-10"
    : "";
  const lastMove = "";
  const check = isInCheck ? "ring-2 ring-white" : "";

  return (
    <button
      type="button"
      onClick={onClick}
      className={[
        "relative flex h-12 w-12 appearance-none items-center justify-center border-0 md:h-16 md:w-16",
        base,
        selected,
        lastMove,
        check,
      ].join(" ")}
    >
      {piece ? <Piece piece={piece} /> : null}
      {isValidMove ? (
        <span
          className={[
            "absolute h-3 w-3 rounded-full opacity-60",
            isLight ? "bg-black" : "bg-white",
          ].join(" ")}
        />
      ) : null}
    </button>
  );
}
