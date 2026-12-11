def find_point(grid, target):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == target:
                return (r, c)
    return None


def bfs_grid(grid):
    start = find_point(grid, "L")
    end = find_point(grid, "B")

    if not start or not end:
        return -1

    rows = len(grid)
    cols = len(grid[0])
    queue = [(start[0], start[1], 0)]
    visited = {start}

    # Up, Down, Left, Right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        r, c, dist = queue.pop(0)
        if (r, c) == end:
            return dist

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] != "#" and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc, dist + 1))

    return -1


# 'L' = start, 'B' = end, '*' = free cell, '#' = wall
grid = [
    ["L", "*", "*", "#", "*"],
    ["*", "#", "*", "*", "*"],
    ["*", "#", "*", "#", "*"],
    ["*", "*", "*", "#", "B"],
]

print("Shortest steps from L to B:", bfs_grid(grid))
