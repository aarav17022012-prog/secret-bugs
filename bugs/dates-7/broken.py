def add_days(year, month, day, count):
    lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    for _ in range(count):
        longest = lengths[month - 1]
        if month == 2 and year % 4 == 0:
            longest = 29
        day += 1
        if day > longest:
            day = 1
            month += 1
        if month >= 12:
            month = 1
            year += 1
    return [year, month, day]
