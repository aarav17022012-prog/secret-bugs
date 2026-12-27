def visitors(log):
    inside = []
    busiest = 0
    for name, action in log:
        if action == "in" and name not in inside:
            inside.append(name)
        if action == "out" and name in inside:
            inside.remove(name)
        busiest = max(busiest, len(inside))
    return [sorted(inside), busiest]
