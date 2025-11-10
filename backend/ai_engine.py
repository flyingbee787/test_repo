import random

class GomokuAI:
    def __init__(self, game_logic, difficulty="medium"):
        self.game = game_logic
        self.difficulty = difficulty
        self.board_size = 15

    def get_best_move(self):
        """根据难度获取最佳落子位置"""
        if self.difficulty == "easy":
            return self._easy_move()
        elif self.difficulty == "medium":
            return self._medium_move()
        elif self.difficulty == "hard":
            return self._hard_move()
        else:
            return self._medium_move()

    def _easy_move(self):
        """简单难度：随机落子"""
        empty_positions = []
        for i in range(self.board_size):
            for j in range(self.board_size):
                if self.game.board[i][j] == 0:
                    empty_positions.append((i, j))
        
        if empty_positions:
            return random.choice(empty_positions)
        return None

    def _medium_move(self):
        """中等难度：基于评估函数的落子"""
        best_score = -float('inf')
        best_move = None
        
        # 优先考虑中心区域
        center = self.board_size // 2
        for i in range(max(0, center-5), min(self.board_size, center+6)):
            for j in range(max(0, center-5), min(self.board_size, center+6)):
                if self.game.board[i][j] == 0:
                    # 评估在该位置落子的得分
                    score = self._evaluate_position(i, j, 2)  # AI是白子
                    if score > best_score:
                        best_score = score
                        best_move = (i, j)
        
        # 如果没有找到好的位置，使用简单策略
        if best_move is None:
            return self._easy_move()
            
        return best_move

    def _hard_move(self):
        """困难难度：使用Minimax算法"""
        # 简化版Minimax，只搜索2层
        _, move = self._minimax(2, -float('inf'), float('inf'), True)
        return move

    def _minimax(self, depth, alpha, beta, maximizing_player):
        """Minimax算法实现"""
        if depth == 0 or self.game.game_status != "playing":
            return self._evaluate_board(), None

        best_move = None
        
        if maximizing_player:
            max_eval = -float('inf')
            for i in range(self.board_size):
                for j in range(self.board_size):
                    if self.game.board[i][j] == 0:
                        # 尝试落子
                        self.game.board[i][j] = 2  # AI是白子
                        eval_score, _ = self._minimax(depth - 1, alpha, beta, False)
                        # 撤销落子
                        self.game.board[i][j] = 0
                        
                        if eval_score > max_eval:
                            max_eval = eval_score
                            best_move = (i, j)
                        
                        alpha = max(alpha, eval_score)
                        if beta <= alpha:
                            break
            return max_eval, best_move
        else:
            min_eval = float('inf')
            for i in range(self.board_size):
                for j in range(self.board_size):
                    if self.game.board[i][j] == 0:
                        # 尝试落子
                        self.game.board[i][j] = 1  # 玩家是黑子
                        eval_score, _ = self._minimax(depth - 1, alpha, beta, True)
                        # 撤销落子
                        self.game.board[i][j] = 0
                        
                        if eval_score < min_eval:
                            min_eval = eval_score
                            best_move = (i, j)
                        
                        beta = min(beta, eval_score)
                        if beta <= alpha:
                            break
            return min_eval, best_move

    def _evaluate_position(self, row, col, player):
        """评估在指定位置落子的得分"""
        score = 0
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        
        for dx, dy in directions:
            count = 1
            blocked = 0
            
            # 正方向检查
            r, c = row + dx, col + dy
            while 0 <= r < self.board_size and 0 <= c < self.board_size and self.game.board[r][c] == player:
                count += 1
                r += dx
                c += dy
            if not (0 <= r < self.board_size and 0 <= c < self.board_size) or self.game.board[r][c] != 0:
                blocked += 1
                
            # 反方向检查
            r, c = row - dx, col - dy
            while 0 <= r < self.board_size and 0 <= c < self.board_size and self.game.board[r][c] == player:
                count += 1
                r -= dx
                c -= dy
            if not (0 <= r < self.board_size and 0 <= c < self.board_size) or self.game.board[r][c] != 0:
                blocked += 1
                
            # 根据连子数和阻挡情况评分
            if count >= 5:
                score += 10000
            elif count == 4:
                score += 1000 if blocked == 0 else 100
            elif count == 3:
                score += 100 if blocked == 0 else 10
            elif count == 2:
                score += 10 if blocked == 0 else 1
                
        return score

    def _evaluate_board(self):
        """评估整个棋盘局势"""
        # 简化的棋盘评估
        ai_score = 0
        player_score = 0
        
        for i in range(self.board_size):
            for j in range(self.board_size):
                if self.game.board[i][j] == 2:  # AI是白子
                    ai_score += self._evaluate_position(i, j, 2)
                elif self.game.board[i][j] == 1:  # 玩家是黑子
                    player_score += self._evaluate_position(i, j, 1)
                    
        return ai_score - player_score