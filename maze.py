import random


def generate_maze(rows, cols):
    # Start with all walls
    maze = [[1 for j in range(cols)] for i in range(rows)]

    # Start at the top-left cell
    start_row = 0
    start_col = 0
    maze[start_row][start_col] = 0
    stack = [(start_row, start_col)]

    # Move two positions at a time
    directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

    while stack:
        row, col = stack[-1]
        neighbors = []

        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc
            if (0 <= new_row < rows and
                    0 <= new_col < cols and
                    maze[new_row][new_col] == 1):
                neighbors.append((new_row, new_col))

        if neighbors:
            next_row, next_col = random.choice(neighbors)

            # Remove the wall between cells
            wall_row = (row + next_row) // 2
            wall_col = (col + next_col) // 2
            maze[wall_row][wall_col] = 0
            maze[next_row][next_col] = 0

            stack.append((next_row, next_col))
        else:
            stack.pop()

    # Break some extra walls so there is more than one path
    for r in range(rows - 1):
        for c in range(cols - 1):
            if (r + c) % 2 == 1 and random.random() < 0.1:
                maze[r][c] = 0

    return maze