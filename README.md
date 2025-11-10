# 五子棋网页游戏 - 需求规格说明书

## 1. 项目概述

### 1.1 项目简介
一个基于Web的五子棋游戏，支持人机对战(PvE)和双人对战(PvP)两种模式。玩家可以在网页上进行五子棋对战，体验经典棋类游戏的乐趣。

### 1.2 核心目标
- 实现完整的五子棋游戏规则
- 提供流畅的用户交互体验
- 构建智能的AI对手系统
- 支持跨平台访问(桌面端和移动端)

## 2. 功能需求

### 2.1 游戏模式
- **双人对战模式(PvP)**：两名玩家在同一设备上轮流落子
- **人机对战模式(PvE)**：玩家与AI对战，AI具备智能落子能力

### 2.2 核心功能
- **标准棋盘**：15×15标准五子棋棋盘
- **胜负判定**：横、竖、斜方向连续五子即获胜
- **状态显示**：当前玩家回合、游戏状态、获胜信息
- **游戏控制**：开始新游戏、重新开始、切换模式
- **悔棋功能**：支持悔棋操作(仅限当前回合)

### 2.3 AI智能系统
- **难度等级**：
  - 简单(Easy)：基础随机落子策略
  - 中等(Medium)：基于位置评估的落子策略
  - 困难(Hard)：基于Minimax算法和Alpha-Beta剪枝的高级策略
- **响应时间**：< 2秒

## 3. 技术架构

### 3.1 后端技术栈
- **编程语言**: Python 3.11.7
- **Web框架**: Flask
- **API规范**: RESTful API
- **依赖库**: 
  - numpy (数值计算)
  - flask (Web框架)
  - flask-cors (跨域支持)

### 3.2 前端技术栈
- **核心语言**: HTML5 + CSS3 + JavaScript (ES6+)
- **响应式设计**: 支持移动端访问
- **交互效果**: CSS3动画 + JavaScript事件处理

### 3.3 项目目录结构
```
gomoku-web/
├── backend/
│   ├── app.py              # Flask主应用入口
│   ├── game_logic.py       # 游戏核心逻辑实现
│   ├── ai_engine.py        # AI算法引擎实现
│   └── requirements.txt    # Python依赖声明
├── frontend/
│   ├── index.html          # 主页面模板
│   ├── css/
│   │   └── style.css       # 样式表文件
│   ├── js/
│   │   ├── game.js         # 游戏核心逻辑
│   │   ├── ui.js           # 用户界面交互
│   │   └── api.js          # 后端API调用封装
│   └── assets/             # 静态资源文件夹
└── README.md               # 项目说明文档
```

## 4. API接口规范

### 4.1 游戏管理接口
| 接口路径 | 请求方法 | 功能说明 |
|---------|---------|---------|
| `/api/game/start` | POST | 初始化新游戏 |
| `/api/game/restart` | POST | 重新开始游戏 |
| `/api/game/status` | GET | 获取当前游戏状态 |

### 4.2 对战操作接口
| 接口路径 | 请求方法 | 功能说明 |
|---------|---------|---------|
| `/api/game/move` | POST | 玩家落子操作 |
| `/api/game/ai-move` | POST | 触发AI落子(人机模式) |
| `/api/game/undo` | POST | 执行悔棋操作 |

### 4.3 模式设置接口
| 接口路径 | 请求方法 | 功能说明 |
|---------|---------|---------|
| `/api/game/mode` | POST | 切换游戏模式(PvP/PvE) |
| `/api/game/difficulty` | POST | 设置AI难度等级 |

## 5. 数据结构定义

### 5.1 游戏状态对象(GameState)
```json
{
  "board": [[0,0,0,...],[0,1,0,...],...],  // 15x15二维数组，0为空位，1为黑子，2为白子
  "current_player": "black",               // 当前玩家("black"或"white")
  "game_mode": "pvp",                      // 游戏模式("pvp"或"ai")
  "game_status": "playing",                // 游戏状态("playing"/"black_win"/"white_win"/"draw")
  "move_history": [],                      // 落子历史记录[{row,col,player},...]
  "ai_difficulty": "medium"                // AI难度("easy"/"medium"/"hard")
}
```

### 5.2 请求参数示例
#### 开始游戏
```json
{
  "mode": "pvp",
  "difficulty": "medium"
}
```

#### 玩家落子
```json
{
  "row": 7,
  "col": 7
}
```

## 6. 性能与兼容性要求

### 6.1 性能指标
- AI落子响应时间：< 2秒
- 页面加载时间：< 3秒
- 内存占用：< 100MB

### 6.2 兼容性要求
- 浏览器兼容：Chrome、Firefox、Safari、Edge最新版本
- 移动端适配：iOS Safari、Android Chrome
- 屏幕分辨率：支持从320px到4K的各种屏幕尺寸

## 7. 开发环境与部署

### 7.1 环境要求
- Python 3.8+
- Node.js (可选，用于构建工具)
- 现代浏览器(Chrome、Firefox、Safari、Edge)

### 7.2 安装步骤
1. 克隆项目源码
   ```bash
   git clone <项目地址>
   cd gomoku-web
   ```

2. 安装后端依赖
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. 启动后端服务
   ```bash
   python app.py
   ```

4. 访问前端页面
   ```
   在浏览器中打开 frontend/index.html
   ```

## 8. 扩展功能规划

### 8.1 短期规划
- [ ] 游戏记录和回放功能
- [ ] 多种棋盘和棋子主题

### 8.2 中长期规划
- [ ] 在线网络对战
- [ ] 玩家积分排名系统
- [ ] 音效反馈系统
- [ ] 观战模式
- [ ] 棋局分析功能