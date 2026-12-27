def robot_walk(grid, moves):
    steps = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    row, column = 0, 0
    for move in moves:
        down, right = steps[move]
        next_row = row + down
        next_column = column + right
        if next_row < 0 or next_row >= len(grid):
            continue
        if next_column < 0 or next_column >= len(grid[0]):
            continue
        if grid[next_row][next_column] == 1:
            continue
        row, column = next_row, next_column
    return [row, column]
