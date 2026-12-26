# AI Maze Solver

An Artificial Intelligence project developed in Python using Tkinter. The application solves randomly generated mazes using **Greedy Best-First Search** and **A\* Search** algorithms and compares their performance.

## Features

- Generate mazes of different sizes (10×10, 20×20, 40×40, and 50×50).
- Select start and goal positions.
- Add or remove walls manually.
- Solve mazes using Greedy Best-First Search and A\* Search.
- Visualize explored cells and the final path.
- Compare both algorithms based on:
  - Path length
  - Explored nodes
  - Execution time
- Display performance comparison through charts.
- Handle cases where no valid path exists.

## Algorithms Used

### 1. Greedy Best-First Search

Uses the Manhattan distance heuristic to select the next cell that appears closest to the goal. It can find a path quickly but does not guarantee the shortest path.

### 2. A\* Search

Uses both the actual cost from the start and the estimated cost to the goal. It finds an optimal path when using the Manhattan distance heuristic on this grid.

**Heuristic:** Manhattan Distance

`h(n) = |x1 - x2| + |y1 - y2|`

## Technologies Used

- Python
- Tkinter (GUI)
- Matplotlib (Performance Charts)
- Heapq (Priority Queue)

## Project Structure

```text
AI-Maze-Solver/
│
├── main.py
├── maze.py
├── search.py
├── comparison.py
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Yamama926262/AI-Maze-Solver.git
```

2. Open the project folder:

```bash
cd AI-Maze-Solver
```

3. Install Matplotlib:

```bash
pip install matplotlib
```

4. Run the application:

```bash
python main.py
```

## Project Objective

The objective of this project is to understand and compare two informed search algorithms by observing how they explore a maze, find paths, and perform under different maze sizes.

## Author

**Yamama**  
BS Software Engineering
