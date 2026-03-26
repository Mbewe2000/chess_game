import type { MoveResult } from "@/lib/types";

interface MoveHistoryProps {
  moves: MoveResult[];
}

function toSquare([row, col]: [number, number]) {
  const file = "abcdefgh"[col];
  const rank = String(8 - row);
  return `${file}${rank}`;
}

function formatMove(move: MoveResult) {
  if (move.is_castling) {
    return move.to[1] === 6 ? "O-O" : "O-O-O";
  }

  const piece = move.piece === "P" ? "" : move.piece;
  const capture = move.captured ? "x" : "";
  const target = toSquare(move.to);
  const promo = move.is_promotion && move.promotion_choice ? `=${move.promotion_choice}` : "";
  return `${piece}${capture}${target}${promo}` || target;
}

export function MoveHistory({ moves }: MoveHistoryProps) {
  const rows = [] as { number: number; white?: string; black?: string }[];
  for (let i = 0; i < moves.length; i += 2) {
    rows.push({
      number: i / 2 + 1,
      white: moves[i] ? formatMove(moves[i]) : undefined,
      black: moves[i + 1] ? formatMove(moves[i + 1]) : undefined,
    });
  }

  return (
    <section className="flex h-128 flex-col border border-white bg-gray-900 p-4">
      <h2 className="mb-3 text-sm uppercase tracking-widest">MOVE HISTORY</h2>
      <div className="overflow-y-auto pr-2 text-xs uppercase tracking-widest">
        {rows.map((row, idx) => (
          <div
            key={row.number}
            className={[
              "grid grid-cols-[3rem_1fr_1fr] border-b border-white/20 py-2",
              idx === rows.length - 1 ? "border-l-2 border-white pl-2" : "",
            ].join(" ")}
          >
            <span>{row.number}.</span>
            <span>{row.white ?? ""}</span>
            <span>{row.black ?? ""}</span>
          </div>
        ))}
      </div>
    </section>
  );
}
