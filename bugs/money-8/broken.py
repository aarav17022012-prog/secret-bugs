def wages(days, rate):
    pay = 0
    total_hours = 0
    for hours in days:
        normal = min(hours, 8)
        extra = max(hours - 8, 0)
        pay += normal * rate
        pay += extra * rate * 2
        total_hours += normal
    if total_hours > 40:
        pay += 50
    return pay
