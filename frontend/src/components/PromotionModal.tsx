"use client";

import { promote } from "@/lib/api";
import { PIECE_UNICODE } from "@/lib/constants";
import type { PieceColor } from "@/lib/types";

interface PromotionModalProps {
  gameId: string;
  color: PieceColor;
  onPromoted: (snapshot: any) => void;
}

const choices: Array<"Q" | "R" | "B" | "N"> = ["Q", "R", "B", "N"];

export function PromotionModal({ gameId, color, onPromoted }: PromotionModalProps) {
  async function choose(choice: "Q" | "R" | "B" | "N") {
    const snapshot = await promote(gameId, choice).catch(() => null);
    if (snapshot) {
      onPromoted(snapshot);
    }
  }

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-80 p-4">
      <div className="w-full max-w-md border border-black bg-white p-6 text-black">
        <h3 className="mb-4 text-center text-sm uppercase tracking-widest">CHOOSE PROMOTION</h3>
        <div className="grid grid-cols-4 gap-3">
          {choices.map((choice) => (
            <button
              key={choice}
              type="button"
              onClick={() => choose(choice)}
              className="flex h-20 items-center justify-center border border-black text-4xl text-black transition-colors hover:bg-black hover:text-white"
            >
              {PIECE_UNICODE[color][choice]}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
