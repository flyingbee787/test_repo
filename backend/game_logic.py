class GomokuGame:
    def __init__(self):
        # 初始化15x15棋盘，0表示空位，1表示黑子，2表示白子
        self.board = [[0 for _ in range(15)] for _ in range(15)]
        self.current_player = 1  # 1表示黑子，2表示白子
        self.game_status = "playing"  # playing, black_win, white_win, draw
        self.move_history = []  # 记录落子历史
        self.game_mode = "pvp"  # pvp or ai
        self.ai_difficulty = "medium"  # easy, medium, hard

    def make_move(self, row, col):
        """玩家落子"""
        # 检查位置是否有效且游戏正在进行
        if not (0 <= row < 15 and 0 <= col < 15) or self.board[row][col] != 0 or self.game_status != "playing":
            return False
        
        self.board[row][col] = self.current_player
        self.move_history.append({
            "row": row,
            "col": col,
            "player": self.current_player
        })
        
        # 检查是否获胜
        if self.check_win(row, col):
            self.game_status = "black_win" if self.current_player == 1 else "white_win"
        else:
            # 切换玩家
            self.current_player = 2 if self.current_player == 1 else 1
            
        return True

    def check_win(self, row, col):
        """检查是否获胜"""
        player = self.board[row][col]
        directions = [
            [(0, 1), (0, -1)],  # 水平
            [(1, 0), (-1, 0)],  # 垂直
            [(1, 1), (-1, -1)], # 主对角线
            [(1, -1), (-1, 1)]  # 副对角线
        ]
        
        for direction_pair in directions:
            count = 1  # 包含当前落子
            for direction in direction_pair:
                dx, dy = direction
                r, c = row + dx, col + dy
                while 0 <= r < 15 and 0 <= c < 15 and self.board[r][c] == player:
                    count += 1
                    r += dx
                    c += dy
            if count >= 5:
                return True
        return False

    def undo_move(self):
        """悔棋"""
        if not self.move_history or self.game_status != "playing":
            return False
            
        last_move = self.move_history.pop()
        self.board[last_move["row"]][last_move["col"]] = 0
        self.current_player = last_move["player"]
        return True

    def reset_game(self):
        """重置游戏"""
        self.__init__()
        if self.game_mode == "ai":
            self.ai_difficulty = self.ai_difficulty

    def get_game_state(self):
        """获取游戏状态"""
        return {
            "board": self.board,
            "current_player": "black" if self.current_player == 1 else "white",
            "game_mode": self.game_mode,
            "game_status": self.game_status,
            "move_history": self.move_history,
            "ai_difficulty": self.ai_difficulty
        }

    def set_game_mode(self, mode):
        """设置游戏模式"""
        if mode in ["pvp", "ai"]:
            self.game_mode = mode
            return True
        return False

    def set_ai_difficulty(self, difficulty):
        """设置AI难度"""
        if difficulty in ["easy", "medium", "hard"]:
            self.ai_difficulty = difficulty
            return True
        return False