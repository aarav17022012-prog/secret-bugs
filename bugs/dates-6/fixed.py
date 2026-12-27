def working_days(weekday, days):
    full_weeks = days // 7
    left_over = days % 7
    count = full_weeks * 5
    today = weekday
    for _ in range(left_over):
        if today < 5:
            count += 1
        today += 1
        if today == 7:
            today = 0
    return count
