import axios from "axios";

import { API_BASE_URL } from "@/lib/constants";
import type {
  ActiveGameSummary,
  CreateGameResponse,
  GameState,
  JoinGameResponse,
} from "@/lib/types";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

export async function createGame(payload: {
  white_player: string;
  black_player: string;
}): Promise<CreateGameResponse> {
  const response = await api.post<CreateGameResponse>("/api/games", payload);
  return response.data;
}

export async function listGames(): Promise<ActiveGameSummary[]> {
  const response = await api.get<{ games: ActiveGameSummary[] }>("/api/games");
  return response.data.games;
}

export async function joinGame(
  gameId: string,
  playerName: string,
): Promise<JoinGameResponse> {
  const response = await api.post<JoinGameResponse>(`/api/games/${gameId}/join`, {
    player_name: playerName,
  });
  return response.data;
}

export async function getGame(gameId: string): Promise<GameState> {
  const response = await api.get<GameState>(`/api/games/${gameId}`);
  return response.data;
}

export async function getValidMoves(
  gameId: string,
  row: number,
  col: number,
): Promise<[number, number][]> {
  const response = await api.get<{ valid_moves: [number, number][] }>(
    `/api/games/${gameId}/moves/${row}/${col}`,
  );
  return response.data.valid_moves;
}

export async function makeMove(
  gameId: string,
  from: [number, number],
  to: [number, number],
  promotion?: "Q" | "R" | "B" | "N",
): Promise<GameState> {
  const response = await api.post<GameState>(`/api/games/${gameId}/move`, {
    from,
    to,
    promotion,
  });
  return response.data;
}

export async function promote(
  gameId: string,
  choice: "Q" | "R" | "B" | "N",
): Promise<GameState> {
  const response = await api.post<GameState>(`/api/games/${gameId}/promote`, {
    choice,
  });
  return response.data;
}

export async function resign(gameId: string, player: string): Promise<GameState> {
  const response = await api.post<GameState>(`/api/games/${gameId}/resign`, {
    player,
  });
  return response.data;
}
