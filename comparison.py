
import time
from search import greedy_search, astar_search


def compare_algorithms(maze, start, goal):

    # Run Greedy Search
    start_time = time.perf_counter()

    greedy_path, greedy_explored = greedy_search(
        maze, start, goal
    )

    greedy_time = (time.perf_counter() - start_time) * 1000

    # Run A* Search
    start_time = time.perf_counter()

    astar_path, astar_explored = astar_search(
        maze, start, goal
    )

    astar_time = (time.perf_counter() - start_time) * 1000

    # Store results
    results = {
        "Greedy": {
            "Path Length": len(greedy_path) - 1 if greedy_path else "No path",
            "Explored Nodes": len(greedy_explored),
            "Execution Time": round(greedy_time, 3)
        },

        "A*": {
            "Path Length": len(astar_path) - 1 if astar_path else "No path",
            "Explored Nodes": len(astar_explored),
            "Execution Time": round(astar_time, 3)
        }
    }

    return results


if __name__ == "__main__":

    test_maze = [
        [0, 0, 1, 0],
        [1, 0, 1, 0],
        [0, 0, 0, 0],
        [0, 1, 1, 0]
    ]

    results = compare_algorithms(
        test_maze,
        (0, 0),
        (3, 3)
    )

    print("\nALGORITHM COMPARISON")

    for algorithm, data in results.items():

        print("\n", algorithm)

        for metric, value in data.items():
            print(metric + ":", value)
