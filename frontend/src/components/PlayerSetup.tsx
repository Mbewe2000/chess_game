"use client";

import { useEffect, useState } from "react";

import { createGame, joinGame, listGames } from "@/lib/api";
import type { ActiveGameSummary, PieceColor } from "@/lib/types";
import { useGameStore } from "@/store/gameStore";

export function PlayerSetup() {
  const setGame = useGameStore((s) => s.setGame);

  const [playerOne, setPlayerOne] = useState("");
  const [playerTwo, setPlayerTwo] = useState("");
  const [playerOneColor, setPlayerOneColor] = useState<PieceColor>("white");
  const [joinName, setJoinName] = useState("");
  const [activeGames, setActiveGames] = useState<ActiveGameSummary[]>([]);
  const [error, setError] = useState<string | null>(null);

  async function refreshActiveGames() {
    const games = await listGames().catch(() => []);
    setActiveGames(games);
  }

  useEffect(() => {
    refreshActiveGames();
  }, []);

  async function handleStartGame() {
    const p1 = playerOne.trim();
    const p2 = playerTwo.trim();

    if (!p1 || !p2) {
      setError("BOTH PLAYER NAMES ARE REQUIRED");
      return;
    }

    if (p1.toLowerCase() === p2.toLowerCase()) {
      setError("PLAYER NAMES MUST DIFFER");
      return;
    }

    setError(null);

    const whiteName = playerOneColor === "white" ? p1 : p2;
    const blackName = playerOneColor === "black" ? p1 : p2;

    const result = await createGame({
      white_player: whiteName,
      black_player: blackName,
    }).catch(() => null);

    if (!result) {
      setError("FAILED TO CREATE GAME");
      return;
    }

    const localColor: PieceColor = playerOneColor;
    setGame({
      game_id: result.game_id,
      gameState: result.game,
      players: { white: whiteName, black: blackName },
      localPlayerColor: localColor,
    });
  }

  async function handleJoinGame(gameId: string) {
    const name = joinName.trim();
    if (!name) {
      setError("YOUR NAME IS REQUIRED TO JOIN");
      return;
    }

    setError(null);

    const result = await joinGame(gameId, name).catch(() => null);
    if (!result) {
      setError("FAILED TO JOIN GAME. NAME MUST MATCH WHITE OR BLACK PLAYER.");
      return;
    }

    setGame({
      game_id: result.game_id,
      gameState: result.game,
      players: {
        white: result.game.white_player,
        black: result.game.black_player,
      },
      localPlayerColor: result.color,
    });
  }

  return (
    <section className="mx-auto flex w-full max-w-2xl flex-col gap-6 border border-white bg-gray-900 p-6">
      <h1 className="text-center text-xl uppercase tracking-widest">PLAYER SETUP</h1>

      <div className="grid gap-4 md:grid-cols-2">
        <label className="flex flex-col gap-2 text-xs uppercase tracking-widest">
          PLAYER 1
          <input
            value={playerOne}
            onChange={(e) => setPlayerOne(e.target.value)}
            className="border border-white bg-black px-3 py-2 text-white outline-none"
            placeholder="PLAYER 1"
          />
        </label>

        <label className="flex flex-col gap-2 text-xs uppercase tracking-widest">
          PLAYER 2
          <input
            value={playerTwo}
            onChange={(e) => setPlayerTwo(e.target.value)}
            className="border border-white bg-black px-3 py-2 text-white outline-none"
            placeholder="PLAYER 2"
          />
        </label>
      </div>

      <fieldset className="border border-white p-3">
        <legend className="px-2 text-xs uppercase tracking-widest">
          PLAYER 1 COLOR
        </legend>
        <div className="flex gap-4 text-xs uppercase tracking-widest">
          <label className="flex items-center gap-2">
            <input
              type="radio"
              checked={playerOneColor === "white"}
              onChange={() => setPlayerOneColor("white")}
            />
            WHITE
          </label>
          <label className="flex items-center gap-2">
            <input
              type="radio"
              checked={playerOneColor === "black"}
              onChange={() => setPlayerOneColor("black")}
            />
            BLACK
          </label>
        </div>
      </fieldset>

      {error ? (
        <p className="border border-white bg-black p-2 text-xs uppercase tracking-widest text-white">
          {error}
        </p>
      ) : null}

      <button
        type="button"
        onClick={handleStartGame}
        className="border border-black bg-white px-4 py-3 text-sm tracking-widest text-black transition-colors hover:bg-black hover:text-white"
      >
        START GAME
      </button>

      <div className="border border-white p-4">
        <div className="mb-3 flex items-center justify-between">
          <h2 className="text-sm uppercase tracking-widest">ACTIVE GAMES</h2>
          <button
            type="button"
            onClick={refreshActiveGames}
            className="border border-black bg-white px-3 py-1 text-xs tracking-widest text-black transition-colors hover:bg-black hover:text-white"
          >
            REFRESH
          </button>
        </div>

        <label className="mb-3 flex flex-col gap-2 text-xs uppercase tracking-widest">
          YOUR NAME
          <input
            value={joinName}
            onChange={(e) => setJoinName(e.target.value)}
            className="border border-white bg-black px-3 py-2 text-white outline-none"
            placeholder="ENTER WHITE OR BLACK PLAYER NAME"
          />
        </label>

        <div className="grid gap-2">
          {activeGames.length === 0 ? (
            <p className="text-xs uppercase tracking-widest">NO ACTIVE GAMES</p>
          ) : (
            activeGames.map((game) => (
              <div
                key={game.game_id}
                className="flex flex-col gap-2 border border-white p-3 text-xs uppercase tracking-widest"
              >
                <p>GAME: {game.game_id.slice(0, 8)}</p>
                <p>WHITE: {game.white_player}</p>
                <p>BLACK: {game.black_player}</p>
                <p>STATUS: {game.status}</p>
                <button
                  type="button"
                  onClick={() => handleJoinGame(game.game_id)}
                  className="border border-black bg-white px-3 py-2 text-xs tracking-widest text-black transition-colors hover:bg-black hover:text-white"
                >
                  JOIN GAME
                </button>
              </div>
            ))
          )}
        </div>
      </div>
    </section>
  );
}
