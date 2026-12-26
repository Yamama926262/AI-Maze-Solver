import tkinter as tk
from tkinter import ttk, messagebox
import time

from maze import generate_maze
from search import greedy_search, astar_search
from comparison import compare_algorithms

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("AI Maze Solver")
root.configure(bg="#eeeeee")

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.geometry(f"{min(950, screen_width - 40)}x{min(850, screen_height - 100)}")
root.minsize(650, 550)


# ---------- SETTINGS ----------
ANIMATION_DELAY = 140
ANIMATION_BATCH = 1
ROWS = 10
COLS = 10

maze = generate_maze(ROWS, COLS)
start = None
goal = None

selection_mode = tk.StringVar(master=root, value="Start")
algorithm_var = tk.StringVar(master=root, value="A*")
size_var = tk.StringVar(master=root, value="10")

animation_steps = []
animation_index = 0
animation_job = None
solving = False

cell_ids = {}
explored_cells = set()
path_cells = set()

board_size = 400
x_offset = 0
y_offset = 0


# ---------- TITLE ----------
tk.Label(root, text="AI Maze Solver", font=("Arial", 22, "bold"),
         bg="#eeeeee").pack(pady=5)


# ---------- MAZE SIZE ----------
size_frame = tk.Frame(root, bg="#eeeeee")
size_frame.pack(pady=3)

tk.Label(size_frame, text="Maze Size:", font=("Arial", 11),
         bg="#eeeeee").pack(side=tk.LEFT, padx=5)

ttk.Combobox(size_frame, textvariable=size_var, values=["10", "20", "40", "50"],
             width=8, state="readonly").pack(side=tk.LEFT, padx=5)

tk.Button(size_frame, text="Generate Maze",
          command=lambda: new_maze()).pack(side=tk.LEFT, padx=5)


# ---------- SELECTION MODE ----------
selection_frame = tk.Frame(root, bg="#eeeeee")
selection_frame.pack(pady=3)

tk.Label(selection_frame, text="Select Mode:", font=("Arial", 11, "bold"),
         bg="#eeeeee").pack(side=tk.LEFT, padx=5)

for mode in ["Start", "Goal", "Wall"]:
    tk.Radiobutton(selection_frame, text=mode, variable=selection_mode,
                   value=mode, bg="#eeeeee").pack(side=tk.LEFT, padx=5)


# ---------- ALGORITHM ----------
algorithm_frame = tk.Frame(root, bg="#eeeeee")
algorithm_frame.pack(pady=3)

tk.Label(algorithm_frame, text="Algorithm:", font=("Arial", 11),
         bg="#eeeeee").pack(side=tk.LEFT, padx=5)

ttk.Combobox(algorithm_frame, textvariable=algorithm_var,
             values=["Greedy Best-First Search", "A* Search"],
             width=25, state="readonly").pack(side=tk.LEFT, padx=5)


# ---------- BUTTONS ----------
button_frame = tk.Frame(root, bg="#eeeeee")
button_frame.pack(pady=4)

tk.Button(button_frame, text="Solve Maze", command=lambda: solve_maze(),
          width=15, font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)

tk.Button(button_frame, text="Compare Algorithms", command=lambda: compare_maze(),
          width=18, font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)


# ---------- CANVAS AND RESULT ----------
canvas_frame = tk.Frame(root, bg="#eeeeee")
canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=3)

canvas = tk.Canvas(canvas_frame, bg="white", highlightthickness=1,
                   highlightbackground="black")
canvas.pack(fill=tk.BOTH, expand=True)

result_label = tk.Label(root, text="Select a start and goal position.",
                        font=("Arial", 10, "bold"), bg="#eeeeee", anchor="center")
result_label.pack(fill=tk.X, pady=5)


# ---------- BOARD DIMENSIONS ----------
def get_board_dimensions():
    global board_size, x_offset, y_offset

    width = canvas.winfo_width()
    height = canvas.winfo_height()
    board_size = max(1, min(width, height) - 10)
    x_offset = (width - board_size) / 2
    y_offset = (height - board_size) / 2

    return board_size, x_offset, y_offset


# ---------- DRAW MAZE ----------
def draw_maze():
    global cell_ids

    canvas.delete("all")
    cell_ids = {}

    board, offset_x, offset_y = get_board_dimensions()
    cell_width = board / COLS
    cell_height = board / ROWS

    for row in range(ROWS):
        for col in range(COLS):
            cell = (row, col)
            x1 = offset_x + col * cell_width
            y1 = offset_y + row * cell_height
            x2 = x1 + cell_width
            y2 = y1 + cell_height

            if maze[row][col] == 1:
                color = "black"
            else:
                color = "white"

            if cell in explored_cells:
                color = "#87CEFA"
            if cell in path_cells:
                color = "yellow"

            if cell == start:
                color = "green"
            elif cell == goal:
                color = "red"

            rectangle = canvas.create_rectangle(
                x1, y1, x2, y2, fill=color, outline="#cccccc")
            cell_ids[cell] = rectangle

    canvas.create_rectangle(offset_x, offset_y, offset_x + board,
                            offset_y + board, outline="black", width=2)


def resize_maze(event=None):
    if canvas.winfo_width() > 1:
        draw_maze()


canvas.bind("<Configure>", resize_maze)


# ---------- STOP ANIMATION ----------
def stop_animation():
    global animation_job, solving

    if animation_job is not None:
        root.after_cancel(animation_job)
        animation_job = None

    solving = False


# ---------- SELECT START, GOAL OR WALL ----------
def select_cell(event):
    global start, goal

    if solving:
        return

    board, offset_x, offset_y = get_board_dimensions()
    x = event.x - offset_x
    y = event.y - offset_y

    if x < 0 or y < 0 or x >= board or y >= board:
        return

    col = int(x / (board / COLS))
    row = int(y / (board / ROWS))

    if row >= ROWS or col >= COLS:
        return

    cell = (row, col)

    if selection_mode.get() == "Start":
        if cell == goal or maze[row][col] == 1:
            messagebox.showwarning(
                "Invalid Selection", "Choose an open cell different from the Goal.")
            return
        start = cell

    elif selection_mode.get() == "Goal":
        if cell == start or maze[row][col] == 1:
            messagebox.showwarning(
                "Invalid Selection", "Choose an open cell different from the Start.")
            return
        goal = cell

    elif selection_mode.get() == "Wall":
        if cell == start or cell == goal:
            messagebox.showwarning(
                "Invalid Selection", "You cannot place a wall on Start or Goal.")
            return
        maze[row][col] = 1 - maze[row][col]

    explored_cells.clear()
    path_cells.clear()
    result_label.config(text=f"Start: {start}   |   Goal: {goal}")
    draw_maze()


canvas.bind("<Button-1>", select_cell)


# ---------- NEW MAZE ----------
def new_maze():
    global ROWS, COLS, maze, start, goal

    stop_animation()
    ROWS = int(size_var.get())
    COLS = ROWS
    maze = generate_maze(ROWS, COLS)
    start = None
    goal = None
    explored_cells.clear()
    path_cells.clear()
    result_label.config(text="New maze generated. Select Start and Goal.")
    draw_maze()


# ---------- SOLVE MAZE ----------
def solve_maze():
    global animation_steps, animation_index, solving

    if solving:
        return

    if start is None or goal is None:
        messagebox.showwarning(
            "Missing Positions", "Please select both Start and Goal.")
        return

    if algorithm_var.get() == "Greedy Best-First Search":
        search_function = greedy_search
    else:
        search_function = astar_search

    explored_cells.clear()
    path_cells.clear()
    draw_maze()

    result_label.config(text="Searching...")
    root.update_idletasks()

    begin_time = time.perf_counter()
    path, explored = search_function(maze, start, goal)
    execution_time = (time.perf_counter() - begin_time) * 1000

    if path is None:
        result_label.config(text="No path found.")
        messagebox.showinfo(
            "No Path Found", "The selected Start and Goal are not connected.")
        return

    animation_steps = []

    for cell in explored:
        animation_steps.append(("explored", cell))

    for cell in path:
        if cell != start and cell != goal:
            animation_steps.append(("path", cell))

    animation_index = 0
    solving = True

    result_label.config(
        text=(
            f"{algorithm_var.get()}  |  "
            f"Path Length: {len(path) - 1}  |  "
            f"Explored Nodes: {len(explored)}  |  "
            f"Time: {execution_time:.3f} ms"
        )
    )

    animate_solution()


# ---------- ANIMATION ----------
def animate_solution():
    global animation_index, animation_job, solving

    # Process several cells in each update
    for _ in range(max(ANIMATION_BATCH, ROWS // 4)):
        if animation_index >= len(animation_steps):
            solving = False
            animation_job = None
            return

        step_type, cell = animation_steps[animation_index]

        if step_type == "explored":
            explored_cells.add(cell)
            color = "#87CEFA"
        else:
            path_cells.add(cell)
            color = "yellow"

        if cell != start and cell != goal:
            rectangle = cell_ids.get(cell)
            if rectangle:
                canvas.itemconfig(rectangle, fill=color)

        animation_index += 1

    animation_job = root.after(ANIMATION_DELAY, animate_solution)


# ---------- COMPARE ALGORITHMS ----------
def compare_maze():
    if start is None or goal is None:
        messagebox.showwarning(
            "Missing Positions", "Please select both Start and Goal.")
        return

    stop_animation()
    results = compare_algorithms(maze, start, goal)

    if results["A*"]["Path Length"] == "No path":
        messagebox.showinfo("No Path Found", "No path found.")
        return

    # Animate the selected algorithm
    solve_maze()

    comparison_window = tk.Toplevel(root)
    comparison_window.title("Algorithm Comparison")
    comparison_window.geometry("750x650")
    comparison_window.configure(bg="#eeeeee")

    tk.Label(comparison_window, text="Algorithm Comparison",
             font=("Arial", 18, "bold"), bg="#eeeeee").pack(pady=10)

    columns = ("Algorithm", "Path Length", "Explored Nodes", "Execution Time")

    table = ttk.Treeview(comparison_window, columns=columns,
                         show="headings", height=3)

    for column in columns:
        table.heading(column, text=column)
        table.column(column, anchor=tk.CENTER, width=160)

    for algorithm in ["Greedy", "A*"]:
        data = results[algorithm]
        table.insert("", tk.END, values=(
            algorithm,
            data["Path Length"],
            data["Explored Nodes"],
            data["Execution Time"]
        ))

    table.pack(pady=10)

    algorithms = ["Greedy", "A*"]

    explored_values = [
        results["Greedy"]["Explored Nodes"],
        results["A*"]["Explored Nodes"]
    ]

    time_values = [
        results["Greedy"]["Execution Time"],
        results["A*"]["Execution Time"]
    ]

    path_values = [
        results["Greedy"]["Path Length"],
        results["A*"]["Path Length"]
    ]

    figure = Figure(figsize=(7, 3), dpi=100)

    chart1 = figure.add_subplot(131)
    chart1.bar(algorithms, path_values)
    chart1.set_title("Path Length")

    chart2 = figure.add_subplot(132)
    chart2.bar(algorithms, explored_values)
    chart2.set_title("Explored Nodes")

    chart3 = figure.add_subplot(133)
    chart3.bar(algorithms, time_values)
    chart3.set_title("Time (ms)")

    figure.tight_layout()

    chart_canvas = FigureCanvasTkAgg(figure, master=comparison_window)
    chart_canvas.draw()
    chart_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)


# ---------- START ----------
root.after(150, draw_maze)
root.mainloop()