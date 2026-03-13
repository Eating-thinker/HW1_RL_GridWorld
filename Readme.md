# Demo
https://hw-1-rl-grid-world--a0977456056.replit.app

# Grid World Reinforcement Learning (Flask Web App)

This project implements a **Grid World Reinforcement Learning environment** using a Flask web application.  
It was developed as a homework assignment for a Reinforcement Learning course.

The system provides an interactive web interface that allows users to:

- Create a grid world
- Set start, goal, and obstacle cells
- Visualize policies and state values
- Compute the optimal path using Value Iteration

---

# Project Structure

The project is implemented in a **single Flask application**.

```
project-folder/
│
├── app.py
└── README.md
```

The Flask server handles reinforcement learning computations, while the browser UI renders the grid and interactions.

---

# Homework Objectives

This project consists of three stages.

---

# HW1-1: Grid Map Development

Create a web-based grid environment.

Features:

- User can define grid size **n × n**
- Range of **n is between 5 and 9**
- User can click cells to define:
  - Start state (green)
  - Goal state (red)
  - Obstacles (gray)
- Maximum number of obstacles = **n − 2**

The grid is dynamically generated using JavaScript and rendered in the browser.

---

# HW1-2: Policy Visualization and Policy Evaluation

Each non-obstacle state is assigned a **random deterministic policy** represented by arrow directions.

Example:

```
↑ ↓ ← →
```

The value function is computed using **Policy Evaluation** based on the Bellman expectation equation:

```
V(s) = r + γ V(s')
```

Where:

- `r` = reward
- `γ` = discount factor
- `s'` = next state under the policy

The system iteratively updates values until convergence.

---

# HW1-3: Value Iteration and Optimal Path

To compute the optimal strategy, the system applies **Value Iteration**.

Bellman Optimality Equation:

```
V(s) = max_a [ r + γ V(s') ]
```

Steps:

1. Iteratively update the value function
2. Extract the optimal policy using **argmax**
3. Trace the optimal path from **Start → Goal**

The optimal path is highlighted in the UI.

---

# User Interface

The interface includes:

- Interactive grid
- Policy arrows
- Value function display
- Highlighted optimal path
- Adjustable reinforcement learning parameters

Adjustable parameters:

- Discount factor `γ`
- Step reward
- Goal reward

---

# Installation

Clone the repository:

```
git clone https://github.com/yourusername/gridworld-rl.git
cd gridworld-rl
```

Install dependencies:

```
pip install flask
```

---

# Run the Application

Start the Flask server:

```
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

# How to Use

1. Set grid size (5–9)
2. Click **Create Grid**
3. Use the editor to place:
   - Start
   - Goal
   - Obstacles
4. Run **Policy Evaluation (HW1-2)**
5. Run **Value Iteration (HW1-3)**

The system will display:

- policy arrows
- state values
- optimal path

---

# Algorithms Used

### Policy Evaluation

Iteratively computes state values for a fixed policy.

### Value Iteration

Finds the optimal value function and policy using the Bellman optimality update.

### Policy Extraction

After value iteration converges:

```
π(s) = argmax_a [ r + γ V(s') ]
```

### Path Tracing

Follow the optimal policy from the start state until reaching the goal.

---

# Technologies Used

- Python
- Flask
- JavaScript
- HTML / CSS
- Reinforcement Learning Algorithms

---

# Example Grid

```
S → → ↓
↑ ■ ↓ ↓
↑ ■ → G
```

Legend:

```
S = Start
G = Goal
■ = Obstacle
```

---

# Educational Purpose

This project demonstrates the core ideas of reinforcement learning:

- Value Function
- Policy Evaluation
- Value Iteration
- Optimal Policy Extraction

It provides an intuitive visualization of how an agent learns optimal navigation in a grid world.

---

# License

This project is for educational purposes.
