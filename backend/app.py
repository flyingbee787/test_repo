from flask import Flask, jsonify, request
from flask_cors import CORS
from game_logic import GomokuGame
from ai_engine import GomokuAI
import threading

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 创建全局游戏实例和锁
game = GomokuGame()
ai = GomokuAI(game)
game_lock = threading.Lock()  # 添加锁防止并发访问

@app.route('/')
def index():
    return jsonify({"message": "五子棋游戏API服务器正在运行"})

@app.route('/api/game/start', methods=['POST'])
def start_game():
    """开始新游戏"""
    with game_lock:  # 使用锁保护游戏状态
        data = request.get_json()
        mode = data.get('mode', 'pvp')
        difficulty = data.get('difficulty', 'medium')
        
        game.reset_game()
        game.set_game_mode(mode)
        game.set_ai_difficulty(difficulty)
        
        return jsonify(game.get_game_state())

@app.route('/api/game/restart', methods=['POST'])
def restart_game():
    """重新开始游戏"""
    with game_lock:  # 使用锁保护游戏状态
        game.reset_game()
        return jsonify(game.get_game_state())

@app.route('/api/game/status', methods=['GET'])
def get_game_status():
    """获取游戏状态"""
    with game_lock:  # 使用锁保护游戏状态
        return jsonify(game.get_game_state())

@app.route('/api/game/move', methods=['POST'])
def make_move():
    """玩家落子"""
    with game_lock:  # 使用锁保护游戏状态
        data = request.get_json()
        row = data.get('row')
        col = data.get('col')
        
        if row is None or col is None:
            return jsonify({"error": "缺少行或列参数"}), 400
        
        if game.make_move(row, col):
            return jsonify(game.get_game_state())
        else:
            return jsonify({"error": "无效的落子位置"}), 400

@app.route('/api/game/ai-move', methods=['POST'])
def ai_move():
    """AI落子"""
    with game_lock:  # 使用锁保护游戏状态
        if game.game_mode != "ai" or game.current_player != 2 or game.game_status != "playing":
            return jsonify({"error": "当前不是AI落子时间"}), 400
        
        # 获取AI最佳落子位置
        ai.difficulty = game.ai_difficulty
        move = ai.get_best_move()
        
        if move:
            row, col = move
            game.make_move(row, col)
            return jsonify({
                "move": {"row": row, "col": col},
                "game_state": game.get_game_state()
            })
        else:
            return jsonify({"error": "AI无法找到有效落子位置"}), 400

@app.route('/api/game/undo', methods=['POST'])
def undo_move():
    """悔棋"""
    with game_lock:  # 使用锁保护游戏状态
        if game.undo_move():
            return jsonify(game.get_game_state())
        else:
            return jsonify({"error": "无法悔棋"}), 400

@app.route('/api/game/mode', methods=['POST'])
def set_game_mode():
    """设置游戏模式"""
    with game_lock:  # 使用锁保护游戏状态
        data = request.get_json()
        mode = data.get('mode')
        
        if game.set_game_mode(mode):
            return jsonify(game.get_game_state())
        else:
            return jsonify({"error": "无效的游戏模式"}), 400

@app.route('/api/game/difficulty', methods=['POST'])
def set_ai_difficulty():
    """设置AI难度"""
    with game_lock:  # 使用锁保护游戏状态
        data = request.get_json()
        difficulty = data.get('difficulty')
        
        if game.set_ai_difficulty(difficulty):
            return jsonify(game.get_game_state())
        else:
            return jsonify({"error": "无效的AI难度"}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)