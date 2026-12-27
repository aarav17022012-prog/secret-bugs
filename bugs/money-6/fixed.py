def order_total(lines):
    total = 0
    for price, count in lines:
        cost = price * count
        if count >= 10:
            cost = cost * 90 // 100
        total += cost
    if total < 5000:
        total += 500
    return total
