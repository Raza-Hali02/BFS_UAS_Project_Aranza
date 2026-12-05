from collections import deque
import random
import time

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Atas, Bawah, Kiri, Kanan

MODES = [
    "Semua Acak",
    "Rintangan Acak, Titik Manual",
    "Jumlah Rintangan Ditentukan, Posisi Acak (Titik Manual)",
    "Semua Manual",
]


def create_empty_grid(rows: int, cols: int) -> list[list[int]]:
    if rows < 10 or cols < 10:
        raise ValueError("Ukuran grid minimal 10x10 (baris >= 10 dan kolom >= 10).")
    return [[0 for _ in range(cols)] for _ in range(rows)]


def validate_points(
    grid: list[list[int]],
    start: tuple[int, int],
    goal: tuple[int, int],
    check_free: bool = True,
) -> None:
    rows, cols = len(grid), len(grid[0])
    for label, pt in (("Start", start), ("Goal", goal)):
        r, c = pt
        if not (0 <= r < rows and 0 <= c < cols):
            raise ValueError(f"{label} {pt} berada di luar batas grid ({rows}x{cols}).")
        if check_free and grid[r][c] == 1:
            raise ValueError(f"{label} {pt} menempati sel rintangan (nilai 1).")

    if start == goal:
        raise ValueError("Titik Start dan Goal tidak boleh sama.")


def build_shuffled_cells(rows: int, cols: int, seed: int | None = None) -> list[tuple[int, int]]:
    """Menghasilkan permutasi acak deterministik seluruh sel grid berdasarkan seed."""
    rng = random.Random(seed)
    all_cells = [(r, c) for r in range(rows) for c in range(cols)]
    rng.shuffle(all_cells)
    return all_cells


def generate_grid(
    rows: int,
    cols: int,
    mode: str,
    start: tuple[int, int] | None = None,
    goal: tuple[int, int] | None = None,
    density: float = 0.20,
    obstacle_count: int = 0,
    manual_obstacles: set[tuple[int, int]] | None = None,
    seed: int | None = None,
) -> tuple[list[list[int]], tuple[int, int], tuple[int, int]]:
    grid = create_empty_grid(rows, cols)
    total_cells = rows * cols

    if mode == "Semua Acak":
        shuffled = build_shuffled_cells(rows, cols, seed)
        s_pos, g_pos = shuffled[0], shuffled[1]
        candidates = shuffled[2:]
        k = int(round(len(candidates) * max(0.0, min(density, 0.7))))
        for r, c in candidates[:k]:
            grid[r][c] = 1
        return grid, s_pos, g_pos

    if start is None or goal is None:
        raise ValueError("Koordinat Start dan Goal wajib diisi pada mode ini.")

    if mode == "Rintangan Acak, Titik Manual":
        validate_points(grid, start, goal, check_free=False)
        shuffled = build_shuffled_cells(rows, cols, seed)
        # Urutan sel rintangan tetap stabil terhadap seed; Start/Goal hanya menimpa (override) selnya
        max_free = total_cells - 2
        k = int(round(max_free * max(0.0, min(density, 0.7))))
        placed = 0
        for r, c in shuffled:
            if placed >= k:
                break
            if (r, c) == start or (r, c) == goal:
                continue
            grid[r][c] = 1
            placed += 1
        return grid, start, goal

    if mode == "Jumlah Rintangan Ditentukan, Posisi Acak (Titik Manual)":
        validate_points(grid, start, goal, check_free=False)
        max_free = total_cells - 2
        if obstacle_count < 0 or obstacle_count > max_free:
            raise ValueError(
                f"Jumlah rintangan harus antara 0 dan {max_free}."
            )
        shuffled = build_shuffled_cells(rows, cols, seed)
        # Prefix permutasi tetap sama saat jumlah rintangan ditambah; hanya menambah sel acak berikutnya
        placed = 0
        for r, c in shuffled:
            if placed >= obstacle_count:
                break
            if (r, c) == start or (r, c) == goal:
                continue
            grid[r][c] = 1
            placed += 1
        return grid, start, goal

    if mode == "Semua Manual":
        obstacles = manual_obstacles or set()
        for r, c in obstacles:
            if not (0 <= r < rows and 0 <= c < cols):
                raise ValueError(f"Rintangan {(r, c)} berada di luar batas grid.")
            if (r, c) != start and (r, c) != goal:
                grid[r][c] = 1
        validate_points(grid, start, goal, check_free=True)
        return grid, start, goal

    raise ValueError(f"Mode konten grid tidak dikenali: {mode}")


def reconstruct_path(
    parent: dict[tuple[int, int], tuple[int, int] | None],
    start: tuple[int, int],
    goal: tuple[int, int],
) -> list[tuple[int, int]]:
    if goal not in parent:
        return []
    path: list[tuple[int, int]] = []
    curr: tuple[int, int] | None = goal
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path if path and path[0] == start else []


def bfs_shortest_path(
    grid: list[list[int]],
    start: tuple[int, int],
    goal: tuple[int, int],
) -> dict:
    validate_points(grid, start, goal, check_free=True)
    rows, cols = len(grid), len(grid[0])

    t0 = time.perf_counter()
    queue: deque[tuple[int, int]] = deque([start])
    visited: set[tuple[int, int]] = {start}
    parent: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    visited_order: list[tuple[int, int]] = []
    found = False

    while queue:
        current = queue.popleft()
        visited_order.append(current)

        if current == goal:
            found = True
            break  # Penghentian dini (early exit) saat kedalaman minimum tercapai

        r, c = current
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            nxt = (nr, nc)
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] == 0
                and nxt not in visited
            ):
                visited.add(nxt)
                parent[nxt] = current
                queue.append(nxt)

    path = reconstruct_path(parent, start, goal) if found else []
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    steps = len(path) - 1 if found else 0

    return {
        "found": found,
        "path": path,
        "steps": steps,
        "visited_count": len(visited_order),
        "visited_order": visited_order,
        "execution_time_ms": elapsed_ms,
    }


if __name__ == "__main__":
    g, s, gl = generate_grid(
        rows=10,
        cols=10,
        mode="Rintangan Acak, Titik Manual",
        start=(0, 0),
        goal=(9, 9),
        density=0.20,
        seed=42,
    )
    res = bfs_shortest_path(g, s, gl)
    print(
        f"Start={s} | Goal={gl} | Found={res['found']} | "
        f"Steps={res['steps']} | Visited={res['visited_count']} | "
        f"Time={res['execution_time_ms']:.4f} ms"
    )
