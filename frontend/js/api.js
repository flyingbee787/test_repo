const API_BASE = 'http://localhost:5000/api';

class GameAPI {
    static async startGame(mode, difficulty) {
        const response = await fetch(`${API_BASE}/game/start`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ mode, difficulty }),
        });
        return response.json();
    }

    static async restartGame() {
        const response = await fetch(`${API_BASE}/game/restart`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
        });
        return response.json();
    }

    static async getGameStatus() {
        const response = await fetch(`${API_BASE}/game/status`);
        return response.json();
    }

    static async makeMove(row, col) {
        const response = await fetch(`${API_BASE}/game/move`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ row, col }),
        });
        return response.json();
    }

    static async makeAIMove() {
        const response = await fetch(`${API_BASE}/game/ai-move`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
        });
        return response.json();
    }

    static async undoMove() {
        const response = await fetch(`${API_BASE}/game/undo`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
        });
        return response.json();
    }

    static async setGameMode(mode) {
        const response = await fetch(`${API_BASE}/game/mode`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ mode }),
        });
        return response.json();
    }

    static async setAIDifficulty(difficulty) {
        const response = await fetch(`${API_BASE}/game/difficulty`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ difficulty }),
        });
        return response.json();
    }
}