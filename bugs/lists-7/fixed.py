def snake_draft(names, teams):
    result = []
    for _ in range(teams):
        result.append([])
    team = 0
    step = 1
    for name in names:
        result[team].append(name)
        if team + step < 0 or team + step >= teams:
            step = -step
        else:
            team += step
    return result
