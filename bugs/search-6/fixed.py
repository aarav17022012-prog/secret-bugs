def closest(numbers, target):
    low = 0
    high = len(numbers) - 1
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle
    after = numbers[low]
    if low == 0:
        return after
    before = numbers[low - 1]
    if target - before <= after - target:
        return before
    return after
