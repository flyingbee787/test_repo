class GomokuGame {
    constructor() {
        this.board = Array(15).fill().map(() => Array(15).fill(0));
        this.currentPlayer = 1; // 1表示黑子，2表示白子
        this.gameStatus = 'waiting'; // waiting, playing, black_win, white_win, draw
        this.gameMode = 'pvp'; // pvp or ai
        this.aiDifficulty = 'medium';
        this.moveHistory = [];
    }

    initializeGame(gameState) {
        this.board = gameState.board;
        this.currentPlayer = gameState.current_player === 'black' ? 1 : 2;
        this.gameStatus = gameState.game_status;
        this.gameMode = gameState.game_mode;
        this.aiDifficulty = gameState.ai_difficulty;
        this.moveHistory = gameState.move_history;
    }

    updateGameState(gameState) {
        this.board = gameState.board;
        this.currentPlayer = gameState.current_player === 'black' ? 1 : 2;
        this.gameStatus = gameState.game_status;
        this.gameMode = gameState.game_mode;
        this.aiDifficulty = gameState.ai_difficulty;
        this.moveHistory = gameState.move_history;
    }

    makeMove(row, col) {
        if (this.board[row][col] === 0 && this.gameStatus === 'playing') {
            this.board[row][col] = this.currentPlayer;
            this.moveHistory.push({ row, col, player: this.currentPlayer });
            
            // 切换玩家
            this.currentPlayer = this.currentPlayer === 1 ? 2 : 1;
            return true;
        }
        return false;
    }

    isAITurn() {
        return this.gameMode === 'ai' && this.currentPlayer === 2 && this.gameStatus === 'playing';
    }

    isGameEnded() {
        return this.gameStatus === 'black_win' || this.gameStatus === 'white_win' || this.gameStatus === 'draw';
    }
}