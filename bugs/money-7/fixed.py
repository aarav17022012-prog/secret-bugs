def balances(people, payments):
    total = 0
    paid = {}
    for person in people:
        paid[person] = 0
    for person, cents in payments:
        paid[person] += cents
        total += cents
    share = total // len(people)
    result = {}
    for person in people:
        result[person] = paid[person] - share
    return result
