
def manhattan_distance(cell, goal):

    row1, col1 = cell
    row2, col2 = goal

    return abs(row1 - row2) + abs(col1 - col2)


import heapq


def greedy_search(maze, start, goal):

    rows = len(maze)
    cols = len(maze[0])

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (manhattan_distance(start, goal), start)
    )

    visited = set()
    parent = {}

    explored = []

    while priority_queue:

        distance, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        explored.append(current)

        if current == goal:

            path = []
            cell = goal

            while cell != start:
                path.append(cell)
                cell = parent[cell]

            path.append(start)
            path.reverse()

            return path, explored

        row, col = current

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            if (0 <= new_row < rows and
                0 <= new_col < cols):

                neighbor = (new_row, new_col)

                if (maze[new_row][new_col] == 0 and
                    neighbor not in visited):

                    if neighbor not in parent:

                        parent[neighbor] = current

                        h = manhattan_distance(neighbor, goal)

                        heapq.heappush(
                            priority_queue,
                            (h, neighbor)
                        )

    return None, explored


def astar_search(maze, start, goal):

    rows = len(maze)
    cols = len(maze[0])

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (manhattan_distance(start, goal), 0, start)
    )

    visited = set()
    parent = {}
    cost = {start: 0}

    explored = []

    while priority_queue:

        f, g, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        explored.append(current)

        if current == goal:

            path = []
            cell = goal

            while cell != start:
                path.append(cell)
                cell = parent[cell]

            path.append(start)
            path.reverse()

            return path, explored

        row, col = current

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            if (0 <= new_row < rows and
                0 <= new_col < cols):

                neighbor = (new_row, new_col)

                if maze[new_row][new_col] == 0:

                    new_cost = g + 1

                    if (neighbor not in cost or
                        new_cost < cost[neighbor]):

                        cost[neighbor] = new_cost
                        parent[neighbor] = current

                        h = manhattan_distance(neighbor, goal)
                        f = new_cost + h

                        heapq.heappush(
                            priority_queue,
                            (f, new_cost, neighbor)
                        )

    return None, explored


if __name__ == "__main__":

    test_maze = [
        [0, 0, 1, 0],
        [1, 0, 1, 0],
        [0, 0, 0, 0],
        [0, 1, 1, 0]
    ]

    start = (0, 0)
    goal = (3, 3)

    path, explored = greedy_search(test_maze, start, goal)

    print("\nGREEDY SEARCH")
    print("Path:", path)
    print("Path Length:", len(path) - 1)
    print("Explored Nodes:", len(explored))

    path, explored = astar_search(test_maze, start, goal)

    print("\nA* SEARCH")
    print("Path:", path)
    print("Path Length:", len(path) - 1)
    print("Explored Nodes:", len(explored))
