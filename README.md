# Chess Game

A full-stack two-player chess application with a Flask backend and a Next.js frontend.

## Project Structure

- `chess-api/` - Flask API, chess engine logic, and tests
- `frontend/` - Next.js UI (App Router, TypeScript, Tailwind CSS)

## Features

- Full chess move validation
  - Standard piece movement
  - Castling
  - En passant
  - Promotion
  - Check, checkmate, stalemate, and draw detection
- Real-time updates with Socket.IO
- Multiplayer across tabs/windows/browsers
  - Active games list
  - Join an existing game as white or black based on player name
- Persistent frontend game session across page reloads

## Tech Stack

### Backend

- Flask
- Flask-SocketIO
- Flask-CORS
- Pytest

### Frontend

- Next.js (App Router)
- TypeScript
- Tailwind CSS
- Zustand
- Axios
- Socket.IO client

## Prerequisites

- Python 3.11+
- Node.js 18+
- npm

## Backend Setup

1. Go to the backend folder.

```bash
cd chess-api
```

2. Create and activate a virtual environment.

Windows (PowerShell):

```powershell
python -m venv ../venv
../venv/Scripts/Activate.ps1
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Run the backend server.

```bash
python run.py
```

Backend default URL: `http://localhost:5000`

## Frontend Setup

1. Open a new terminal and go to the frontend folder.

```bash
cd frontend
```

2. Install dependencies.

```bash
npm install
```

3. Create environment file (optional, if you need custom API URL).

```bash
# frontend/.env.local
NEXT_PUBLIC_API_URL=http://localhost:5000
```

4. Start the frontend.

```bash
npm run dev
```

Frontend default URL: `http://localhost:3000`

## Running Tests

From `chess-api/`:

```bash
pytest -q
```

## API Overview

Base URL: `http://localhost:5000/api`

- `POST /games` - create a game
- `GET /games` - list active games
- `POST /games/:game_id/join` - join game by player name and receive color
- `GET /games/:game_id` - fetch current game state
- `GET /games/:game_id/moves/:row/:col` - valid moves for a piece
- `POST /games/:game_id/move` - make a move
- `POST /games/:game_id/promote` - choose promotion piece
- `POST /games/:game_id/resign` - resign game

## Multiplayer Flow

1. Player 1 creates a game and chooses their side.
2. Player 2 opens another tab/window/browser.
3. Player 2 uses Active Games list to join with their player name.
4. Both clients receive live board updates through Socket.IO.

## Notes

- The frontend stores game session data in localStorage so page reload does not drop the current game.
- If your browser has stale state during development, clear localStorage for the site and reload.

## License

This project is licensed under the MIT License.

See the `LICENSE` file at the repository root for full text.
