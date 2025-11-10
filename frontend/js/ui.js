const game = new GomokuGame();
let canvas, ctx;
let isMakingMove = false; // 添加防重复点击标志

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', function() {
    canvas = document.getElementById('chessboard');
    ctx = canvas.getContext('2d');
    
    // 绑定事件监听器
    bindEventListeners();
    
    // 绘制初始棋盘
    drawChessboard();
});

function bindEventListeners() {
    // 开始游戏按钮
    document.getElementById('start-btn').addEventListener('click', startGame);
    
    // 重新开始按钮
    document.getElementById('restart-btn').addEventListener('click', restartGame);
    
    // 悔棋按钮
    document.getElementById('undo-btn').addEventListener('click', undoMove);
    
    // 再来一局按钮
    document.getElementById('play-again-btn').addEventListener('click', playAgain);
    
    // 游戏模式选择
    document.querySelectorAll('input[name="game-mode"]').forEach(radio => {
        radio.addEventListener('change', function() {
            const aiDifficulty = document.getElementById('ai-difficulty');
            aiDifficulty.style.display = this.value === 'ai' ? 'block' : 'none';
        });
    });
    
    // 棋盘点击事件
    canvas.addEventListener('click', handleCanvasClick);
}

async function startGame() {
    const mode = document.querySelector('input[name="game-mode"]:checked').value;
    const difficulty = document.getElementById('difficulty-select').value;
    
    try {
        const gameState = await GameAPI.startGame(mode, difficulty);
        game.initializeGame(gameState);
        updateUI();
        drawChessboard();
        
        // 如果是AI模式且AI先手
        if (game.isAITurn()) {
            await makeAIMove();
        }
    } catch (error) {
        console.error('开始游戏失败:', error);
    }
}

async function restartGame() {
    try {
        const gameState = await GameAPI.restartGame();
        game.initializeGame(gameState);
        updateUI();
        drawChessboard();
        
        // 如果是AI模式且AI先手
        if (game.isAITurn()) {
            await makeAIMove();
        }
    } catch (error) {
        console.error('重新开始游戏失败:', error);
    }
}

async function handleCanvasClick(event) {
    // 防止重复点击
    if (isMakingMove || game.gameStatus !== 'playing') return;
    
    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;
    
    // 计算点击的棋盘位置
    const cellSize = canvas.width / 15;
    const col = Math.round(x / cellSize);
    const row = Math.round(y / cellSize);
    
    // 确保点击位置在棋盘范围内且该位置为空
    if (row >= 0 && row < 15 && col >= 0 && col < 15 && game.board[row][col] === 0) {
        isMakingMove = true; // 设置标志防止重复点击
        await makePlayerMove(row, col);
        isMakingMove = false; // 重置标志
    }
}

async function makePlayerMove(row, col) {
    try {
        const gameState = await GameAPI.makeMove(row, col);
        game.updateGameState(gameState);
        drawChessboard();
        updateUI();
        
        // 如果是AI模式，触发AI落子
        if (game.isAITurn()) {
            setTimeout(async () => {
                await makeAIMove();
            }, 500); // 延迟0.5秒，给人反应时间
        }
    } catch (error) {
        console.error('落子失败:', error);
        isMakingMove = false; // 出错时也要重置标志
    }
}

async function makeAIMove() {
    // 防止重复调用
    if (isMakingMove) return;
    
    try {
        isMakingMove = true; // 设置标志防止重复点击
        const response = await GameAPI.makeAIMove();
        if (response.move) {
            game.updateGameState(response.game_state);
            drawChessboard();
            updateUI();
        }
    } catch (error) {
        console.error('AI落子失败:', error);
    } finally {
        isMakingMove = false; // 重置标志
    }
}

async function undoMove() {
    // 防止在落子过程中悔棋
    if (isMakingMove) return;
    
    try {
        isMakingMove = true; // 设置标志防止重复点击
        const gameState = await GameAPI.undoMove();
        game.updateGameState(gameState);
        drawChessboard();
        updateUI();
    } catch (error) {
        console.error('悔棋失败:', error);
    } finally {
        isMakingMove = false; // 重置标志
    }
}

function playAgain() {
    document.getElementById('winner-message').style.display = 'none';
    restartGame();
}

function updateUI() {
    // 更新当前玩家显示
    const playerDisplay = document.getElementById('current-player');
    if (game.gameStatus === 'playing') {
        const playerText = game.currentPlayer === 1 ? '黑子回合' : '白子回合';
        playerDisplay.textContent = playerText;
        playerDisplay.style.color = game.currentPlayer === 1 ? '#000' : '#fff';
        playerDisplay.style.backgroundColor = game.currentPlayer === 1 ? '#f0f0f0' : '#333';
    } else {
        playerDisplay.textContent = '游戏结束';
    }
    
    // 更新游戏状态显示
    const statusDisplay = document.getElementById('game-status');
    switch (game.gameStatus) {
        case 'waiting':
            statusDisplay.textContent = '等待开始';
            break;
        case 'playing':
            statusDisplay.textContent = '进行中';
            break;
        case 'black_win':
            statusDisplay.textContent = '黑子获胜';
            showWinnerMessage('黑子获胜！');
            break;
        case 'white_win':
            statusDisplay.textContent = '白子获胜';
            showWinnerMessage('白子获胜！');
            break;
        case 'draw':
            statusDisplay.textContent = '平局';
            showWinnerMessage('平局！');
            break;
        default:
            statusDisplay.textContent = '-';
    }
    
    // 更新按钮状态
    const isPlaying = game.gameStatus === 'playing';
    document.getElementById('undo-btn').disabled = !isPlaying;
}

function showWinnerMessage(message) {
    document.getElementById('winner-text').textContent = message;
    document.getElementById('winner-message').style.display = 'block';
}

function drawChessboard() {
    const cellSize = canvas.width / 15;
    
    // 清空画布
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    // 绘制棋盘背景
    ctx.fillStyle = '#f0d9b5';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    
    // 绘制网格线
    ctx.strokeStyle = '#000';
    ctx.lineWidth = 1;
    
    for (let i = 0; i < 15; i++) {
        // 垂直线
        ctx.beginPath();
        ctx.moveTo(i * cellSize, 0);
        ctx.lineTo(i * cellSize, canvas.height);
        ctx.stroke();
        
        // 水平线
        ctx.beginPath();
        ctx.moveTo(0, i * cellSize);
        ctx.lineTo(canvas.width, i * cellSize);
        ctx.stroke();
    }
    
    // 绘制棋子
    for (let row = 0; row < 15; row++) {
        for (let col = 0; col < 15; col++) {
            const value = game.board[row][col];
            if (value !== 0) {
                drawChessPiece(row, col, value);
            }
        }
    }
}

function drawChessPiece(row, col, player) {
    const cellSize = canvas.width / 15;
    const x = col * cellSize;
    const y = row * cellSize;
    const radius = cellSize / 2 - 2;
    
    ctx.beginPath();
    ctx.arc(x, y, radius, 0, 2 * Math.PI);
    
    if (player === 1) { // 黑子
        ctx.fillStyle = '#000';
        ctx.fill();
        ctx.strokeStyle = '#000';
        ctx.stroke();
    } else { // 白子
        ctx.fillStyle = '#fff';
        ctx.fill();
        ctx.strokeStyle = '#000';
        ctx.stroke();
    }
}