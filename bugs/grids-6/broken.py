def drop_stones(grid):
    height = len(grid)
    width = len(grid[0])
    result = [[0] * width for _ in range(height)]
    stones = 0
    for column in range(width):
        for row in range(height):
            stones += grid[row][column]
        for step in range(stones):
            result[height - 1 - step][column] = 1
    return result
