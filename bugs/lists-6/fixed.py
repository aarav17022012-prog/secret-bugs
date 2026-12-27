def longest_streak(values):
    if not values:
        return 0
    best = 1
    current = 1
    for i in range(1, len(values)):
        if values[i] == values[i - 1]:
            current += 1
        else:
            best = max(best, current)
            current = 1
    return max(best, current)
