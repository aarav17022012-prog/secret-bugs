def busy_minutes(meetings):
    total = 0
    start = None
    end = None
    for begin, finish in sorted(meetings):
        if end is None or begin > end:
            if end is not None:
                total += end - start
            start = begin
            end = finish
        else:
            end = max(end, finish)
    if end is not None:
        total += end - start
    return total
