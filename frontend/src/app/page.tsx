"use client";

import { GamePage } from "@/components/GamePage";
import { PlayerSetup } from "@/components/PlayerSetup";
import { useGameStore } from "@/store/gameStore";

export default function Home() {
  const gameState = useGameStore((s) => s.gameState);

  if (!gameState) {
    return <PlayerSetup />;
  }

  return <GamePage />;
}
