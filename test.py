from __future__ import annotations

from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>RL Grid World Homework</title>
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            padding: 24px;
            font-family: Arial, Helvetica, sans-serif;
            background: #f4f7fb;
            color: #1f2937;
        }
        .container {
            max-width: 1380px;
            margin: 0 auto;
            display: grid;
            grid-template-columns: 340px 1fr;
            gap: 24px;
        }
        .panel, .board-panel {
            background: #ffffff;
            border-radius: 18px;
            padding: 20px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
        }
        h1, h2, h3 { margin-top: 0; }
        .subtitle {
            color: #4b5563;
            font-size: 14px;
            line-height: 1.6;
            margin-top: -8px;
            margin-bottom: 18px;
        }
        .control-group { margin-bottom: 16px; }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: 700;
        }
        input, button, select {
            width: 100%;
            padding: 10px 12px;
            border-radius: 10px;
            border: 1px solid #cfd7e6;
            font-size: 15px;
        }
        input { background: #fff; }
        button {
            border: none;
            cursor: pointer;
            background: #2563eb;
            color: white;
            font-weight: 700;
            transition: 0.2s ease;
        }
        button:hover { opacity: 0.93; }
        .secondary { background: #64748b; }
        .success { background: #0f9d58; }
        .warning { background: #f59e0b; color: #111827; }
        .mode-buttons, .action-buttons {
            display: grid;
            gap: 10px;
        }
        .mode-buttons button.active {
            outline: 3px solid #b9d3ff;
        }
        .status-box, .info-box {
            background: #eef4ff;
            border-radius: 12px;
            padding: 12px;
            font-size: 14px;
            line-height: 1.6;
        }
        .info-box {
            background: #f8fafc;
            margin-top: 12px;
        }
        .legend {
            display: grid;
            gap: 8px;
            margin-top: 14px;
            font-size: 14px;
        }
        .legend-item {
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .color-box {
            width: 18px;
            height: 18px;
            border-radius: 4px;
            border: 1px solid #9aa4b2;
            flex-shrink: 0;
        }
        .board-toolbar {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 16px;
        }
        .board-toolbar button {
            width: auto;
            padding: 10px 16px;
        }
        .grid {
            display: grid;
            gap: 4px;
            width: fit-content;
            background: #d9e2ef;
            padding: 4px;
            border-radius: 14px;
        }
        .cell {
            width: 86px;
            height: 86px;
            background: white;
            border-radius: 10px;
            border: 1px solid #dbe3ee;
            position: relative;
            cursor: pointer;
            user-select: none;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: transform 0.08s ease;
        }
        .cell:hover { transform: scale(1.02); }
        .cell.start { background: #7edc82; }
        .cell.goal { background: #ff9898; }
        .cell.wall { background: #9aa0a6; color: white; }
        .cell.path { box-shadow: inset 0 0 0 4px #f5c542; }
        .cell .pos {
            position: absolute;
            top: 6px;
            left: 8px;
            font-size: 11px;
            opacity: 0.85;
        }
        .cell .content {
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 5px;
        }
        .policy {
            font-size: 24px;
            font-weight: 700;
            line-height: 1;
        }
        .value {
            font-size: 13px;
            font-weight: 700;
        }
        .badge {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 999px;
            background: #e5edff;
            font-size: 12px;
            font-weight: 700;
            margin-right: 6px;
            margin-bottom: 6px;
        }
        .note {
            margin-top: 14px;
            font-size: 14px;
            color: #475569;
            line-height: 1.7;
        }
        .result-box {
            margin-top: 14px;
            padding: 14px;
            border-radius: 12px;
            background: #f8fafc;
            font-size: 14px;
            line-height: 1.7;
        }
        .mono {
            font-family: Consolas, Monaco, monospace;
            background: #eff3f8;
            padding: 2px 6px;
            border-radius: 6px;
        }
        @media (max-width: 980px) {
            .container { grid-template-columns: 1fr; }
            .cell {
                width: 68px;
                height: 68px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="panel">
            <h1>Grid World 強化學習作業</h1>
            <div class="subtitle">
                這份程式整合 HW1-1、HW1-2、HW1-3：
                可建立網格地圖、設定起點終點與障礙物、顯示隨機策略與策略評估，並執行價值迭代找出最佳策略與最佳路徑。
            </div>

            <div class="control-group">
                <label for="sizeInput">地圖大小 n（5 ~ 9）</label>
                <input id="sizeInput" type="number" min="5" max="9" value="5" />
            </div>

            <div class="control-group">
                <label for="gammaInput">折扣因子 γ</label>
                <input id="gammaInput" type="number" min="0.1" max="0.99" step="0.01" value="0.90" />
            </div>

            <div class="control-group">
                <label for="stepRewardInput">一般步伐獎勵</label>
                <input id="stepRewardInput" type="number" step="0.1" value="-1" />
            </div>

            <div class="control-group">
                <label for="goalRewardInput">到達終點獎勵</label>
                <input id="goalRewardInput" type="number" step="0.1" value="10" />
            </div>

            <div class="control-group">
                <button onclick="createGrid()">建立新地圖</button>
            </div>

            <div class="control-group">
                <label>編輯模式</label>
                <div class="mode-buttons">
                    <button id="startBtn" onclick="setMode('start')">設定起點</button>
                    <button id="goalBtn" onclick="setMode('goal')">設定終點</button>
                    <button id="wallBtn" onclick="setMode('wall')">設定障礙物</button>
                    <button id="eraseBtn" class="secondary" onclick="setMode('erase')">清除格子</button>
                </div>
            </div>

            <div class="status-box" id="statusBox"></div>

            <div class="legend">
                <div class="legend-item"><span class="color-box" style="background:#7edc82"></span> 起點 Start</div>
                <div class="legend-item"><span class="color-box" style="background:#ff9898"></span> 終點 Goal</div>
                <div class="legend-item"><span class="color-box" style="background:#9aa0a6"></span> 障礙物 Wall</div>
                <div class="legend-item"><span class="color-box" style="background:#ffffff"></span> 一般狀態</div>
                <div class="legend-item"><span class="color-box" style="background:#ffffff; box-shadow: inset 0 0 0 4px #f5c542"></span> 最佳路徑</div>
            </div>

            <div class="info-box">
                <div><strong>操作順序建議</strong></div>
                <div>1. 建立地圖</div>
                <div>2. 設定起點、終點、障礙物（最多 n-2 個）</div>
                <div>3. 先跑 HW1-2 的隨機策略與策略評估</div>
                <div>4. 再跑 HW1-3 的價值迭代與最佳路徑</div>
            </div>
        </div>

        <div class="board-panel">
            <h2>互動式 Grid World</h2>

            <div class="board-toolbar">
                <button class="success" onclick="runPolicyEvaluation()">HW1-2：隨機策略 + Policy Evaluation</button>
                <button class="warning" onclick="runValueIteration()">HW1-3：Value Iteration + 最佳路徑</button>
                <button class="secondary" onclick="clearResultOnly()">只清除結果</button>
                <button class="secondary" onclick="resetAll()">全部重置</button>
            </div>

            <div>
                <span class="badge">HW1-1: 建立地圖與互動</span>
                <span class="badge">HW1-2: 策略顯示與價值評估</span>
                <span class="badge">HW1-3: 價值迭代與最佳路徑</span>
            </div>

            <div id="grid" class="grid" style="margin-top: 14px;"></div>

            <div class="result-box" id="resultBox">
                尚未執行演算法。
            </div>

            <div class="note">
                <strong>顯示規則：</strong><br>
                1. 一般格子會顯示策略箭頭與狀態價值 <span class="mono">V(s)</span>。<br>
                2. 執行 Value Iteration 後，會用黃色框標出最佳路徑。<br>
                3. 若路徑無法抵達終點，系統會顯示提示，避免無限循環。
            </div>
        </div>
    </div>

    <script>
        let size = 5;
        let mode = 'start';
        let start = null;
        let goal = null;
        let walls = new Set();
        let policy = {};
        let values = {};
        let bestPath = [];
        let lastMode = 'none';

        function cellKey(r, c) {
            return `${r},${c}`;
        }

        function pathSet() {
            return new Set(bestPath.map(p => `${p[0]},${p[1]}`));
        }

        function maxWalls() {
            return size - 2;
        }

        function currentParams() {
            return {
                gamma: parseFloat(document.getElementById('gammaInput').value),
                step_reward: parseFloat(document.getElementById('stepRewardInput').value),
                goal_reward: parseFloat(document.getElementById('goalRewardInput').value),
            };
        }

        function setMode(newMode) {
            mode = newMode;
            document.querySelectorAll('.mode-buttons button').forEach(btn => btn.classList.remove('active'));
            if (newMode === 'start') document.getElementById('startBtn').classList.add('active');
            if (newMode === 'goal') document.getElementById('goalBtn').classList.add('active');
            if (newMode === 'wall') document.getElementById('wallBtn').classList.add('active');
            if (newMode === 'erase') document.getElementById('eraseBtn').classList.add('active');
            updateStatus();
        }

        function createGrid() {
            const n = parseInt(document.getElementById('sizeInput').value, 10);
            if (Number.isNaN(n) || n < 5 || n > 9) {
                alert('n 必須介於 5 到 9 之間');
                return;
            }
            size = n;
            start = null;
            goal = null;
            walls = new Set();
            clearResultOnly();
            renderGrid();
            updateStatus();
            document.getElementById('resultBox').innerHTML = '新地圖已建立，請先設定起點、終點與障礙物。';
        }

        function clearResultOnly() {
            policy = {};
            values = {};
            bestPath = [];
            lastMode = 'none';
            renderGrid();
        }

        function resetAll() {
            start = null;
            goal = null;
            walls = new Set();
            clearResultOnly();
            renderGrid();
            updateStatus();
            document.getElementById('resultBox').innerHTML = '已清空所有設定。';
        }

        function handleCellClick(r, c) {
            const key = cellKey(r, c);

            if (mode === 'start') {
                if (goal && goal[0] === r && goal[1] === c) return;
                walls.delete(key);
                start = [r, c];
            } else if (mode === 'goal') {
                if (start && start[0] === r && start[1] === c) return;
                walls.delete(key);
                goal = [r, c];
            } else if (mode === 'wall') {
                if ((start && start[0] === r && start[1] === c) || (goal && goal[0] === r && goal[1] === c)) return;
                if (walls.has(key)) {
                    walls.delete(key);
                } else {
                    if (walls.size >= maxWalls()) {
                        alert(`障礙物最多只能設定 ${maxWalls()} 個`);
                        return;
                    }
                    walls.add(key);
                }
            } else if (mode === 'erase') {
                if (start && start[0] === r && start[1] === c) start = null;
                if (goal && goal[0] === r && goal[1] === c) goal = null;
                walls.delete(key);
            }

            clearResultOnly();
            renderGrid();
            updateStatus();
            document.getElementById('resultBox').innerHTML = '地圖已更新，請重新執行演算法。';
        }

        async function runPolicyEvaluation() {
            if (!start || !goal) {
                alert('請先設定起點與終點');
                return;
            }

            const params = currentParams();
            const response = await fetch('/policy_evaluation', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    size: size,
                    start: start,
                    goal: goal,
                    walls: Array.from(walls),
                    gamma: params.gamma,
                    step_reward: params.step_reward,
                    goal_reward: params.goal_reward
                })
            });

            const data = await response.json();
            if (!data.ok) {
                alert(data.message || '計算失敗');
                return;
            }

            policy = data.policy;
            values = data.values;
            bestPath = [];
            lastMode = 'policy_evaluation';
            renderGrid();

            document.getElementById('resultBox').innerHTML = `
                <strong>HW1-2 完成：</strong> 已生成隨機策略並完成策略評估。<br>
                <strong>策略類型：</strong> 隨機產生的 deterministic policy<br>
                <strong>折扣因子 γ：</strong> ${params.gamma}<br>
                <strong>步伐獎勵：</strong> ${params.step_reward}<br>
                <strong>終點獎勵：</strong> ${params.goal_reward}<br>
                <strong>迭代次數：</strong> ${data.iterations}
            `;
        }

        async function runValueIteration() {
            if (!start || !goal) {
                alert('請先設定起點與終點');
                return;
            }

            const params = currentParams();
            const response = await fetch('/value_iteration', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    size: size,
                    start: start,
                    goal: goal,
                    walls: Array.from(walls),
                    gamma: params.gamma,
                    step_reward: params.step_reward,
                    goal_reward: params.goal_reward
                })
            });

            const data = await response.json();
            if (!data.ok) {
                alert(data.message || '計算失敗');
                return;
            }

            policy = data.policy;
            values = data.values;
            bestPath = data.best_path || [];
            lastMode = 'value_iteration';
            renderGrid();

            const pathText = bestPath.length
                ? bestPath.map(p => `(${p[0]},${p[1]})`).join(' → ')
                : '找不到有效路徑';

            document.getElementById('resultBox').innerHTML = `
                <strong>HW1-3 完成：</strong> 已執行 Value Iteration 並抽出最佳策略。<br>
                <strong>折扣因子 γ：</strong> ${params.gamma}<br>
                <strong>步伐獎勵：</strong> ${params.step_reward}<br>
                <strong>終點獎勵：</strong> ${params.goal_reward}<br>
                <strong>迭代次數：</strong> ${data.iterations}<br>
                <strong>最佳路徑長度：</strong> ${bestPath.length > 0 ? bestPath.length - 1 : 0}<br>
                <strong>最佳路徑：</strong> ${pathText}
            `;
        }

        function renderGrid() {
            const grid = document.getElementById('grid');
            grid.innerHTML = '';
            grid.style.gridTemplateColumns = `repeat(${size}, 1fr)`;
            const pSet = pathSet();

            for (let r = 0; r < size; r++) {
                for (let c = 0; c < size; c++) {
                    const key = cellKey(r, c);
                    const div = document.createElement('div');
                    div.className = 'cell';

                    const isStart = start && start[0] === r && start[1] === c;
                    const isGoal = goal && goal[0] === r && goal[1] === c;
                    const isWall = walls.has(key);

                    if (isStart) div.classList.add('start');
                    if (isGoal) div.classList.add('goal');
                    if (isWall) div.classList.add('wall');
                    if (!isStart && !isGoal && !isWall && pSet.has(key)) div.classList.add('path');

                    const pos = document.createElement('div');
                    pos.className = 'pos';
                    pos.textContent = `(${r},${c})`;
                    div.appendChild(pos);

                    const content = document.createElement('div');
                    content.className = 'content';

                    if (isWall) {
                        content.innerHTML = '<div class="policy">■</div><div class="value">Wall</div>';
                    } else if (isStart) {
                        const v = values[key] !== undefined ? values[key].toFixed(2) : 'Start';
                        content.innerHTML = `<div class="policy">S</div><div class="value">${v}</div>`;
                    } else if (isGoal) {
                        const v = values[key] !== undefined ? values[key].toFixed(2) : 'Goal';
                        content.innerHTML = `<div class="policy">G</div><div class="value">${v}</div>`;
                    } else {
                        const p = policy[key] || '';
                        const v = values[key] !== undefined ? values[key].toFixed(2) : '';
                        content.innerHTML = `<div class="policy">${p}</div><div class="value">${v}</div>`;
                    }

                    div.appendChild(content);
                    div.onclick = () => handleCellClick(r, c);
                    grid.appendChild(div);
                }
            }
        }

        function updateStatus() {
            const startText = start ? `(${start[0]}, ${start[1]})` : '尚未設定';
            const goalText = goal ? `(${goal[0]}, ${goal[1]})` : '尚未設定';

            document.getElementById('statusBox').innerHTML = `
                <strong>目前模式：</strong> ${mode}<br>
                <strong>地圖大小：</strong> ${size} x ${size}<br>
                <strong>起點：</strong> ${startText}<br>
                <strong>終點：</strong> ${goalText}<br>
                <strong>障礙物：</strong> ${walls.size} / ${maxWalls()}<br>
                <strong>最近執行：</strong> ${lastMode}
            `;
        }

        setMode('start');
        createGrid();
    </script>
</body>
</html>
"""


ACTIONS = [
    (-1, 0, '↑'),
    (1, 0, '↓'),
    (0, -1, '←'),
    (0, 1, '→'),
]


def normalize_walls(raw_walls):
    walls = set()
    for item in raw_walls:
        if isinstance(item, str):
            r, c = map(int, item.split(','))
            walls.add((r, c))
        else:
            walls.add(tuple(item))
    return walls


def valid_neighbors(state, size, walls):
    r, c = state
    neighbors = []
    for dr, dc, arrow in ACTIONS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < size and 0 <= nc < size and (nr, nc) not in walls:
            neighbors.append((nr, nc, arrow))
    return neighbors


def generate_random_policy(size, start, goal, walls):
    import random

    policy = {}
    for r in range(size):
        for c in range(size):
            s = (r, c)
            if s == goal or s in walls:
                continue
            neighbors = valid_neighbors(s, size, walls)
            if neighbors:
                nr, nc, arrow = random.choice(neighbors)
                policy[s] = {
                    'next_state': (nr, nc),
                    'arrow': arrow,
                }
    return policy



def policy_evaluation(size, start, goal, walls, gamma=0.9, step_reward=-1.0, goal_reward=10.0, theta=1e-4):
    states = [(r, c) for r in range(size) for c in range(size) if (r, c) not in walls]
    policy = generate_random_policy(size, start, goal, walls)
    V = {s: 0.0 for s in states}
    V[goal] = 0.0

    iterations = 0
    while True:
        delta = 0.0
        iterations += 1

        for s in states:
            if s == goal:
                continue
            if s not in policy:
                continue

            next_state = policy[s]['next_state']
            reward = goal_reward if next_state == goal else step_reward
            new_v = reward + gamma * V[next_state]
            delta = max(delta, abs(new_v - V[s]))
            V[s] = new_v

        if delta < theta:
            break
        if iterations > 1000:
            break

    return policy, V, iterations



def value_iteration(size, start, goal, walls, gamma=0.9, step_reward=-1.0, goal_reward=10.0, theta=1e-4):
    states = [(r, c) for r in range(size) for c in range(size) if (r, c) not in walls]
    V = {s: 0.0 for s in states}
    V[goal] = 0.0

    iterations = 0
    while True:
        delta = 0.0
        iterations += 1

        for s in states:
            if s == goal:
                continue

            neighbors = valid_neighbors(s, size, walls)
            if not neighbors:
                continue

            candidate_values = []
            for nr, nc, _ in neighbors:
                next_state = (nr, nc)
                reward = goal_reward if next_state == goal else step_reward
                candidate_values.append(reward + gamma * V[next_state])

            best_value = max(candidate_values)
            delta = max(delta, abs(best_value - V[s]))
            V[s] = best_value

        if delta < theta:
            break
        if iterations > 1000:
            break

    return V, iterations



def extract_optimal_policy(V, size, goal, walls, step_reward=-1.0, goal_reward=10.0):
    policy = {}

    for r in range(size):
        for c in range(size):
            s = (r, c)
            if s == goal or s in walls:
                continue

            neighbors = valid_neighbors(s, size, walls)
            if not neighbors:
                continue

            best_arrow = None
            best_next_state = None
            best_score = float('-inf')

            for nr, nc, arrow in neighbors:
                next_state = (nr, nc)
                reward = goal_reward if next_state == goal else step_reward
                score = reward + V[next_state]
                if score > best_score:
                    best_score = score
                    best_arrow = arrow
                    best_next_state = next_state

            policy[s] = {
                'next_state': best_next_state,
                'arrow': best_arrow,
            }

    return policy



def trace_best_path(policy, start, goal, size):
    path = [list(start)]
    current = start
    visited = {current}
    max_steps = size * size * 4

    for _ in range(max_steps):
        if current == goal:
            return path
        if current not in policy:
            return []

        next_state = policy[current]['next_state']
        path.append(list(next_state))

        if next_state == goal:
            return path

        if next_state in visited:
            return []

        visited.add(next_state)
        current = next_state

    return []



def validate_input(size, start, goal, walls):
    if not (5 <= size <= 9):
        return False, 'size 必須介於 5 到 9'
    if len(walls) > size - 2:
        return False, f'障礙物最多只能有 {size - 2} 個'
    if start == goal:
        return False, '起點與終點不能相同'
    if start in walls or goal in walls:
        return False, '起點或終點不能設在障礙物上'
    return True, ''



def policy_to_json(policy):
    return {f'{r},{c}': info['arrow'] for (r, c), info in policy.items()}



def values_to_json(values):
    return {f'{r},{c}': v for (r, c), v in values.items()}


@app.route('/')
def index():
    return render_template_string(HTML)


@app.route('/policy_evaluation', methods=['POST'])
def policy_evaluation_api():
    data = request.get_json()
    size = int(data['size'])
    start = tuple(data['start'])
    goal = tuple(data['goal'])
    walls = normalize_walls(data['walls'])
    gamma = float(data.get('gamma', 0.9))
    step_reward = float(data.get('step_reward', -1.0))
    goal_reward = float(data.get('goal_reward', 10.0))

    ok, message = validate_input(size, start, goal, walls)
    if not ok:
        return jsonify({'ok': False, 'message': message})

    policy, values, iterations = policy_evaluation(
        size=size,
        start=start,
        goal=goal,
        walls=walls,
        gamma=gamma,
        step_reward=step_reward,
        goal_reward=goal_reward,
    )

    return jsonify({
        'ok': True,
        'policy': policy_to_json(policy),
        'values': values_to_json(values),
        'iterations': iterations,
    })


@app.route('/value_iteration', methods=['POST'])
def value_iteration_api():
    data = request.get_json()
    size = int(data['size'])
    start = tuple(data['start'])
    goal = tuple(data['goal'])
    walls = normalize_walls(data['walls'])
    gamma = float(data.get('gamma', 0.9))
    step_reward = float(data.get('step_reward', -1.0))
    goal_reward = float(data.get('goal_reward', 10.0))

    ok, message = validate_input(size, start, goal, walls)
    if not ok:
        return jsonify({'ok': False, 'message': message})

    values, iterations = value_iteration(
        size=size,
        start=start,
        goal=goal,
        walls=walls,
        gamma=gamma,
        step_reward=step_reward,
        goal_reward=goal_reward,
    )

    policy = extract_optimal_policy(
        V=values,
        size=size,
        goal=goal,
        walls=walls,
        step_reward=step_reward,
        goal_reward=goal_reward,
    )

    best_path = trace_best_path(policy, start, goal, size)

    return jsonify({
        'ok': True,
        'policy': policy_to_json(policy),
        'values': values_to_json(values),
        'best_path': best_path,
        'iterations': iterations,
    })


if __name__ == '__main__':
    app.run(debug=True)
