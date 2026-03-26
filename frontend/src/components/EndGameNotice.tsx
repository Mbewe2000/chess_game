"use client";

interface EndGameNoticeProps {
  winner: string | null;
  onGoToStart: () => void;
}

export function EndGameNotice({ winner, onGoToStart }: EndGameNoticeProps) {
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-80 p-4">
      <div className="w-full max-w-md border border-white bg-gray-900 p-6 text-white">
        <h3 className="mb-3 text-center text-lg uppercase tracking-widest">
          GAME OVER
        </h3>
        <p className="mb-6 text-center text-xs uppercase tracking-widest">
          {winner ? `${winner.toUpperCase()} WINS` : "CHECKMATE"}
        </p>
        <button
          type="button"
          onClick={onGoToStart}
          className="w-full border border-black bg-white px-4 py-3 text-sm tracking-widest text-black transition-colors hover:bg-black hover:text-white"
        >
          GO TO START SCREEN
        </button>
      </div>
    </div>
  );
}
