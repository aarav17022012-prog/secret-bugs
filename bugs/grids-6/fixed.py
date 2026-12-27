def drop_stones(grid):
    height = len(grid)
    width = len(grid[0])
    result = [[0] * width for _ in range(height)]
    for column in range(width):
        stones = 0
        for row in range(height):
            stones += grid[row][column]
        for step in range(stones):
            result[height - 1 - step][column] = 1
    return result
